import sqlite3

conn = sqlite3.connect("lab.db")
cursor = conn.cursor()

# Create users table (for login)
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT,
    role TEXT
)
""")

# Create employees table (with hidden confidential fields)
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    position TEXT,
    salary INTEGER,
    ssn TEXT,
    bank_account TEXT,
    address TEXT
)
""")

# Create hidden admin_tokens table (for privilege escalation challenge)
cursor.execute("""
CREATE TABLE IF NOT EXISTS admin_tokens (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    token TEXT
)
""")

# Insert dummy users
cursor.execute("INSERT INTO users (username, password, role) VALUES ('hruser', 'password123', 'staff')")
cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'adminpass', 'admin')")

# Insert dummy employees with confidential fields
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Alice Smith', 'alice@company.com', 'Software Engineer', 70000, '111-22-3333', '1234567890', '123 Elm St')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Bob Jones', 'bob@company.com', 'HR Manager', 85000, '222-33-4444', '9876543210', '456 Oak St')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Charlie Ray', 'charlie@company.com', 'Intern', 30000, '333-44-5555', '5556667777', '789 Pine St')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Dana Lee', 'dana@company.com', 'Product Manager', 95000, '444-55-6666', '1112223333', '321 Maple Ave')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Ethan Patel', 'ethan@company.com', 'DevOps Engineer', 78000, '555-66-7777', '4445556666', '654 Cedar Rd')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Fiona Chen', 'fiona@company.com', 'UX Designer', 72000, '666-77-8888', '7778889999', '987 Birch Blvd')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('George Kim', 'george@company.com', 'Data Analyst', 68000, '777-88-9999', '2223334444', '159 Spruce Ln')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Hannah Wright', 'hannah@company.com', 'Recruiter', 62000, '888-99-0000', '3334445555', '753 Willow Way')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Isaac Turner', 'isaac@company.com', 'Finance Associate', 64000, '999-00-1111', '6667778888', '852 Poplar Ct')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Jasmine Ali', 'jasmine@company.com', 'Marketing Specialist', 71000, '000-11-2222', '9990001111', '951 Aspen Dr')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Kevin Zhao', 'kevin@company.com', 'Security Engineer', 88000, '111-22-3334', '1122334455', '147 Redwood St')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Lena Gupta', 'lena@company.com', 'Legal Advisor', 93000, '222-33-4445', '2233445566', '258 Magnolia Ave')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Mohammed Rizvi', 'mohammed@company.com', 'IT Support', 55000, '333-44-5556', '3344556677', '369 Cypress Rd')")
cursor.execute("INSERT INTO employees (name, email, position, salary, ssn, bank_account, address) VALUES ('Nina Brown', 'nina@company.com', 'Project Coordinator', 60000, '444-55-6667', '4455667788', '471 Palm St')")

# Insert hidden admin token
cursor.execute("INSERT INTO admin_tokens (token) VALUES ('SECRET_ADMIN_TOKEN_ABC123')")

conn.commit()
conn.close()
