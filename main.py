from groq import Groq
import os, json, chromadb
from fastapi import FastAPI
from pydantic import BaseModel, Field
from dotenv import load_dotenv

app = FastAPI()

chromadb_client = chromadb.PersistentClient(path='./chroma_db')
collection = chromadb_client.get_collection(name='company_policies')

load_dotenv()
groq_client = Groq(
    api_key=os.environ.get('GROQ_API_KEY')
)

class QuestionRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=1000)

@app.get('/health')
def get_health():
    return {'status': 'ok'}

@app.post('/ask')
def ask_ai(request: QuestionRequest):
    results = collection.query(
        query_texts=[request.question],
        n_results=4
    )

    context_chunks = results['documents'][0]
    context_metadatas = results['metadatas'][0]

    context_text = ''
    for chunk, meta in zip(context_chunks, context_metadatas):
        doc_id = meta['source'].replace('.md', '')
        context_text += f'Document: {doc_id}\nContent: {chunk}\n\n'

    chat_completion = groq_client.chat.completions.create(
        messages=[
            {
                'role': 'system',
                'content': (
                    "You are a strict HR assistant. Answer the user's question using ONLY the provided context.\n"
                    "You MUST respond with a valid JSON object matching this exact schema:\n"
                    "{\n"
                    '  "answered": boolean (true if the answer is in context, false otherwise),\n'
                    '  "answer": "string (the answer in plain language)",\n'
                    '  "citations": [\n'
                    "    {\n"
                    '      "doc_id": "string (the filename without .md)",\n'
                    '      "section": "string (the section number from the markdown heading, e.g., 4)",\n'
                    '      "quote": "string (text copied EXACTLY word-for-word from the content)"\n'
                    "    }\n"
                    "  ]\n"
                    "}\n"
                    "If the question has multiple parts, answer all parts that you can find in the context and cite multiple documents if necessary. "
                    "If the answer is completely missing from the context, return `answered: false`, explain that the docs don't cover it, and return an empty `citations: []` array."
                )
            },
            {
                'role': 'user',
                'content': f'Context:\n{context_text}\n\nQuestion: {request.question}'
            }
        ],
        model='openai/gpt-oss-120b',
        temperature=0,
        response_format={'type':'json_object'}
    )

    response_text = chat_completion.choices[0].message.content
    ai_answer = json.loads(response_text)
    final_answer = {
        'question': request.question,
        'answered': ai_answer.get('answered', False),
        'answer': ai_answer.get('answer', ''),
        'citations': ai_answer.get('citations', [])
    }

    return final_answer