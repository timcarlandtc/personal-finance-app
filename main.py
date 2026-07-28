import sqlite3

def connect_db():
    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT,
            description TEXT
        )
    """)
    conn.commit()
    return conn, cursor

def add_transaction(cursor, conn, date, amount, category, description):
    cursor.execute("""
        INSERT INTO transactions (date, amount, category, description)
        VALUES (?, ?, ?, ?)
    """, (date, amount, category, description))
    conn.commit()
    print("Transaction added.")

def view_transactions(cursor):
    cursor.execute("SELECT * FROM transactions")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

if __name__ == "__main__":
    conn, cursor = connect_db()

    # Test: add one transaction and view all
    add_transaction(cursor, conn, "2026-07-26", -45.20, "Groceries", "Trader Joe's")
    view_transactions(cursor)

    conn.close()