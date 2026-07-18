import sqlite3
from pathlib import Path

def establish_connection():

    # 1. Establish SQLite connection
    db_path = Path(__file__).parent / "northwind.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    return conn, cursor

def list_all_tables(cursor):
    
    # 2. List all tables
    cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type='table';
    """)

    tables = cursor.fetchall()
    return tables

def query_table(cursor):

    # 3. Query any table
    table_name = input("\nEnter table name: ")

    query = f"SELECT * FROM {table_name} LIMIT 10;"
    cursor.execute(query)

    rows = cursor.fetchall()

    print(f"\nFirst 10 rows from {table_name}:\n")
    for row in rows:
        print(row)


if __name__ == "__main__":

    # 1. Establish connection
    cursor, conn = establish_connection()

    # 2. Check all the table names 
    list_all_tables(cursor=cursor)

    # 3. Query the table
    query_table(cursor=cursor)

    # Close connection
    conn.close()