import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from config import Settings
from container import Container


def main():
    settings = Settings.from_env()
    container = Container(settings)
    service = container.search_service()

    print("Chat iniciado! Digite 'sair' para encerrar.\n")
    print("Faça sua pergunta:\n")

    while True:
        question = _read_question()

        if _is_exit_command(question):
            print("Encerrando chat. Até logo!")
            break

        if not question:
            continue

        response = service.execute(question)
        _display_response(response)


def _read_question() -> str:
    return input("PERGUNTA: ").strip()


def _is_exit_command(text: str) -> bool:
    return text.lower() in ("sair", "exit", "quit")


def _display_response(response: str):
    print(f"RESPOSTA: {response}")
    print("\n---\n")


if __name__ == "__main__":
    main()
