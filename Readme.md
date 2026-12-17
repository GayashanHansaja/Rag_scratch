# RAG Scratch

A small, learning-focused Retrieval-Augmented Generation (RAG) project. It reads Markdown files, splits them into paragraph-sized chunks, creates embeddings with Ollama, retrieves the three most similar chunks for each question, and asks an Ollama chat model to answer using that context.

This project keeps the chunks and their embeddings in memory.

## What you need

- Python 3.13 or later
- [uv](https://docs.astral.sh/uv/getting-started/installation/) for Python environment and dependency management
- [Ollama](https://ollama.com/download) installed and running

## Set up

1. Clone the repository and enter its folder:

   ```sh
   git clone https://github.com/GayashanHansaja/Rag_scratch.git
   cd Rag_scratch
   ```

2. Download the models used by the default configuration:

   ```sh
   ollama pull nomic-embed-text
   ollama pull qwen3:4b-instruct
   ```

   Make sure the Ollama service is running before starting the application. The default Ollama address is `http://localhost:11434`.

3. Create your local environment file from the example. In PowerShell:

   The example configures the Ollama URL and model names:

   ```dotenv
   OLLAMA=http://localhost:11434
   EMBEDDING_MODEL=nomic-embed-text
   CHAT_MODEL=qwen3:4b-instruct
   ```

   Change these values in `.env` if you use a different Ollama address or models.

4. Install the project dependencies:

   ```sh
   uv sync
   ```

## Add documents and run

Put one or more `.md` files in the `doc/` directory. The program reads Markdown files directly inside that directory, splitting each file at blank lines to create chunks.

Run the application from the repository root:

```sh
uv run python rag.py
```

Wait while the document chunks are embedded. When the `Ask:` prompt appears, enter a question.

Restart the program after changing documents.

## How it works

1. Reads paragraphs from `doc/*.md`.
2. Embeds the paragraphs and each question using the configured Ollama embedding model.
3. Ranks paragraphs by cosine similarity and selects the top three.
4. Sends the question and retrieved context to the configured Ollama chat model, instructing it to answer only from that context.