import sqlite3
## Creating database of SQLITE3
def create_db():
    con=sqlite3.connect(database=r'databases/database superStore python.db')

    ##Cursor to Execute sql quries
    cur=con.cursor

    ##Executing quries
    cur.execute("CREATE TABLE IF NOT EXITS employee(eid INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL , name text,  email text, gender text, contact text, dob text, doj text, pass text, utype text, address text, salary text)")
    con.commit()
    con.close()
create_db()

# Create table with proper syntax and data types
def create_employee_table():
    try:
        con = sqlite3.connect(database=r'databases/database superStore python.db')
        cur = con.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS employee (
                eid INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                name TEXT NOT NULL,
                email TEXT UNIQUE,
                gender TEXT,
                contact TEXT,
                dob TEXT,
                doj TEXT,
                pass TEXT,
                utype TEXT,
                address TEXT,
                salary TEXT
            )
        """)
        con.commit()
        print("Table 'employee' created successfully (if it didn't exist).")
    except sqlite3.Error as err:
        print("Error creating table:", err)
    finally:
        if cur:
            cur.close()
        if con:
            con.close()

create_employee_table()