# Personal Finance App — Build Log

A running record of every command and code change we've made, in order. Use this as your reference — you don't need to memorize any of it, just know it's here to look back on.

---

## Setup Commands (Terminal)

**Check Python is installed:**
```
python --version
```

**Create a project folder:**
```
mkdir personal-finance-app
cd personal-finance-app
```

**Create a virtual environment:**
```
python -m venv venv
```

**Activate the virtual environment (Windows PowerShell):**
```
.\venv\Scripts\Activate.ps1
```
(If blocked, one-time fix: `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`)

**Create a file from the terminal:**
```
code main.py
```
(Creates the file and opens it in VS Code in one step.)

---

## Git / GitHub Commands

**One-time identity setup:**
```
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

**Connect a local folder to GitHub (first time only):**
```
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOURUSERNAME/personal-finance-app.git
git push -u origin main
```

**Every time you make progress after that:**
```
git add .
git commit -m "describe what you changed"
git push
```

**Check status / history anytime:**
```
git status
git log
```

---

## .gitignore (file content, not a terminal command)

```
venv/
__pycache__/
*.pyc
.env
```

---

## main.py — Current Full Version

```python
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
```

**Run it with:**
```
python main.py
```

---

## Concepts touched so far (for later deep-dives)

- PATH and why "add to PATH" matters during installs
- Virtual environments (`venv`) and why isolating dependencies matters
- PowerShell execution policies (why `Activate.ps1` was blocked)
- Terminal vs. editor — commands vs. file contents
- Git vs. GitHub — local tool vs. hosting site
- `.gitignore` — excluding files from version control
- Functions — organizing code into reusable named blocks
- `while True` loops — keeping a program running until told to stop
- `input()` — pausing for user text input
- SQL basics — `CREATE TABLE`, `INSERT`, `SELECT`, `SUM`
- `?` placeholders in SQL — preventing SQL injection
- `fetchone()` vs `fetchall()` — single result vs. all results

---

*This file will keep growing as we build. Ask me to update it anytime.*
