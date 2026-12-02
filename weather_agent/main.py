from openai import OpenAI
from dotenv import load_dotenv
import requests
import os
import json


load_dotenv()
weather_key = os.getenv("OPENWEATHER_API_KEY")

client = OpenAI()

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
{ "step":"START"|"PLAN"|"OUTPUT"|"TOOL"|"OBSERVE", "content":"string", "tool":"string"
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


def main():
    user_query = input("> ")
    response = client.chat.completions.create(model='gpt-4o', messages=[
        {'role':'user','content': user_query}
    ])

    print("Agent says", response.choices[0].message.content)


print(get_weather('leh'))

