from connectDb import connect

def create_tables():
    connection = connect()
    cursor = connection.cursor()
    
    # Create employee table
    cursor.execute("""CREATE TABLE IF NOT EXISTS employee (
            eid INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(25) NOT NULL,
            email VARCHAR(25) UNIQUE,  
            gender VARCHAR(25),
            contact INT,
            dob DATE,
            doj DATE,
            pass VARCHAR(25),
            utype VARCHAR(25),
            address VARCHAR(100),
            salary INT)""")
    
    # Create salary table
    cursor.execute("""CREATE TABLE IF NOT EXISTS salary (
            salary_id INT PRIMARY KEY AUTO_INCREMENT,
            eid INT,
            salary INT,
            effective_date DATE,
            FOREIGN KEY (eid) REFERENCES employee(eid))""")
    
    # Create logsale table if it doesn't exist
    cursor.execute("""CREATE TABLE IF NOT EXISTS logsale (
            log_id INT PRIMARY KEY AUTO_INCREMENT,
            sale_id INT,
            log_date DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (sale_id) REFERENCES Sale(sale_id))""")
    
    # Migrate existing salary data from employee table to salary table
    try:
        cursor.execute("""
            INSERT INTO salary (eid, salary, effective_date)
            SELECT eid, salary, doj
            FROM employee
            WHERE salary IS NOT NULL
            AND NOT EXISTS (
                SELECT 1 FROM salary s 
                WHERE s.eid = employee.eid
            )
        """)
        connection.commit()
        print("Salary data migrated successfully")
    except Exception as e:
        print(f"Error migrating salary data: {str(e)}")
    
    connection.commit()
    print("Tables created successfully")

create_tables()
