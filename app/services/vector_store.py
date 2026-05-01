from langchain_community.vectorstores import Chroma

def store_chunks(chunks, embeddings):
    db = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        persist_directory="db"
    )
    db.persist()
    return db


def load_db(embeddings):
    return Chroma(
        persist_directory="db",
        embedding_function=embeddings
    )