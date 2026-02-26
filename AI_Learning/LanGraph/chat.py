from dotenv import load_dotenv
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model

load_dotenv()

llm = init_chat_model(
    model="gpt-4.1-mini",
    model_provider="openai"
)


class state(TypedDict):
    message: Annotated[list, add_messages]

def chatbot(state : state):
    response = llm.invoke(state["message"])
    return {"message": [response]}

def sample(state: state):
    print("\n\ninside sample function", state)
    return {"message": ["This is the sample node message"]}

graph_builder = StateGraph(state)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("sample", sample)


graph_builder.add_edge(START , "chatbot")
graph_builder.add_edge("chatbot" , "sample")
graph_builder.add_edge("sample" , END)

graph = graph_builder.compile()

updated_state = graph.invoke(
    {"message": ["hi, my name is saish sawant"]}
)
print("\nupdated sate",updated_state)