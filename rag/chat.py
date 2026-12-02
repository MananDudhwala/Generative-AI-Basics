from operator import mod
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv

from openai import OpenAI

load_dotenv()

client = OpenAI()

# vector embedding
embedding_model = OpenAIEmbeddings(
    model='text-embedding-3-large',
)

# vector db connection
vector_db = QdrantVectorStore.from_existing_collection(
    collection_name='rag-basics',
    url="http://localhost:6333",
    embedding=embedding_model,
)

user_input = input("Ask something >")

#relevant chunks from vector db
search_results = vector_db.similarity_search(query=user_input)

context = "\n\n\n".join([f"Page content: {result.page_content} \n Page Number: {result.metadata['page_label']}\n File Location:{result.metadata['source']}"  for result in search_results])

SYSTEM_PROMPT = f'''

You are a helpful AI assistant who answers user query based on the available
context retrived from the PDF along with page number and page content

You should only answer the user based on the following context and navigate
the user to open the correct page to know more.

Context
{context}
'''


response = client.chat.completions.create(
    model='gpt-5',
    messages=[{'role':'system', 'content': SYSTEM_PROMPT},
    {'role':'user', 'content': user_input}]
)

print(f"Here's the info: {response.choices[0].message.content}")