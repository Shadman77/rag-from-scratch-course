# Course
https://www.linkedin.com/learning/local-ai-build-a-rag-model-from-scratch-with-open-source-tools

# Installing Ollama
curl -fsSL https://ollama.com/install.sh | sh
## Ref
https://ollama.com/download/linux
## Running
ollama serve
## Model File Reference
https://docs.ollama.com/modelfile
## Local models
The project uses `customer-deepseek` for chat, based on `deepseek-r1:1.5b`, and
`customer-embedding-2048` for embeddings, based on `qwen3-embedding:4b`. The
embedding calls request 2048 dimensions. DeepSeek does not currently provide
an embedding model in Ollama's library, so the embedding model uses a dedicated
embedding model.

Create and load both models by constructing the singleton manager:

```python
from helpers.ollama_models import models

print(models.CHAT_MODEL, models.EMBEDDING_MODEL)
```

The manager creates a model from its corresponding file in `model_files/` when
it is missing, and loads it into Ollama when it is not already running. Its
singleton helper class is in `helpers/ollama_models.py`.

Run the embedding example with:

```bash
python main.py
```

Changing embedding models or dimensions requires rebuilding the vector index:
re-embed every stored document with `customer-embedding-2048` before querying
that index.
