from typing import List

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from domain.ports import DocumentLoaderPort


class PDFDocumentLoader(DocumentLoaderPort):
    def __init__(self, pdf_path: str, chunk_size: int, chunk_overlap: int):
        self._pdf_path = pdf_path
        self._splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

    def load_and_split(self) -> List[Document]:
        pages = self._load_pages()
        return self._split_into_chunks(pages)

    def _load_pages(self) -> List[Document]:
        loader = PyPDFLoader(self._pdf_path)
        return loader.load()

    def _split_into_chunks(self, pages: List[Document]) -> List[Document]:
        return self._splitter.split_documents(pages)
