from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key="",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

embedding_model  = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")


#connects your code to an already-created Qdrant vector collection so you can search it
vector = QdrantVectorStore.from_existing_collection(
    url="http://localhost:6333",
    collection_name = "learning_RAG",
    embedding=embedding_model,
)

user_query = input("Ask Something: ")


#Gives the relevent chunks from the qdrant db.
simillar_chunks = vector.similarity_search(user_query)

context = "\n\n\n".join([f"page content:{results.page_content} \n page number:{results.metadata['page']}\n File location : {results.metadata['source']}" for results in simillar_chunks])


SYSTEM_PROMPT = f"""
    you are a helpfull AI assistant who answers user query based on the avilable context retreved from the pdf file along with the page_number and page_contents.
    you should only answer the user based on the following context and navigate to the user to open the right page to know more.
    context:
     {context}
"""

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role":"system", "content":SYSTEM_PROMPT},
        {"role":"user", "content": user_query },
    ]
)

print(f"🤖: {response.choices[0].message.content}")