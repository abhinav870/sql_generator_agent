from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.runnables import RunnableConfig
from langchain_core.prompts import ChatPromptTemplate
from langgraph.store.postgres import PostgresStore

from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.store.memory import InMemoryStore
from langgraph.store.base import BaseStore
from langgraph.store.memory import InMemoryStore
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

from app.pydantic_schema import DatabaseSchema
import uuid
from typing import List
from dotenv import load_dotenv

load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="conversational",
    max_new_tokens=1000,
    temperature=0.3
)

model = ChatHuggingFace(llm=llm)
store = InMemoryStore()

def generate_uuid():
    return str(uuid.uuid4())

def parse_llm_json(content: str):
    content = (content.replace("```json", "").replace("```", "").strip())
    return content

def format_schema(database_schema: DatabaseSchema) -> str:
    
    lines = []
    for table_schema in database_schema.tables:

        # Skip SQLite internal tables
        if table_schema.table_name.startswith("sqlite_"):
            continue

        lines.append(f"Table: {table_schema.table_name}")
        lines.append("Columns:")
        
        for column_schema in table_schema.columns:

            column_line = f"- {column_schema.name} ({column_schema.data_type})"

            if column_schema.primary_key:
                column_line += " [PK]"

            lines.append(column_line)

        lines.append("-" * 50)

    return "\n".join(lines)

def format_user_memory(user_memory:list) -> str: 
    
    if len(user_memory)==0:
        return "No user preferences stored."

    formatted_user_memory = []
    for memory in user_memory:
        formatted_user_memory.append(f'- {memory}')

    return "\n".join(formatted_user_memory)

content = """
Hi, my name is Abhinav. I am currently a Senior Data Scientist.
I am going to become Senior AI Engineer super soon.
I am practicing SQL now and I prefer CTEs over nested sub-queries. Also, I prefer window functions instead of complex joins.
I live in Mumbai currently. My favourite food is Rajma Chawal. 
My favourite cricketer is Sachin Tendulkar.

Tell me about the top 3 most frequently ordered items
"""
