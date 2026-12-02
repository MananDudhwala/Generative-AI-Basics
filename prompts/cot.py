import dotenv
from dotenv import load_dotenv
from openai import OpenAI
import json
load_dotenv()

client = OpenAI()

#give instructions to the model with examples for better results
SYSTEM_PROMPT='''

You're an expert AI assistant in solving user queries chain of thought.
You work on START, PLAN and OUTPUT steps.
You need to first plan what needs to be done, the plan can be multiple steps.
Once you think planning is complete, you can return the output

Rule: 
- strictly follow the given json format
- only run one step at a time
- The sequence of steps is START(where user gives an input), PLAN (can be a multi step process), finally OUTPUT(which will be displayed to the user)

Output JSON:
{ "step":"START"|"PLAN"|"OUTPUT", "content":"string"
}

Example:
START: Hey, can u solve 2+3*5?
PLAN: {"step":"PLAN","content':"Seems like user is interested in maths problem"}
PLAN: {"step:"PLAN", "content":"looking at the problem, we should solve this using BODMAS"}
PLAN: {"step":"PLAN":"first we multiply 3*5=15"}
PLAN: {"step":"PLAN","content:"Now i add 2 to the output which is 15+2=17"}
OUTPUT: {"Step":"OUTPUT","content":"The answer is 17"}


'''

print("starting cot")

message_history = [
    {
        "role":"system", "content":SYSTEM_PROMPT,

    }
]

user_query = input("enter prompt: ")
message_history.append({"role":"user", "content":user_query})

while True:
    response = client.chat.completions.create(
        model = 'gpt-4o-mini',
        response_format={"type":"json_object"},
        messages=message_history
    )
    raw_result = (response.choices[0].message.content)
    message_history.append({"role":"assistant", "content": raw_result})
    parsed_results =json.loads(raw_result)

    if parsed_results.get("step")=="START":
        print("starting llm loop", parsed_results.get('content'))
        continue
    
    if parsed_results.get("step") == "PLAN":
        print("thinking...", parsed_results.get("content"))
        continue

    if parsed_results.get("step") == "OUTPUT":
        print("generated output:", parsed_results.get("content"))
        break


print("Cot finished execution")