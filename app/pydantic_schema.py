from pydantic import BaseModel, Field
from langgraph.graph import MessagesState
from typing import List

# ------------------------------------------------------------------
# 1. Pydantic Schema for Memory Management
# ------------------------------------------------------------------
class MemoryItem(BaseModel):
    text: str = Field(description="Atomic user memory")
    is_new: bool = Field(description="True if new, False if duplicate")

class MemoryDecision(BaseModel):
    should_write: bool = Field(description= "True if this is a memory-worthy information, else False")
    memories: List[MemoryItem] = Field(default_factory=list)

# ------------------------------------------------------------------
# 2. Pydantic Schema for maintaining the schema, tables and columns
# ------------------------------------------------------------------
class ColumnSchema(BaseModel):
    name: str = Field(description= "Name of the column")
    data_type: str = Field(description= "Datatype of the column")
    nullable: bool = Field(description= "True if this column can contain null, else False")
    primary_key: bool = Field(description= "True if this is a primary key, else False")

class TableSchema(BaseModel):
    table_name: str = Field(description= "Name of the table")
    columns: List[ColumnSchema] = Field(default_factory=list)

class DatabaseSchema(BaseModel):
    tables: List[TableSchema] = Field(default_factory=list)

# ------------------------------------------------------------------
# 3. Final Pydantic Schema
# ------------------------------------------------------------------
class SQLAgentState(MessagesState):
    user_memory: list[str] = Field(default_factory=list)
    database_schema: DatabaseSchema = Field(default_factory=DatabaseSchema)
    generated_sql: str= ""
    memory_update_decision: MemoryDecision = Field(default_factory=MemoryDecision)
