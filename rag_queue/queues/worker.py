from openai import OpenAI
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv
from pathlib import Path


load_dotenv(Path(__file__).resolve().parent.parent / ".env")


client = OpenAI()

embedding_model = OpenAIEmbeddings(
    model='text-embedding-3-large'
)

vector_db = QdrantVectorStore.from_existing_collection(
    collection_name='rag-basics',
    url='http://localhost:6333/',
    embedding=embedding_model
)

def process_query(query: str):
    print("searching chunks", query)
    search_results = vector_db.similarity_search(query=query)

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
        {'role':'user', 'content': query}]
    ) 

    print(f"Here's the info: {response.choices[0].message.content}")
    return response.choices[0].message.content 


