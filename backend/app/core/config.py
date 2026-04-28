from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = Field(default="ExamForge AI", alias="APP_NAME")
    app_env: str = Field(default="development", alias="APP_ENV")
    app_host: str = Field(default="0.0.0.0", alias="APP_HOST")
    app_port: int = Field(default=8000, alias="APP_PORT")
    cors_origins: str = Field(default="http://127.0.0.1:3000,http://localhost:3000", alias="CORS_ORIGINS")
    database_url: str = Field(alias="DATABASE_URL")
    secret_key: str = Field(default="change-me-for-production", alias="SECRET_KEY")
    openai_api_key: str = Field(default="", alias="OPENAI_API_KEY")
    openai_base_url: str | None = Field(default=None, alias="OPENAI_BASE_URL")
    openai_model: str = Field(default="gpt-4.1-mini", alias="OPENAI_MODEL")
    openai_embedding_model: str = Field(default="text-embedding-3-large", alias="OPENAI_EMBEDDING_MODEL")
    vector_index_path: Path = Field(default=BASE_DIR / "storage" / "faiss.index", alias="VECTOR_INDEX_PATH")
    vector_metadata_path: Path = Field(
        default=BASE_DIR / "storage" / "faiss_metadata.json", alias="VECTOR_METADATA_PATH"
    )
    storage_root: Path = Field(default=BASE_DIR / "storage", alias="STORAGE_ROOT")
    documents_root: Path = Field(default=BASE_DIR / "storage" / "documents", alias="DOCUMENTS_ROOT")
    processed_root: Path = Field(default=BASE_DIR / "storage" / "processed", alias="PROCESSED_ROOT")
    generated_root: Path = Field(default=BASE_DIR / "storage" / "generated", alias="GENERATED_ROOT")
    enable_s3: bool = Field(default=False, alias="ENABLE_S3")
    s3_bucket: str = Field(default="", alias="S3_BUCKET")
    s3_region: str = Field(default="", alias="S3_REGION")
    tesseract_cmd: str = Field(default="", alias="TESSERACT_CMD")
    fetch_user_agent: str = Field(default="ExamForgeBot/1.0", alias="FETCH_USER_AGENT")
    default_chunk_size: int = Field(default=1200, alias="DEFAULT_CHUNK_SIZE")
    default_chunk_overlap: int = Field(default=150, alias="DEFAULT_CHUNK_OVERLAP")
    retrieval_top_k: int = Field(default=6, alias="RETRIEVAL_TOP_K")

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    settings = Settings()
    for path in [
        settings.storage_root,
        settings.documents_root,
        settings.processed_root,
        settings.generated_root,
        settings.vector_index_path.parent,
    ]:
        path.mkdir(parents=True, exist_ok=True)
    return settings
