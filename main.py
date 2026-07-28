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

def show_total(cursor):
    cursor.execute("SELECT SUM(amount) FROM transactions")
    total = cursor.fetchone()[0]
    total = total if total else 0
    print(f"Current balance: ${total:.2f}")

def main_menu():
    conn, cursor = connect_db()

    while True:
        print("\n--- Personal Finance Tracker ---")
        print("1. Add transaction")
        print("2. View all transactions")
        print("3. Show total balance")
        print("4. Quit")
        choice = input("Choose an option: ")

        if choice == "1":
            date = input("Date (YYYY-MM-DD): ")
            amount = float(input("Amount (negative for expense, positive for income): "))
            category = input("Category: ")
            description = input("Description: ")
            add_transaction(cursor, conn, date, amount, category, description)

        elif choice == "2":
            view_transactions(cursor)

        elif choice == "3":
            show_total(cursor)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option, try again.")

    conn.close()

if __name__ == "__main__":
    main_menu()
    