from typing_extensions import TypedDict
from langgraph.graph import StateGraph,START,END
from langgraph.graph.message import add_messages
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel
from typing import Annotated
from langchain.chat_models import init_chat_model

load_dotenv()

class State(TypedDict):
    messages:Annotated[list,add_messages]

llm=init_chat_model(model_provider="openai",model="gpt-4.1")


