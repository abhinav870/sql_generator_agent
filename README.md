# 🤖 SQL Generator Agent using LangGraph

An AI-powered **Text-to-SQL Agent** built using **LangGraph**, **LangChain**, **Pydantic**, and **SQLite** that converts natural language questions into SQL queries.

The project demonstrates how modern Agentic AI applications can leverage **memory**, **structured outputs**, **tool calling**, and **graph-based workflows** to solve real-world problems.

---

# 🚀 Features

| Feature                                    |   Status   |
| :----------------------------------------- | :--------: |
| LangGraph StateGraph                       |      ✅     |
| PostgreSaver Checkpointer                  |      ✅     |
| Short-Term Memory                          |      ✅     |
| Long-Term Memory                           |      ✅     |
| Native Tool Calling                        |      ✅     |
| Internet Search (SQL syntax/documentation) |      ✅     |
| LCEL (LangChain Expression Language)       |      ✅     |
| Pydantic Structured Output                 |      ✅     |
| Conditional Edges                          |      ✅     |
| Streaming Responses                        | 🔄 Planned |

---

# 🏗️ Project Structure

```text
sql-agent/
│
├── app/
│   ├── 1_app.py                      # Entry point
│   ├── 2_graph.py                    # LangGraph workflow
│   ├── 3_prompts.py                  # Prompt templates
│   ├── 4_tools.py                    # Search & utility tools
│   ├── 5_memory.py                   # Memory management
│   ├── 6_pydantic_schemas.py         # Pydantic models
│   └── 7_utils.py                    # LLM configuration
│
├── database/
│   ├── northwind.db                  # Sample SQLite database
│   └── schema.sql                    # Database schema
│
├── requirements.txt
└── README.md
```

---

# ⚙️ Tech Stack

* Python
* LangGraph
* LangChain
* Pydantic
* SQLite
* PostgreSaver
* Hugging Face LLMs
* LCEL (LangChain Expression Language)

---

# 🔄 Workflow (Version 1)

```text
          START
            │
            ▼
Retrieve User Memory
(Update if required)
            │
            ▼
Retrieve Database Schema
            │
            ▼
Generate SQL Query
            │
            ▼
            END
```

---

# 🧠 Memory Management

The agent maintains conversational context through two types of memory.

### Short-Term Memory

* Maintains the current conversation state.
* Preserves session context throughout the interaction.

### Long-Term Memory

* Stores useful user preferences.
* Retrieves historical conversation context.
* Updates stored memory whenever required.

This enables the agent to generate more personalized and context-aware SQL queries.

---

# 📊 Database Schema Retrieval Logic

Before generating SQL, the database schema is converted into structured **Pydantic** objects.

### Pseudocode

```text
Create empty list database_tables

FOR every table

    Create empty list table_columns

    FOR every column

        Build ColumnSchema

        Append to table_columns

    Build TableSchema

        table_name
        columns = table_columns

    Append TableSchema
    to database_tables

Build DatabaseSchema

    tables = database_tables

Return DatabaseSchema
```

---

# 🤖 SQL Generation Logic

```text
Receive User Question
        │
        ▼
Retrieve User Memory
        │
        ▼
Retrieve Database Schema
        │
        ▼
Construct Prompt
        │
        ▼
Generate SQL Query using LLM
        │
        ▼
Validate Structured Output
(Pydantic)
        │
        ▼
Return SQL Query
```

---

# 📁 Structured Output using Pydantic

The LLM returns structured responses using **Pydantic models**, providing:

* Consistent response format
* Easier downstream processing
* Strong schema validation
* Reduced hallucinations

---

# 🔍 Tool Calling

The agent currently supports tool calling for:

* SQL syntax lookup
* SQL documentation lookup
* Utility functions

The architecture is designed to support additional tools in future versions.

---

# 💡 Why LangGraph?

LangGraph enables:

* Stateful execution
* Graph-based orchestration
* Memory integration
* Conditional routing
* Easy extensibility
* Production-ready AI workflows

---

# 📈 Future Improvements

The following enhancements are planned for future versions of the project:

* 📊 Generate visualizations (charts and graphs) from SQL query results.
* 🧠 Implement semantic schema retrieval to fetch only the relevant database tables and columns based on the user's query, reducing prompt size and improving accuracy.
* 💾 Enhance memory management using a two-stage retrieval pipeline:

  * Retrieve candidate memory entries.
  * Rank and filter candidates to construct the final context passed to the LLM.
* 🤖 Evolve the project into a complete **Text-to-SQL Agent** capable of:

  * Generating SQL queries.
  * Executing SQL against the database.
  * Explaining query results.
  * Producing visual insights from the returned data.
* 🔄 Integrate **PostgreSaver** as the checkpointer to enable persistent conversation state and long-term memory across sessions.
* 🌐 Extend support to multiple database systems such as PostgreSQL, MySQL, SQL Server, and Snowflake.
* ✅ Add SQL validation and automatic query correction before execution.
* ⚡ Support streaming responses for an improved user experience.
* 👤 Introduce Human-in-the-Loop (HITL) review for complex or high-impact SQL queries.
* 📈 Add an evaluation framework to benchmark SQL generation accuracy and overall agent performance.

---

# 👨‍💻 Author

**Abhinav Garg**

If you found this project useful, consider giving it a ⭐ on GitHub!
