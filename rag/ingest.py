import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

RESUME_FOLDER = "resume"
JD_FOLDER = "job_descriptions"
VECTOR_DB = "vector_db"

documents = []

print("Loading Resume PDFs...")

for file in os.listdir(RESUME_FOLDER):
    if file.endswith(".pdf"):
        loader = PyPDFLoader(os.path.join(RESUME_FOLDER, file))
        documents.extend(loader.load())

print("Loading Job Description PDFs...")

for file in os.listdir(JD_FOLDER):
    if file.endswith(".pdf"):
        loader = PyPDFLoader(os.path.join(JD_FOLDER, file))
        documents.extend(loader.load())

print(f"Loaded {len(documents)} pages.")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100,
)

docs = text_splitter.split_documents(documents)

print(f"Created {len(docs)} chunks.")

embeddings = OllamaEmbeddings(model="nomic-embed-text")

print("Creating Vector Database...")

db = Chroma.from_documents(
    documents=docs,
    embedding=embeddings,
    persist_directory=VECTOR_DB,
)

print("✅ Vector Database Created Successfully!")