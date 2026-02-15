from typing import List

from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.retrievers import BaseRetriever
from langchain_postgres import PGVector

from domain.ports import VectorStorePort

_COLLECTION_NAME = "document_embeddings"


class PGVectorStore(VectorStorePort):
    def __init__(self, connection_string: str, embeddings: Embeddings):
        self._store = PGVector(
            embeddings=embeddings,
            collection_name=_COLLECTION_NAME,
            connection=connection_string,
            use_jsonb=True,
        )

    def add_documents(self, documents: List[Document]) -> None:
        self._store.add_documents(documents)

    def as_retriever(self, search_k: int) -> BaseRetriever:
        return self._store.as_retriever(
            search_type="similarity",
            search_kwargs={"k": search_k},
        )
