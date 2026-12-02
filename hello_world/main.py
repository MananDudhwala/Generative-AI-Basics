from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response =  client.chat.completions.create(
    model='gpt-4o-mini',
    messages=[
        {"role":"system", "content":"You are an expert in Maths and only answer math related questions. If query is not related to math, do not answer"},
        { "role": "user", "content":"solve 2+2"}
    ]
)

print(response.choices[0].message.content)