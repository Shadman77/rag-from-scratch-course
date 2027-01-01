"""Project entry point."""

from ollama_functions import run_chat_example, run_embedding_example
from generate_corpus import generate_corpus


def main() -> None:
    run_embedding_example()
    run_chat_example()
    generate_corpus(search_term="human rights", num_of_articles=1000, output_dir="all_articles")


if __name__ == "__main__":
    main()
