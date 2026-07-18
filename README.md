1) The project directory is as follows:

sql-agent/
│
├── app/
│    ├── 1_app.py                          # Entry point
|    ├── 2_graph.py                        # Graph implementation
│    ├── 3_prompts.py                      # Prompt templates
│    ├── 4_tools.py                        # Search and utility tools
│    ├── 5_memory.py                       # Long-term memory using PostgreSaver
│    ├── 6_pydantic_schemas.py             # Pydantic models
│    ├── 7_utils.py                        # LLM configuration
│
│
├── database/
│   ├── northwind.db
│   ├── schema.sql
│   
├── requirements.txt
└── README.md

2) Features:
| Feature                   | Will implement?                   |
| ------------------------- | --------------------------------- |
| LangGraph StateGraph      | ✅                                 |
| PostgreSaver Checkpointer | ✅                                 |
| Short-Term Memory         | ✅                                 |
| Long-Term Memory          | ✅                                 |
| Native Tool Calling       | ✅                                 |
| Internet Search           | ✅ (for SQL syntax/docs if needed) |
| LCEL                      | ✅                                 |
| Pydantic Output           | ✅                                 |
| Conditional Edges         | ✅                                 |
| Streaming                 | Optional                           |

3) V1 version:

          START
            │
            ▼
    Retrieve User Memory (Modify it if needed, basis the user query)
            │
            ▼
   Retrieve Database Schema
            │
            ▼
    Generate SQL Query
            │
            ▼
           END

4) Logic for Memory: Same as LTM Notes

5) Logic for retrieve_schema():

Create an empty list called database_tables
  
FOR every table
 
        Create an empty list called table_columns
 
        FOR every column in this table
 
                Build a ColumnSchema object
                Append it to table_columns
 
        Build a TableSchema object
 
                table_name
                columns = table_columns
 
        Append TableSchema to database_tables
 
After all tables are processed, build DatabaseSchema
        tables = database_tables
  
Return DatabaseSchema

6) Logic for generate_sql():



7) NOTE: Scope of improvement:

(a) Add visuals after SQL generation
(b) Memory management using semantic search and only fetching the relevant piece of schema basis the user query
(c) Memory management in 2 steps:
    - Get candidate Memory info
    - Filter the candidates to generate the final memory
(d) Make it a full Text-to-SQL Agent 
(e) Use PostgreSaver and checkpointer



