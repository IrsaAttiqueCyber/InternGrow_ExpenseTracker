import sqlite3
import hashlib
import os

DB_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expense_tracker.db")

def get_connection():
    """Returns a SQLite database connection."""
    return sqlite3.connect(DB_NAME)

def initialize_database():
    """Initializes the database schema for Users and Expenses."""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Users Table 
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)
    
    # Expenses Table 
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)
    
    conn.commit()
    conn.close()

# User Authentication Functions
def hash_password(password):
    """Hashes a password using SHA-256 for secure storage."""
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    """Registers a new user in the database."""
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", 
                       (username, hash_password(password)))
        conn.commit()
        return True, "User registered successfully!"
    except sqlite3.IntegrityError:
        return False, "Username already exists."
    finally:
        conn.close()

def login_user(username, password):
    """Authenticates a user against stored hashed passwords."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username FROM users WHERE username = ? AND password = ?", 
                   (username, hash_password(password)))
    user = cursor.fetchone()
    conn.close()
    if user:
        return True, user[0], user[1] # (Success, user_id, username)
    return False, None, "Invalid username or password."

# Expense CRUD & Search Operations
def add_expense(user_id, title, amount, category, date):
    """Inserts a new expense record into the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO expenses (user_id, title, amount, category, date)
        VALUES (?, ?, ?, ?, ?)
    """, (user_id, title, float(amount), category, date))
    conn.commit()
    conn.close()

def fetch_expenses(user_id, search_query=""):
    """Fetches expenses for a specific user with optional search filtering."""
    conn = get_connection()
    cursor = conn.cursor()
    if search_query:
        query = "%" + search_query + "%"
        cursor.execute("""
            SELECT id, title, amount, category, date FROM expenses 
            WHERE user_id = ? AND (title LIKE ? OR category LIKE ?)
            ORDER BY date DESC
        """, (user_id, query, query))
    else:
        cursor.execute("""
            SELECT id, title, amount, category, date FROM expenses 
            WHERE user_id = ? ORDER BY date DESC
        """, (user_id,))
    
    rows = cursor.fetchall()
    conn.close()
    return rows

def update_expense(expense_id, title, amount, category, date):
    """Updates an existing expense record."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE expenses 
        SET title = ?, amount = ?, category = ?, date = ?
        WHERE id = ?
    """, (title, float(amount), category, date, expense_id))
    conn.commit()
    conn.close()

def delete_expense(expense_id):
    """Deletes an expense record by its ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()

def get_category_totals(user_id):
    """Aggregates expense totals grouped by category for Charting."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT category, SUM(amount) FROM expenses 
        WHERE user_id = ? GROUP BY category
    """, (user_id,))
    data = cursor.fetchall()
    conn.close()
    return data

if __name__ == "__main__":
    initialize_database()
    print("SQLite Database Initialized Successfully!")