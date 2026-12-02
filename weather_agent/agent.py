
from dotenv import load_dotenv
from openai import OpenAI
import json
import os
import requests
load_dotenv()

client = OpenAI()
weather_key = os.getenv("OPENWEATHER_API_KEY")


#give instructions to the model with examples for better results
SYSTEM_PROMPT='''

You're an expert AI assistant in solving user queries chain of thought.
You work on START, PLAN and OUTPUT steps.
You need to first plan what needs to be done, the plan can be multiple steps.
Once you think planning is complete, you can return the output
You can also call a tool to fetch the weather data by calling get_weather(city)function, but always make sure you 
for every tool call, wait for the observe step which is the output of the called tool

Rule: 
- strictly follow the given json format
- only run one step at a time
- The sequence of steps is START(where user gives an input), PLAN (can be a multi step process), finally OUTPUT(which will be displayed to the user)

Output JSON:
{ "step":"START"|"PLAN"|"OUTPUT"|"TOOL"|"OBSERVE", "content":"string", "tool":"string", "input":"string"
}

AVAILABLE TOOLS:
- get_weather(city: str): Takes city name as an input string and returns the weather info about the city

Example:
START: what is the weather of DELHI?
PLAN: {"step":"PLAN","content':"Seems like user is interested in getting the weather info about the city"}
PLAN: {"step":"PLAN","content':"LEt me see if i have any available tool for fetching weather info"}
PLAN: {"step:"PLAN", "content":"great we have get_weather available"}
PLAN: {"step":"PLAN":"I need to call get_weather with city Delhi"}
PLAN: {"step":"TOOL","input:"delhi", "tool":"get_weather"}
PLAN: {"Step":"OBSERVE","OUTPUT":"The temperature of delhi is 17 celsius", "tool":"get_weather"}
PLAN: {"step":"PLAN","content':"great now i have the required weather info for the city"}
PLAN: {"step":"OUTPUT","content':"the current weather in delhi is 17 celsius"}


'''

print("starting cot")

def get_weather(city: str):

    params = {
    "q": city,
    "appid": weather_key,
    "units": "metric",  # Use 'imperial' for Fahrenheit, or omit for Kelvin
}

    url = "https://api.openweathermap.org/data/2.5/weather"
    response = requests.get(url, params=params)
    
    
    #print(data['main'])
    if (response.status_code==200):
        data = (response.json())
        temperature = (data.get('main',0)).get('temp',0)
        return f"The weather in {city} is {temperature} celsius"

    return f"something went wrong, oops ! {response}"

message_history = [
    {
        "role":"system", "content":SYSTEM_PROMPT,

    }
]

while True:
    user_query = input("> ")
    message_history.append({"role":"user", "content":user_query})

    available_tools = {
        "get_weather" : get_weather
    }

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

        if parsed_results.get("step")=="TOOL":
            print('received parsed', parsed_results)
            tool_to_call = parsed_results.get('tool')
            tool_input = parsed_results.get('input')
            print(f"tool called {tool_to_call} with input {tool_input}")

            tool_response = available_tools[tool_to_call](tool_input)
            message_history.append({"role":"developer", "content": json.dumps({
                "step": "OBSERVE",
                "output": tool_response,
                "tool": tool_to_call,
                "input":tool_input
            })})
            continue
        
        if parsed_results.get("step") == "PLAN":
            print("thinking...", parsed_results.get("content"))
            continue

        if parsed_results.get("step") == "OUTPUT":
            print("generated output:", parsed_results.get("content"))
            break


print("Cot finished execution")