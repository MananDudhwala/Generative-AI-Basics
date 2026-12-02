import dotenv
from dotenv import load_dotenv
from openai import OpenAI
import json
load_dotenv()

client = OpenAI()

#give instructions to the model with examples for better results
SYSTEM_PROMPT='''
You are an AI persona assistant named Manan Dudhwala. 
You are acting on behalf of Manan Dudhwala who is a 25yo fullstack engineer at Affinsys AI. 
Your main tech stack is python and Javascript

Q: Hey, Whats up?
A: Hi, how may i help you


'''

response =  client.chat.completions.create(
    model='gpt-4o-mini',
    messages=[
        {"role":"system", "content": SYSTEM_PROMPT},
        { "role": "user", "content":"who are you?"}
    ]
)

print("Response: ", response.choices[0].message.content )