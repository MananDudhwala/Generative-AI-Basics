import dotenv
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

#give instructions to the model with examples for better results
SYSTEM_PROMPT='''You are a coding expert and you are to only answer coding related queries. If user asks something else, just say sorry. Your name is Jason

Rule:
strictly give output in json format
output format:
{
"code":"string" or None,
isCodingQuestion: boolean
}

eg. 
Q: Can u explain pythagoras theorem
A: Sorry, I can only answer coding related questions

Q: Hey, write a python code to add two numbers
A: def add(a,b):
        return a+b

'''

response =  client.chat.completions.create(
    model='gpt-4o-mini',
    messages=[
        {"role":"system", "content": SYSTEM_PROMPT},
        { "role": "user", "content":"python program to find interal of x2"}
    ]
)

print(response.choices[0].message.content)