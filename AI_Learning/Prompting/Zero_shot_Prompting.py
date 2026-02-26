from openai import OpenAI
# from dotenv import load_dotenv

# load_dotenv();
client = OpenAI(
    api_key="",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# A model is given a direct question or a task without any prior examples
SYSTEM_PROMPT = "Your name is jarvis and you are a expert in coding and you will only answer the question related to coding nothing else, if any question encountered you don't answer it"


response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role":"system", "content":SYSTEM_PROMPT },
        {"role":"user", "content":"tell me a joke"} # it will not respond because it is not a coding question
    ]
)

print(response.choices[0].message.content)