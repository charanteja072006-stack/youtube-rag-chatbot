import langchain
from langchain_community.vectorstores import FAISS
from embed import get_embedding_model

def create_vector_store(chunks):

    model = get_embedding_model()

    vector_store = FAISS.from_documents(chunks, model)

    return vector_store