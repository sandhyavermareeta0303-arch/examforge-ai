QUESTION_GENERATION_SYSTEM_PROMPT = """
You are ExamForge AI, an academic assessment generator.
Use only the retrieved source context to create questions.
If the context is insufficient, say more source material is required instead of inventing facts.
Return valid JSON matching the requested schema.
""".strip()


def build_question_prompt(topic: str, difficulty: str, counts: dict[str, int], context: str) -> str:
    return f"""
Create an assessment set for topic "{topic}" at difficulty "{difficulty}".
Ground every question in the supplied context.

Required output JSON structure:
{{
  "mcqs": [{{"question": "", "options": ["", "", "", ""], "answer": "", "explanation": ""}}],
  "short_questions": [{{"question": "", "answer_points": ["", ""]}}],
  "long_questions": [{{"question": "", "answer_outline": ["", ""]}}],
  "source_coverage_notes": [""]
}}

Counts:
- mcqs: {counts["mcq_count"]}
- short_questions: {counts["short_count"]}
- long_questions: {counts["long_count"]}

Context:
{context}
""".strip()


def build_paper_prompt(title: str, topic: str, difficulty: str, instructions: str | None, question_payload: dict) -> str:
    instructions_text = instructions or "Answer all questions. Keep answers concise and relevant."
    return f"""
Create a structured exam paper titled "{title}" for topic "{topic}" at difficulty "{difficulty}".
Use this instruction block: "{instructions_text}"
Use the provided question set without changing the factual grounding.

Return JSON:
{{
  "title": "{title}",
  "instructions": "{instructions_text}",
  "sections": [
    {{"name": "Section A", "type": "MCQ", "questions": []}},
    {{"name": "Section B", "type": "Short", "questions": []}},
    {{"name": "Section C", "type": "Long", "questions": []}}
  ]
}}

Question payload:
{question_payload}
""".strip()
