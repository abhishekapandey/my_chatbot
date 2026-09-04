from langchain_community.retrievers import BM25Retriever
from langchain_core.tools.retriever import create_retriever_tool
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_classic.retrievers.ensemble import EnsembleRetriever
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.document_loaders import TextLoader
import os
import streamlit as st



file_type = ".txt"
document = r"abhishek.txt"
chunk_size = 100
chunk_overlap = 20
print(document)





def document_loader(document):
     # 1. Load
    loader = TextLoader(document, encoding="utf-8")
    documents = loader.load()
    return documents
     

def create_chunks(document,chunk_size,chunk_overlap):

    documents = document_loader(document=document)
    
    # 2. Split
    splitter = RecursiveCharacterTextSplitter(
             chunk_size=chunk_size,
             chunk_overlap=chunk_overlap
             )
    chunks = splitter.split_documents(documents)
    return chunks

def dense_retriever(document,chunk_size,chunk_overlap):
    chunks = create_chunks(document,chunk_size,chunk_overlap)


    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    if os.path.exists("./chroma_db"):
        print("Embeddings from Chroma DB is being fetched")
        vectorstore = Chroma(persist_directory="./chroma_db",embedding_function=embeddings)
    else:
        print("Vector DB creation in progress")
        vectorstore = Chroma.from_documents(documents=chunks,embedding=embeddings,persist_directory="./chroma_db")

    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    return retriever

def sparse_retriever(document,chunk_size,chunk_overlap):

    chunks = create_chunks(document,chunk_size,chunk_overlap)
    
    # 3b. Sparse retriever — keyword match (BM25)
    bm25_retriever = BM25Retriever.from_documents(chunks)
    bm25_retriever.k = 3

    return bm25_retriever


def hybrid_retriever(document,chunk_size,chunk_overlap):
    """Search this Knowledge Base for questions regarding Abhishek Pandey"""
    if os.path.exists(document):
        print("Document path is correct")

    hybrid_retriever = EnsembleRetriever(
    retrievers=[sparse_retriever(document,chunk_size,chunk_overlap), dense_retriever(document,chunk_size,chunk_overlap)],
    weights=[0.4, 0.6]  # tilt toward semantic; tune based on your data
    )
    print("RAG Tool Entered")
    return hybrid_retriever

def selected_retriever():
    print(f"File Type:{file_type}")
    retriever =hybrid_retriever(document,chunk_size,chunk_overlap)
    return retriever



