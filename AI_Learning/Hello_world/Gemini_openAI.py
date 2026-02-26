from openai import OpenAI
from dotenv import load_dotenv

load_dotenv();
client = OpenAI(
    api_key="",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role":"system", "content": "you are math expert and will only answer the math questions other that that you will say sorry"},
        {"role":"user", "content":"what is 2+2"}
    ]
)

print(response.choices[0].message.content)