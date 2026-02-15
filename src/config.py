import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    openai_api_key: str
    embedding_model: str
    llm_model: str
    pg_connection_string: str
    pdf_path: str
    chunk_size: int
    chunk_overlap: int
    search_k: int

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            openai_api_key=_require_env("OPENAI_API_KEY"),
            embedding_model=os.getenv("EMBEDDING_MODEL", "text-embedding-3-small"),
            llm_model=os.getenv("LLM_MODEL", "gpt-5-nano"),
            pg_connection_string=os.getenv(
                "PG_CONNECTION_STRING",
                "postgresql+psycopg://langchain:langchain@localhost:6024/langchain",
            ),
            pdf_path=os.getenv("PDF_PATH", "document.pdf"),
            chunk_size=int(os.getenv("CHUNK_SIZE", "1000")),
            chunk_overlap=int(os.getenv("CHUNK_OVERLAP", "150")),
            search_k=int(os.getenv("SEARCH_K", "10")),
        )


def _require_env(key: str) -> str:
    value = os.getenv(key)
    if not value:
        raise EnvironmentError(f"A variável de ambiente '{key}' é obrigatória.")
    return value
