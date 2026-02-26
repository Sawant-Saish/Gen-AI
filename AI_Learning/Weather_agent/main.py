




#incomplete haiiii
#abhi weather function ko ai ke sath nahi integreate nahi keya








from openai import OpenAI
from dotenv import load_dotenv
import requests

load_dotenv()

client = OpenAI()

def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%c+%t"
    response = requests.get(url)

    if response.status_code == 200:
        return f"the temp is{response.text} in {city}"
    
    return "something went wrong"


def main():
    Query = input(">>>> ")

    response = client.chat.completions.create(
        model= "gpt-4o",
        messages=[
            {"role":"user", "content":Query}
        ]
    )

    print(f"output-----{response.choices[0].message.content}")

print(get_weather("goa"))