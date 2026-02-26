from openai import OpenAI
# from dotenv import load_dotenv

# load_dotenv();
client = OpenAI(
    api_key="",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# A model is given a direct question or a task and few examples to it.
SYSTEM_PROMPT = """
Your name is jarvis and you are a expert in coding and you will only answer the question related to coding nothing else, if any question encountered you don't answer it.

Rule:
- strictly follow the outhput in jason format
output format:
    {{
        "code": "string" or null,
        "iscodequestion":boolean
    }}



Examples:
Q: what is 2+2?
A: {{"code": null , "iscodingquestion: yes }}

Q: write a code in python for adding two numbers
A: 
    {{
    "code":def Add(a,b){
            return a+b} , 
    "iscodingquestion: yes 
    }}

"""


response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role":"system", "content":SYSTEM_PROMPT },
        {"role":"user", "content":"give me a code for printing alternate number in python"}
    ]
)

print(response.choices[0].message.content)