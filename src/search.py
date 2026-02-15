import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from config import Settings
from container import Container


def main():
    settings = Settings.from_env()
    container = Container(settings)
    service = container.search_service()

    query = input("Digite sua pergunta: ")
    response = service.execute(query)
    print(f"\nRESPOSTA: {response}")


if __name__ == "__main__":
    main()
