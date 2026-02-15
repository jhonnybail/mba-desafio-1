from typing import List

from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableSerializable

from domain.ports import LLMPort, VectorStorePort
from domain.prompt import PROMPT


class SearchService:
    def __init__(self, store: VectorStorePort, llm: LLMPort, search_k: int):
        self._chain = self._build_chain(store, llm, search_k)

    def execute(self, question: str) -> str:
        return self._chain.invoke(question)

    def _build_chain(
        self, store: VectorStorePort, llm: LLMPort, search_k: int
    ) -> RunnableSerializable:
        retriever = store.as_retriever(search_k)
        return (
            {"context": retriever | self._format_documents, "question": RunnablePassthrough()}
            | PROMPT
            | llm.model
            | StrOutputParser()
        )

    @staticmethod
    def _format_documents(documents: List[Document]) -> str:
        return "\n\n".join(doc.page_content for doc in documents)
