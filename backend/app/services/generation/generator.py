import json
import logging

from fastapi import HTTPException
from slugify import slugify
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models.generated_paper import GeneratedPaper
from app.schemas.generation import (
    GeneratedPaperRead,
    PaperGenerationRequest,
    PaperGenerationResponse,
    QuestionGenerationRequest,
)
from app.services.generation.pdf_generator import PaperPdfGenerator
from app.services.generation.prompts import (
    QUESTION_GENERATION_SYSTEM_PROMPT,
    build_paper_prompt,
    build_question_prompt,
)
from app.services.llm_client import LLMClientFactory
from app.services.retrieval.rag import RetrievalService
from app.services.storage.file_storage import FileStorageService


logger = logging.getLogger(__name__)


class GenerationService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.settings = get_settings()
        self.client = LLMClientFactory().create_client()
        self.retrieval = RetrievalService(db)
        self.storage = FileStorageService()
        self.pdf_generator = PaperPdfGenerator()

    async def generate_questions(self, payload: QuestionGenerationRequest) -> dict:
        try:
            context_items = self.retrieval.retrieve_context(
                query=f"{payload.topic} {payload.difficulty}", subject_id=payload.subject_id
            )
        except Exception as exc:  # pragma: no cover - retrieval is best-effort
            logger.warning("Retrieval failed, continuing without context: %s", exc)
            context_items = []

        context = "\n\n".join(item["chunk_text"] for item in context_items)
        used_fallback = False

        if self.client and context:
            prompt = build_question_prompt(
                topic=payload.topic,
                difficulty=payload.difficulty,
                counts={
                    "mcq_count": payload.mcq_count,
                    "short_count": payload.short_count,
                    "long_count": payload.long_count,
                },
                context=context,
            )
            try:
                response = self._structured_completion(prompt)
            except Exception as exc:
                logger.warning("LLM completion failed, falling back: %s", exc)
                response = self._fallback_question_payload(payload, context_items)
                used_fallback = True
        else:
            response = self._fallback_question_payload(payload, context_items)
            used_fallback = True

        response["retrieval_context"] = context_items
        response["fallback_used"] = used_fallback
        if not context_items:
            response.setdefault("source_coverage_notes", []).append(
                "No indexed source material found for this subject. Upload documents to ground future generations."
            )
        return response

    async def generate_paper(self, payload: PaperGenerationRequest) -> PaperGenerationResponse:
        question_payload = await self.generate_questions(
            QuestionGenerationRequest(
                course_id=payload.course_id,
                subject_id=payload.subject_id,
                topic=payload.topic,
                difficulty=payload.difficulty,
                mcq_count=payload.mcq_count,
                short_count=payload.short_count,
                long_count=payload.long_count,
            )
        )

        paper_payload: dict = {}
        if self.client and not question_payload.get("fallback_used"):
            paper_prompt = build_paper_prompt(
                title=payload.title,
                topic=payload.topic,
                difficulty=payload.difficulty,
                instructions=payload.instructions,
                question_payload=question_payload,
            )
            try:
                paper_payload = self._structured_completion(paper_prompt)
            except Exception as exc:
                logger.warning("Paper LLM completion failed, falling back: %s", exc)

        if not paper_payload.get("sections"):
            paper_payload = self._fallback_paper_payload(payload, question_payload)

        slug_base = slugify(payload.title) or "exam-paper"
        slug = self._unique_slug(slug_base)
        output_path = self.storage.build_generated_pdf_path(slug)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            self.pdf_generator.render(output_path, paper_payload)
        except Exception as exc:
            logger.exception("PDF render failed")
            raise HTTPException(status_code=500, detail=f"PDF render failed: {exc}") from exc

        generated = GeneratedPaper(
            course_id=payload.course_id,
            subject_id=payload.subject_id,
            title=payload.title,
            slug=slug,
            output_path=str(output_path),
            prompt_payload=payload.model_dump(),
            output_payload=paper_payload,
        )
        self.db.add(generated)
        self.db.commit()
        self.db.refresh(generated)

        return PaperGenerationResponse(
            paper=GeneratedPaperRead.model_validate(generated),
            download_url=f"/api/generated-papers/{generated.id}/download",
        )

    def _unique_slug(self, slug_base: str) -> str:
        slug = slug_base
        suffix = 1
        while self.db.query(GeneratedPaper).filter(GeneratedPaper.slug == slug).first() is not None:
            suffix += 1
            slug = f"{slug_base}-{suffix}"
        return slug

    def get_generated_paper(self, paper_id: int) -> GeneratedPaper:
        paper = self.db.get(GeneratedPaper, paper_id)
        if not paper:
            raise HTTPException(status_code=404, detail="Generated paper not found.")
        return paper

    def _structured_completion(self, prompt: str) -> dict:
        if not self.client:
            return {}
        response = self.client.chat.completions.create(
            model=self.settings.openai_model,
            messages=[
                {"role": "system", "content": QUESTION_GENERATION_SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
            response_format={"type": "json_object"},
        )
        content = response.choices[0].message.content or "{}"
        return json.loads(content)

    def _fallback_question_payload(
        self, payload: QuestionGenerationRequest, context_items: list[dict] | None = None
    ) -> dict:
        topic = payload.topic.strip() or "the subject"
        difficulty = payload.difficulty
        snippets = [item["chunk_text"][:240].strip() for item in (context_items or [])][:6]

        def snippet(index: int) -> str:
            if not snippets:
                return ""
            return snippets[index % len(snippets)]

        mcqs = []
        for index in range(max(payload.mcq_count, 0)):
            stem = snippet(index)
            base_q = f"In the context of {topic}, which statement best aligns with the source material?"
            if stem:
                base_q = f"Based on the source: \"{stem.splitlines()[0][:140]}...\" — which statement best matches?"
            mcqs.append(
                {
                    "question": base_q,
                    "options": [
                        f"A. {topic} is correctly described by the source.",
                        f"B. {topic} contradicts the source.",
                        f"C. {topic} is unrelated to the material.",
                        f"D. {topic} is not mentioned at all.",
                    ],
                    "answer": "A. " + f"{topic} is correctly described by the source.",
                    "explanation": "Grounded in retrieved context." if stem else "Offline fallback question.",
                }
            )

        short_qs = []
        prompts_short = [
            f"Define {topic} and list two key properties.",
            f"Explain a common application of {topic}.",
            f"Compare {topic} with a related concept.",
            f"Describe a problem where {topic} would be useful.",
            f"State one limitation of {topic}.",
        ]
        for index in range(max(payload.short_count, 0)):
            short_qs.append(
                {
                    "question": prompts_short[index % len(prompts_short)],
                    "answer_points": [
                        f"Definition or core idea of {topic}.",
                        f"Key feature or property at {difficulty} level.",
                    ],
                }
            )

        long_qs = []
        prompts_long = [
            f"Discuss {topic} in depth: definition, mechanism, and an example.",
            f"Walk through a worked example involving {topic}.",
            f"Analyse the trade-offs of using {topic} in a real-world setting.",
            f"Derive or justify the central result related to {topic}.",
        ]
        for index in range(max(payload.long_count, 0)):
            long_qs.append(
                {
                    "question": prompts_long[index % len(prompts_long)],
                    "answer_outline": [
                        "Introduction and definitions.",
                        f"Core mechanics of {topic}.",
                        "Worked example or analysis.",
                        "Conclusion and key takeaways.",
                    ],
                }
            )

        notes = []
        if context_items:
            notes.append(f"Used {len(context_items)} retrieved chunk(s) as a grounding signal.")
        else:
            notes.append("No indexed source material was found — questions are templated by topic only.")
        if not self.client:
            notes.append("LLM is offline — used local templated generator.")

        return {
            "mcqs": mcqs,
            "short_questions": short_qs,
            "long_questions": long_qs,
            "source_coverage_notes": notes,
        }

    def _fallback_paper_payload(self, payload: PaperGenerationRequest, question_payload: dict) -> dict:
        return {
            "title": payload.title,
            "instructions": payload.instructions or "Answer all questions.",
            "sections": [
                {"name": "Section A — Multiple Choice", "type": "MCQ", "questions": question_payload.get("mcqs", [])},
                {"name": "Section B — Short Answer", "type": "Short", "questions": question_payload.get("short_questions", [])},
                {"name": "Section C — Long Answer", "type": "Long", "questions": question_payload.get("long_questions", [])},
            ],
            "notes": question_payload.get("source_coverage_notes", []),
        }
