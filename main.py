"""Project entry point."""

from ollama_functions import run_chat_example, run_embedding_example


def main() -> None:
    run_embedding_example()
    run_chat_example()


if __name__ == "__main__":
    main()
