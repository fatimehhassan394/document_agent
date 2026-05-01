from fastapi import APIRouter
from pydantic import BaseModel

from app.services.embedding import get_embeddings
from app.services.vector_store import load_db
from app.services.llm import get_llm

router = APIRouter()

class QueryRequest(BaseModel):
    question: str

@router.post("/query")
def query_doc(req: QueryRequest):
    embeddings = get_embeddings()
    db = load_db(embeddings)

    docs = db.similarity_search(req.question, k=8)

    context = "\n".join([doc.page_content for doc in docs])

    llm = get_llm()

    prompt = f"""
You are a document assistant.

STRICT RULES:
- Answer ONLY from the provided context
- If the answer is not clearly in the context, say: "I don't know based on the document"
- Do NOT make up information
- Be accurate and concise

Context:
{context}

Question:
{req.question}
"""
    
    print("\n--- RETRIEVED CONTEXT ---\n")
    print(context)
    print("\n-------------------------\n")

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }