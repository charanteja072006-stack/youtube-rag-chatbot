# YouTube RAG Chatbot

A Streamlit chatbot that lets you ask questions about YouTube videos using their transcripts. It uses retrieval-augmented generation (RAG) to retrieve relevant transcript passages and generate answers with a language model.

## Features

- Load a YouTube video from its URL.
- Retrieve its available transcript.
- Search transcript chunks using semantic similarity.
- Ask questions in a chat interface and get transcript-grounded answers.

## Architecture

```mermaid
flowchart TD
    A[YouTube URL] --> B[Fetch transcript]
    B --> C[Split transcript into chunks]
    C --> D[Generate MiniLM embeddings]
    D --> E[FAISS vector store]
    F[User question] --> G[Retrieve top 4 relevant chunks]
    E --> G
    G --> H[Language model]
    F --> H
    H --> I[Streamlit chat response]
```

The transcript is split into 1,000-character chunks with a 200-character overlap. The application uses `sentence-transformers/all-MiniLM-L6-v2` for embeddings and an OpenAI-compatible model proxy for answer generation.

## Setup

1. Create and activate a Python virtual environment.

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Install dependencies.

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and fill in your model proxy URL, API key, and model name.

4. Start the app.

   ```bash
   python -m streamlit run page.py
   ```

5. Enter a YouTube video URL, select **Load Video**, then ask a question about the video.

Videos must have accessible transcripts. The embedding model may download on the first run.

## Technology stack

- Python and Streamlit
- LangChain
- YouTube Transcript API
- Hugging Face sentence-transformer embeddings
- FAISS vector search
- OpenAI-compatible chat model
