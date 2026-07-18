from app.utils import *
from app.prompts import *
from app.pydantic_schema import *
from database.db_check import establish_connection, list_all_tables

def load_and_update_memory(state: SQLAgentState, config: RunnableConfig, store: BaseStore):

    user_id = config["configurable"]["user_id"]
    namespace = ("user", user_id, "details")

    # --------------------------------------------------
    # Load existing memories
    # --------------------------------------------------
    existing_items = store.search(namespace)

    existing_texts = []
    for item in existing_items:
        curr_item = item.value.get("data")
        if curr_item:
            existing_texts.append(curr_item)

    # --------------------------------------------------
    # Create user_details_content
    # --------------------------------------------------
    if existing_texts:
        user_details_content = "\n".join(
            f' - {text}'
            for text in existing_texts
        )

    else:
        user_details_content = "(empty)"

    # take latest user message
    last_msg = state["messages"][-1].content

    chain = memory_prompt | model 
    response = chain.invoke({"message": last_msg,  "user_details_content": user_details_content})
    clean_response = parse_llm_json(response.content)
    decision = MemoryDecision.model_validate_json(clean_response)
    
    # Write to store (LTM)
    if decision.should_write:
        for mem in decision.memories:
            if mem.is_new:
                store.put(namespace, generate_uuid(), {"data": mem.text})

    # Return updated memory now
    updated_texts = []
    updated_items = store.search(namespace)

    for item in updated_items:
        updated_texts.append(item)

    return {"user_memory": updated_texts}

def retrieve_schema(state: SQLAgentState):
    
    # Establish SQLite connection and get all the tables
    conn,cursor = establish_connection()
    tables = list_all_tables(cursor=cursor) # There are total 14 tables

    schema_tables = [] # This will store all the tables inside TableSchema
    for table in tables: # Iterate over all the tables
        
        table_name = table[0]
        cursor.execute(f'PRAGMA table_info("{table_name}");')
        rows = cursor.fetchall()

        table_columns = [] # This will store all the columns inside ColumnSchema
        for row in rows: # Iterate over every row in each table

            column_schema = ColumnSchema(
                name = row[1],
                data_type = row[2],
                nullable = not bool(row[3]),
                primary_key = (row[5] > 0) # Composite PK have values > 0
            )

            table_columns.append(column_schema) # Append all the columns to table_columns

        # Create TableSchema 
        table_schema = TableSchema(
            table_name = table_name,
            columns = table_columns
        )

        schema_tables.append(table_schema) # Append all the tabels to schema_tables

    conn.close()

    # Create DatabaseSchema
    database_schema = DatabaseSchema(tables = schema_tables)
    return {"database_schema": database_schema}

def generate_sql(state: SQLAgentState):

    # 1a. Format the database_schema to text
    database_schema = state['database_schema']
    formatted_text_schema = format_schema(database_schema)

    # 1b. Fetch the required fields
    user_question = state['messages'][-1].content

    # 2. Convert the user_memory to text
    user_memory = state['user_memory']
    user_memory = format_user_memory(user_memory)

    # 3. Chain all the components together
    chain = sql_generation_prompt | model
    
    # 4. Generate the SQL
    response = chain.invoke({'user_question': user_question, "user_memory": user_memory, "formatted_text_schema":formatted_text_schema})
    generated_sql = response.content.strip()

    return {'generated_sql': generated_sql}

workflow = workflow = StateGraph(SQLAgentState)

workflow.add_node('load_and_update_memory', load_and_update_memory)
workflow.add_node('retrieve_schema', retrieve_schema)
workflow.add_node('generate_sql', generate_sql)

workflow.add_edge(START,'load_and_update_memory')
workflow.add_edge('load_and_update_memory', 'retrieve_schema')
workflow.add_edge('retrieve_schema', 'generate_sql')
workflow.add_edge('generate_sql', END)

unique_id = generate_uuid()
config = {"configurable": {"user_id": unique_id}}
initial_state = {"messages": [HumanMessage(content=content)]}   

graph = workflow.compile(store=store)
out = graph.invoke(initial_state, config=config)
print(out['generated_sql'])

# DB_URI = "postgresql://postgres:postgres@localhost:5442/postgres?sslmode=disable"
# with PostgresStore.from_conn_string(DB_URI) as checkpointer:
    
#     graph = workflow.compile(checkpointer=checkpointer)
#     uuid = generate_uuid()
#     config = {"configurable": {"user_id": uuid}}

#     res = graph.invoke({"messages": [{"role": "user", "content": "What are the top 5 regions by sales?"}]}, config)
#     print(res)


