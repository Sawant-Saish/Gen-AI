import os
from dotenv import load_dotenv
from openai import OpenAI
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

embedding_model = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

vector = QdrantVectorStore.from_existing_collection(
    url="http://localhost:6333",
    collection_name="learning_RAG",
    embedding=embedding_model,
)

def process_query(query: str):
    similar_chunks = vector.similarity_search(query, k=4) 
    # Give me the top 4 chunks that are most semantically similar to the query.

    context = "\n\n".join(
        f"""
Page Content:
{doc.page_content}

Page Number: {doc.metadata.get('page')}
Source: {doc.metadata.get('source')}
"""
        for doc in similar_chunks
    )

    system_prompt = f"""
You are a helpful AI assistant.
Answer the user's question ONLY using the provided context.
Guide the user to the correct page number if needed.

Context:
{context}
"""

    response = client.chat.completions.create(
        model="gemini-1.5-flash",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": query},
        ],
    )

    return response.choices[0].message.content
