import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from config import Settings
from container import Container


def main():
    settings = Settings.from_env()
    container = Container(settings)
    service = container.ingest_service()

    print(f"Iniciando ingestão do PDF: {settings.pdf_path}")
    total_chunks = service.execute()
    print(f"Ingestão concluída! {total_chunks} chunks processados e armazenados.")


if __name__ == "__main__":
    main()
