from tkinter import messagebox
import mysql.connector;


    # Replace with your actual MySQL connection details
con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Momena.19",
        database="Inventory_System"
    )

cur = con.cursor()


grant_query = "GRANT ALL PRIVILEGES ON Inventory_System.* TO 'root'@'Localhost'"
cur.execute(grant_query)

# Commit the changes
con.commit()



print("MEOQ MWOQ")



# Create table with proper syntax and data types
# cur.execute("""
#         CREATE TABLE IF NOT EXISTS employee (
#             eid INT PRIMARY KEY AUTO_INCREMENT,
#             name VARCHAR(25) NOT NULL,
#             email VARCHAR(25) UNIQUE,  # Consider making email unique for better data integrity
#             gender VARCHAR(25),
#             contact INT,
#             dob DATE,
#             doj DATE,
#             pass VARCHAR(25),  # Consider using a more secure password hashing mechanism
#             utype VARCHAR(25),
#             address VARCHAR(100),
#             salary INT
#         )
#     """)


# cur.execute("""
#         CREATE TABLE IF NOT EXISTS products (
#             pid INT PRIMARY KEY AUTO_INCREMENT,
#             name VARCHAR(255) NOT NULL,
#             description TEXT,
#             category_id INT NOT NULL,
#             FOREIGN KEY (category_id) REFERENCES Categories(category_id),  -- Foreign key constraint
#             supplier_id INT,  -- Allow NULL for in-house products
#             FOREIGN KEY (supplier_id) REFERENCES Suppliers(supplier_id),  -- Optional foreign key
#             unit_price DECIMAL(10,2) NOT NULL,
#             stock_level INT NOT NULL
#             )
#     """)


# cur.execute("""
#                 CREATE TABLE IF NOT EXISTS Categories (
#                     category_id INT PRIMARY KEY AUTO_INCREMENT,
#                     name VARCHAR(100) NOT NULL UNIQUE  -- Ensure unique category names
#                     )
#     """)


# cur.execute("""
#         CREATE TABLE IF NOT EXISTS Suppliers (
#             supplier_id INT PRIMARY KEY AUTO_INCREMENT,
#             name VARCHAR(255) NOT NULL,
#             contact_name VARCHAR(100),
#             email VARCHAR(100) UNIQUE,  -- Ensure unique supplier emails
#             phone_number VARCHAR(20)
#             )
#     """)

# cur.execute("""
#             CREATE TABLE IF NOT EXISTS Sales (
#                 sale_id INT PRIMARY KEY AUTO_INCREMENT,
#                 employee_id INT NOT NULL,
#                 FOREIGN KEY (employee_id) REFERENCES Employees(employee_id),
#                 customer_name VARCHAR(255) NOT NULL,
#                 sale_date DATETIME NOT NULL,
#                 total_price DECIMAL(10,2) NOT NULL
#                 )
#     """)



# con.close()
# print("closed")

   





# def add(self):
#         con = mysql.connector.connect( # type: ignore
#         host="localhost",
#         user="root",
#         password="321ftwf5",
#         database="Inventory_System"
#         )

#         cur = con.cursor()

#         try:
#                     # Assuming all variables are assigned correctly in your code
#             name = self.var_name.get()
#             email = self.var_email.get()
#             gender = self.var_gender.get()
#             contact = int(self.var_contact.get())  # Convert to integer

#             # Convert dob and doj to MySQL compatible format (YYYY-MM-DD)
#             dob_formatted = datetime.datetime.strptime(self.var_dob.get(), "%Y-%m-%d").strftime('%Y-%m-%d')
#             doj_formatted = datetime.datetime.strptime(self.var_doj.get(), "%Y-%m-%d").strftime('%Y-%m-%d')

#             passw = self.var_pass.get()  # Consider using password hashing
#             utype = self.var_utype.get()
#             address = self.txt_add.get('1.0', END)
#             salary = int(self.var_salary.get())  # Convert to integer

#             if self.var_emp_id.get()=="":
#                 messagebox.showerror("Error","Employee ID is Required", parent=self.root)
#             else:
#                 cur.execute("Select * from employee where eid =?",(self.var_emp_id.get(),))
#                 row = cur.fetchone()
#                 if row!=None:
#                     messagebox.showerror("Error, This EID Already Exists!")
#                 else:
#                     cur.execute("INSERT INTO employee ( eid , name , email , gender , contact , dob , doj , pass , utype , address , salary ) values(?,?,?,?,?,?,?,?,?,?,?)", (
#                        name,
#                        email,
#                        gender,
#                        contact,

#                        dob_formatted,
#                        doj_formatted,

#                        passw,
#                        utype,
#                        address,
#                        salary,
#                     ))
                    
#                     con.commit()
#                     messagebox.showinfo("Success! Employee added",parent=self.root)

#         except Exception as ex:
#             messagebox.showerror("Error",f"Error due to : {str(ex)}", parent=self.root)            





# def add(self):
#         con = mysql.connector.connect( # type: ignore
#         host="localhost",
#         user="root",
#         password="321ftwf5",
#         database="Inventory_System"
#         )

#         cur = con.cursor()

#         try:
#                     # Assuming all variables are assigned correctly in your code
#             eid= int(self.var_emp_id.get())
#             name = self.var_name.get()
#             email = self.var_email.get()
#             gender = self.var_gender.get()
#             contact = int(self.var_contact.get())  # Convert to integer

#             # Convert dob and doj to MySQL compatible format (YYYY-MM-DD)
#             dob_formatted = datetime.datetime.strptime(self.var_dob.get(), "%Y-%m-%d").strftime('%Y-%m-%d')
#             doj_formatted = datetime.datetime.strptime(self.var_doj.get(), "%Y-%m-%d").strftime('%Y-%m-%d')

#             passw = self.var_pass.get()  # Consider using password hashing
#             utype = self.var_utype.get()
#             address = self.txt_add.get('1.0', END)
#             salary = int(self.var_salary.get())  # Convert to integer

#             if eid=="" or name=="" or email==""  or gender=="" or contact=="" or dob_formatted=="" or doj_formatted=="" or passw=="" or utype=="" or address=="" or salary=="":
#                 messagebox.showerror("Error","Employee ID is Required", parent=self.root)
#             else:
#                 cur.execute("Select * from employee where eid =?",(eid,))
#                 row = cur.fetchone()
#                 if row!=None:
#                     messagebox.showerror("Error, This EID Already Exists!")
#                 else:
#                     if address:
#                         data = (name, email, gender, contact, dob_formatted, doj_formatted, passw, utype, address, int(self.var_salary.get()))
#                     else:
#                         data = (name, email, gender, contact, dob_formatted, doj_formatted, passw, utype, None, int(self.var_salary.get()))

#                 stmt = "INSERT INTO employee (eid,name, email, gender, contact, dob, doj, pass, utype, address, salary) VALUES (%s,%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
#                 data = (eid,name, email, gender, contact, dob_formatted, doj_formatted, passw, utype, address, salary)

#                 print(data)
#                 cur.execute(stmt, data)
#                 con.commit()
#                 messagebox.showinfo("Success! Employee added",parent=self.root)

#         except Exception as ex:
#             messagebox.showerror("Error",f"Error due to : {str(ex)}", parent=self.root)            


#                          name=row['name']
                    #     email=row['email']
                    #     gender=row['gender']
                    #     contact=row['contact']
                    #     dob=row['dob']
                    #     doj=row['doj']
                    #     password=row['pass']
                    #     utype=row['utype']
                    #     address=row['address']
                    #     salary=row['salary']
                        



#                          if self.var_emp_id.get().strip() == "":
#     messagebox.showerror("Error", "Employee ID is Required", parent=self.root)
# else:
#     cursor.execute("SELECT * FROM employee WHERE eid = %s", (self.var_emp_id.get(),))
#     row = cursor.fetchone()
#     if row is None:
#         messagebox.showerror("Error", "Invalid EID!", parent=self.root)
#     else:
#         # Add the logic for what happens when the EID is valid
#         pass
                    






#                     -- Employee table
# CREATE TABLE Employee (
#     eid INT PRIMARY KEY AUTO_INCREMENT,
#     name VARCHAR(255) NOT NULL,
#     gender CHAR(25),
#     email VARCHAR(255),
#     contact VARCHAR(20),
#     Dob DATE,
#     doj DATE,
#     address VARCHAR(255)
# );

# -- Salary table
# CREATE TABLE Salary (
#     salary_id INT PRIMARY KEY AUTO_INCREMENT,
#     eid INT,
#     salary DECIMAL(10, 2),
#     CONSTRAINT fk_salary_employee FOREIGN KEY (eid) REFERENCES Employee (eid) ON DELETE SET NULL
# );

# -- UserType table
# CREATE TABLE UserType (
#     user_id INT PRIMARY KEY AUTO_INCREMENT,
#     eid INT,
#     utype VARCHAR(50),
#     CONSTRAINT fk_usertype_employee FOREIGN KEY (eid) REFERENCES Employee (eid) ON DELETE SET NULL
# );

# -- Product table
# CREATE TABLE Product (
#     pid INT PRIMARY KEY,
#     name VARCHAR(255) NOT NULL,
#     description TEXT,
#     cat_id INT,
#     unit_price DECIMAL(10, 2),
#     brand_id INT,
#     CONSTRAINT fk_product_category FOREIGN KEY (cat_id) REFERENCES Category (cat_id) ON DELETE SET NULL,
#     CONSTRAINT fk_product_brand FOREIGN KEY (brand_id) REFERENCES Brand (brand_id) ON DELETE SET NULL
# );

# -- Category table
# CREATE TABLE Category (
#     cat_id INT PRIMARY KEY,
#     name VARCHAR(255) NOT NULL
# );

# -- Brand table
# CREATE TABLE Brand (
#     brand_id INT PRIMARY KEY,
#     name VARCHAR(255) NOT NULL
# );

# -- Stock table
# CREATE TABLE Stock (
#     stock_id INT PRIMARY KEY AUTO_INCREMENT,
#     pid INT,
#     quantity INT,
#     CONSTRAINT fk_stock_product FOREIGN KEY (pid) REFERENCES Product (pid) ON DELETE SET NULL
# );

# -- Supplier table
# CREATE TABLE Supplier (
#     supplier_id INT PRIMARY KEY,
#     contact VARCHAR(20),
#     email VARCHAR(255),
#     name VARCHAR(255),
#     phone VARCHAR(20)
# );

# -- Expiry table
# CREATE TABLE Expiry (
#     stock_id INT,
#     exp_id INT,
#     supplier_id INT,
#     CONSTRAINT fk_expiry_stock FOREIGN KEY (stock_id) REFERENCES Stock (stock_id) ON DELETE SET NULL,
#     CONSTRAINT fk_expiry_supplier FOREIGN KEY (supplier_id) REFERENCES Supplier (supplier_id) ON DELETE SET NULL
# );

# -- Sale table
# CREATE TABLE Sale (
#     sale_id INT PRIMARY KEY AUTO_INCREMENT,
#     eid INT,
#     cus_name VARCHAR(255),
#     sale_date DATE,
#     price DECIMAL(10, 2),
#     CONSTRAINT fk_sale_employee FOREIGN KEY (eid) REFERENCES Employee (eid) ON DELETE SET NULL
# );

# -- Log table
# CREATE TABLE LogSale (
#     log_id INT PRIMARY KEY AUTO_INCREMENT,
#     sale_id INT,
#     log_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
#     CONSTRAINT fk_log_sale FOREIGN KEY (sale_id) REFERENCES Sale (sale_id) ON DELETE SET NULL
# );

# -- LogEmployee table
# CREATE TABLE LogEmployee (
#     log_id INT,
#     eid INT,
#     CONSTRAINT fk_log_employee FOREIGN KEY (eid) REFERENCES Employee (eid) ON DELETE SET NULL,
#     CONSTRAINT fk_log_emplog FOREIGN KEY (log_id) REFERENCES Log (log_id) ON DELETE SET NULL
# );
