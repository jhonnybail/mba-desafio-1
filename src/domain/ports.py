from abc import ABC, abstractmethod
from typing import List

from langchain_core.documents import Document
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.retrievers import BaseRetriever


class DocumentLoaderPort(ABC):
    @abstractmethod
    def load_and_split(self) -> List[Document]:
        ...


class VectorStorePort(ABC):
    @abstractmethod
    def add_documents(self, documents: List[Document]) -> None:
        ...

    @abstractmethod
    def as_retriever(self, search_k: int) -> BaseRetriever:
        ...


class LLMPort(ABC):
    @property
    @abstractmethod
    def model(self) -> BaseChatModel:
        ...
