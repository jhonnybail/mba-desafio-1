from domain.ports import DocumentLoaderPort, VectorStorePort


class IngestService:
    def __init__(self, loader: DocumentLoaderPort, store: VectorStorePort):
        self._loader = loader
        self._store = store

    def execute(self) -> int:
        documents = self._loader.load_and_split()
        self._store.add_documents(documents)
        return len(documents)
