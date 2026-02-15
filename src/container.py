from application.ingest_service import IngestService
from application.search_service import SearchService
from config import Settings
from infrastructure.openai_provider import OpenAIEmbeddingProvider, OpenAILLMProvider
from infrastructure.pdf_loader import PDFDocumentLoader
from infrastructure.pgvector_store import PGVectorStore


class Container:
    def __init__(self, settings: Settings):
        self._settings = settings
        self._embedding_provider = OpenAIEmbeddingProvider(
            api_key=settings.openai_api_key,
            model=settings.embedding_model,
        )

    def ingest_service(self) -> IngestService:
        return IngestService(
            loader=self._create_document_loader(),
            store=self._create_vector_store(),
        )

    def search_service(self) -> SearchService:
        return SearchService(
            store=self._create_vector_store(),
            llm=self._create_llm(),
            search_k=self._settings.search_k,
        )

    def _create_document_loader(self) -> PDFDocumentLoader:
        return PDFDocumentLoader(
            pdf_path=self._settings.pdf_path,
            chunk_size=self._settings.chunk_size,
            chunk_overlap=self._settings.chunk_overlap,
        )

    def _create_vector_store(self) -> PGVectorStore:
        return PGVectorStore(
            connection_string=self._settings.pg_connection_string,
            embeddings=self._embedding_provider.embeddings,
        )

    def _create_llm(self) -> OpenAILLMProvider:
        return OpenAILLMProvider(
            api_key=self._settings.openai_api_key,
            model=self._settings.llm_model,
        )
