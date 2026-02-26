from pathlib import Path
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
"""
Reads a PDF file and converts it into LangChain Document objects.

📌 What you get
A list like:
[
  Document(page_content="...", metadata={"page": 0, "source": "file.pdf"}),
  Document(page_content="...", metadata={"page": 1, "source": "file.pdf"})
]
"""
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore

load_dotenv()

pdf_path = Path(__file__).parent/"nodejs.pdf" 
#__file__ is a built-in Python variable. 
# 👉 It stores the path of the current Python file that is being executed
# .parent means the folder containing the file.


loader = PyPDFLoader(pdf_path) # loads the pdf to the python

docs = loader.load() # it is kind of list with all pages in the pdf. we can retrive each page by indexing on it.


#splitting the pdff in smaller chunks
text_spliter = RecursiveCharacterTextSplitter(
    chunk_size = 2000,
    chunk_overlap = 200  # pervious chunk se thoda data ovelap karta hao so that relevent data rahe
)

chunks = text_spliter.split_documents(documents= docs)

# vector embeddings maine gemini se keya hai... baki course mai it was with openAi but credits ka dikat hai.
embedding_model  = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
vector = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    url= "http://localhost:6333",
    collection_name = "learning_RAG",
)

print("Indexing of documents done")
