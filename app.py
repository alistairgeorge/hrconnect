from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__, static_url_path="")

# --- Helper function to connect to DB ---
def get_db_connection():
    conn = sqlite3.connect("lab.db")
    return conn

# --- Home page ---
@app.route("/")
def home():
    return render_template("home.html")

def run_sql(conn: sqlite3.Connection, sql: str, params=None):
    # statements = list(filter(lambda x: len(x) > 3, [s.strip() for s in sql.split("; ") if s.strip()]))
    command_count = sql.count("INSERT") + sql.count("SELECT") + sql.count("UPDATE") + sql.count("DELETE")
    print(command_count)
    if command_count == 1:
        return conn.execute(sql, params or ())
    else:
        conn.executescript(sql)
        return None

# --- Login route (vulnerable) ---
@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    conn = get_db_connection()
    cursor = conn.cursor()

    # ❌ Vulnerable query: direct string concatenation
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    try:
        run_sql(cursor, query)
        result = cursor.fetchall()
    except Exception as e:
        conn.close()
        return f"SQL Error: {e}"

    conn.close()
    return render_template("login.html", result=result, username=username)

# --- Dashboard route (employee records) ---
@app.route("/dashboard")
def dashboard():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Display all employees
    cursor.execute("SELECT id, name, email, position, salary FROM employees")
    employees = cursor.fetchall()

    conn.close()
    return render_template("dashboard.html", employees=employees)

# --- Search route (vulnerable to SQLi) ---
@app.route("/search", methods=["POST"])
def search():
    term = request.form["term"]

    conn = get_db_connection()
    cursor = conn.cursor()

    # ❌ Vulnerable query: user input directly in LIKE clause
    query = f"SELECT id, name, email, position, salary FROM employees WHERE name LIKE '%{term}%'"
    try:
        cursor.execute(query)
        results = cursor.fetchall()
    except Exception as e:
        conn.close()
        return f"SQL Error: {e}"

    conn.close()
    return render_template("dashboard.html", employees=results)

if __name__ == "__main__":
    app.run(debug=True)
