import sqlite3

# 1. Connect to the database (creates the file if it doesn't exist)
conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

# 2. Create a table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER
    )
""")

# 3. Insert data (always use '?' placeholders to prevent SQL injection)
cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Alice", 30))
conn.commit()  # Save the changes

# 4. Read data back
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()
for row in rows:
    print(row)  # Output: (1, 'Alice', 30)

# 5. Close the connection
conn.close()
