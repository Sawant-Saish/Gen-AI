from openai import OpenAI
import json
from dotenv import load_dotenv

load_dotenv();
client = OpenAI()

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
START: what is 2+3*5/10 ?

PLAN:
{
  "step": "PLAN",
  "content": "The user wants to solve a math expression"
}

PLAN:
{
  "step": "PLAN",
  "content": "We need to apply the BODMAS rule"
}

PLAN:
{
  "step": "PLAN",
  "content": "Division first: 5/10 = 0.5"
}

PLAN:
{
  "step": "PLAN",
  "content": "Multiplication: 3 * 0.5 = 1.5"
}

PLAN:
{
  "step": "PLAN",
  "content": "Addition: 2 + 1.5 = 3.5"
}

OUTPUT:
{
  "step": "OUTPUT",
  "content": "The final result is 3.5"
}
"""
print("\n\n\n\n\n\n")
message_history=[
    {"role":"system", "content":SYSTEM_PROMPT}
]

user_query = input("👉🏼")
message_history.append({"role":"user","content":user_query})

while True:
    response = client.chat.completions.create(
        model="gpt-4o",
        response_format= {"type":"json_object"},
        messages=message_history
    )

    raw_result = response.choices[0].message.content
    message_history.append({"role":"assistant","content": raw_result})
    parsed_result = json.loads(raw_result)

    if parsed_result.get("step") == "START":
        print("🔥",parsed_result.get("content"))
        continue

    if parsed_result.get("step") == "PLAN":
        print("🧠",parsed_result.get("content"))
        continue

    if parsed_result.get("step") == "OUTPUT":
        print("🤖",parsed_result.get("content"))
        break


print("\n\n\n\n\n\n")