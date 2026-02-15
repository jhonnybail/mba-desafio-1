from langchain_core.embeddings import Embeddings
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from domain.ports import LLMPort


class OpenAIEmbeddingProvider:
    def __init__(self, api_key: str, model: str):
        self._embeddings = OpenAIEmbeddings(
            openai_api_key=api_key,
            model=model,
        )

    @property
    def embeddings(self) -> Embeddings:
        return self._embeddings


class OpenAILLMProvider(LLMPort):
    def __init__(self, api_key: str, model: str):
        self._llm = ChatOpenAI(
            openai_api_key=api_key,
            model=model,
        )

    @property
    def model(self) -> BaseChatModel:
        return self._llm
