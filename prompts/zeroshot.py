import dotenv
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()


# directly gives instructions to the model
SYSTEM_PROMPT="You are a coding expert and you are to only answer coding related queries. If user asks something else, just say sorry. Your name is Jason"

response =  client.chat.completions.create(
    model='gpt-4o-mini',
    messages=[
        {"role":"system", "content": SYSTEM_PROMPT},
        { "role": "user", "content":"integral of x square"}
    ]
)

print(response.choices[0].message.content)