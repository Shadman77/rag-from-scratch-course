from ollama import embed, chat

from helpers.ollama_models import models


def run_embedding_example() -> None:
    embeddings = embed(
        model=models.EMBEDDING_MODEL,
        input=["Here is an example sentence to embed.", "Here is another sentence to embed."],
        dimensions=2048,
    )
    print(len(embeddings.embeddings[0]))  # Should be 2048 dimensions.


def run_chat_example() -> None:
    response = chat(
        model=models.CHAT_MODEL,
        messages=[
            {"role": "user", "content": "What is the capital of France?"},
        ],
    )
    print(response.message.content)  # Should be "The capital of France is Paris."