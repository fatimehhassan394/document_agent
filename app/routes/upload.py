from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.loader import load_document
from app.services.chunker import chunk_text
from app.services.embedding import get_embeddings
from app.services.vector_store import store_chunks

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = f"data/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = load_document(file_path)
    chunks = chunk_text(text)

    embeddings = get_embeddings()
    store_chunks(chunks, embeddings)

    return {"message": "Document processed successfully"}