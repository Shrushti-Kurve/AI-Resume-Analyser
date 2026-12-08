from langchain_chroma import Chroma
from langchain_ollama import ChatOllama, OllamaEmbeddings

embeddings = OllamaEmbeddings(model="nomic-embed-text")

db = Chroma(
    persist_directory="vector_db",
    embedding_function=embeddings
)

retriever = db.as_retriever(search_kwargs={"k": 5})

docs = retriever.invoke("Compare the resume with the job description.")

context = "\n\n".join([doc.page_content for doc in docs])

prompt = f"""
You are an expert ATS Resume Analyzer.

Based on the following Resume and Job Description, provide:

1. ATS Match Score (0-100)
2. Matching Skills
3. Missing Skills
4. Strengths
5. Weaknesses
6. Suggestions for improvement

Context:
{context}
"""

llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

response = llm.invoke(prompt)

print("\n========== ANALYSIS ==========\n")
print(response.content)