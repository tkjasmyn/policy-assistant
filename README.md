# Company Policy Q&A Assistant (RAG with Citations)

An AI-powered backend service that answers employee questions using a provided set of company policy documents. The system uses Retrieval-Augmented Generation (RAG) to ensure answers are grounded in the documents, complete with exact citations and refusal handling for out-of-scope questions.

## Tech Stack

* **Framework:** FastAPI
* **LLM:** Groq (GPT OSS 120B)
* **Vector Database:** ChromaDB
* **Embeddings:** ONNX MiniLM (Local)
* **Language:** Python 3.12

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/tkjasmyn/policy-assistant.git
   cd policy-assistant
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   source venv/Scripts/activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Create a `.env` file in the root directory by copying the provided `.env.example`:
   ```bash
   cp .env.example .env
   ```
   Add your Groq API key to the `.env` file:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

5. **Ingest the Policy Documents:**
   Run the ingestion script to chunk the documents and build the ChromaDB vector store:
   ```bash
   python ingest.py
   ```

## Running the Service

Start the FastAPI server (runs on port `8000` by default):

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

*(Note: You can change the port using the `--port` flag if needed.)*

### Endpoints

* `GET /health` — Health check to ensure the service is running.
* `POST /ask` — Submit a question and receive an answer with citations.
* **Interactive Swagger UI:** Available at `http://127.0.0.1:8000/docs`

## Testing & Evaluation

To run the 15 test questions provided in the assessment and generate the `results.csv` file:

1. Ensure the FastAPI server is running in one terminal.
2. In a new terminal, run the evaluation script:
   ```bash
   python evaluate.py
   ```

This will make a `POST` request for each question and save the responses to `results.csv`.

## Utilities

- `check_db.py`: A utility script used during development to verify that the ChromaDB collection was successfully populated with document chunks and metadata. 

## Evaluation Summary

Out of the 15 provided test questions, here are the final results:

* **Correct Answers:** 11
* **Correct Refusals:** 3
* **Failures (Partially Correct / Incorrect):** 1

*(A detailed breakdown of each question—including the AI's answer, citations, and manual grading notes—can be found in `results.csv`.)*
