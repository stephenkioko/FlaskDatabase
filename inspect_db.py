import sqlite3
import os

db_path = "instance/students.db"

if not os.path.exists(db_path):
    print("database file not found", db_path)

else:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    print("connected to database", db_path)

    #show tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    if tables:
        print("\n tables found:")
        for table in tables:
            print("-", table[0])

            #show first table for each table
        for table in tables:
            print(f"\n---Data in  {table[0]}---")
            cursor.execute(f"SELECT * FROM {table[0]} LIMIT 5;")
            rows = cursor.fetchall()
            if rows:
                for row in rows:
                    print(row)
            else:
                    print("no data found")
    else:
        print("no tables found")

    conn.close()