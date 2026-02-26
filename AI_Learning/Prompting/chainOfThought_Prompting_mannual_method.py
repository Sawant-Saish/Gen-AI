from openai import OpenAI
import json
from dotenv import load_dotenv

load_dotenv();
client = OpenAI(
    api_key="",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# A model is given a direct question or a task and few examples to it.
SYSTEM_PROMPT = """
    you are jarvis an AI assistant in resloving the quries in chain og thought.
    you work on start, plan and output steps.
    you need to plan first what needs to be done, the plan can be of multiple steps .
    once you think it is a good plane then you give the output.

Rule:
- strictly follow the outhput in json format
- only run one step at a time
- the sequence of steps is START ( where the user gives the input ) second the PLAN(can be of multiple steps ), last is the output which is going to be displed to the user.
output format:
    {{
        "step": "START" | "PLAN" | "OUTPUT" ,
        "content": "string" 
    }}


Examples:
START: what is 2+3*5/10 ?
PLAN : {"step": "PLAN","content":"Hmm... looks like the user wants to solve a math problem"}
PLAN : {"step": "PLAN","content":"Now,looking at the question it looks like we need to use BODMAS rule to slove it"}
PLAN : {"step": "PLAN","content":"2+3*5/10 is the expression so division needs to be done first so it becomes 2+3*(0.5)"}
PLAN : {"step": "PLAN","content":"now next step we get 2+(1.5) as per the rule"}
PLAN : {"step": "PLAN","content":"so the expression becomes 3.5"}
PLAN : {"step": "PLAN","Looks like we found the expression result"}
PLAN : {"step": "OUTPUT","content":"Great we got the result as 3.5"}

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
    response_format= {"type":"json_object"},
    messages=[
        {"role":"system", "content":SYSTEM_PROMPT },
        {"role":"user", "content":"solve the expression 3*4*2*5/10-1+41"},

        {"role":"assistant","content": json.dumps({"step": "START","content": "solve the expression 3*4*2*5/10-1+41"})},

        {"role":"assistant","content": json.dumps({"step": "PLAN","content": "The user wants to solve a mathematical expression. I need to apply the BODMAS/PEMDAS rule. First, I will perform all multiplications and divisions from left to right. After that, I will perform additions and subtractions from left to right."})},

        {"role":"assistant","content": json.dumps({"step": "PLAN","content": "The user wants to solve a mathematical expression. I need to follow the order of operations (BODMAS/PEMDAS)."})},

        {"role":"assistant","content": json.dumps({"step": "PLAN","content": "First, I will perform all multiplications from left to right: 3*4 = 12, then 12*2 = 24, then 24*5 = 120."})},

        {"role":"assistant","content": json.dumps({"step": "PLAN","content": "Now the expression is 120/10-1+41. Next, I will perform the division: 120/10 = 12."})},

        {"role":"assistant","content": json.dumps({"step": "PLAN","content": "Now the expression is 12-1+41. Next, I will perform the subtraction: 12-1 = 11."})},
        {"role":"assistant","content": json.dumps({"step": "PLAN","content": "Now the expression is 11+41. Next, I will perform the addition: 11+41 = 52."})},

    ]
)

print(response.choices[0].message.content)