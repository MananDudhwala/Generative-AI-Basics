from h11._abnf import chunk_size
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv

load_dotenv()

pdf_path = Path(__file__).parent.parent / "nodejs.pdf"



# load this file in python program
loader = PyPDFLoader(file_path=pdf_path)
docs = loader.load()

#split the docs in smaller chunk
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 4
)

chunks = text_splitter.split_documents(documents=docs)

# Create vector embeddings for the chunks
embedding_model = OpenAIEmbeddings(
    model='text-embedding-3-large'
)

vector_store = QdrantVectorStore.from_documents(
    documents=chunks, 
    embedding=embedding_model,
    url = "http://localhost:6333",
    collection_name='rag-basics'
)




print('indexing of documents done')