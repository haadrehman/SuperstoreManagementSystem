from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from connectDb import connect


class employeeClass:
    def __init__(self, root, dashboard=None):
        self.root = root
        self.dashboard = dashboard
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Management System")
        self.root.config(bg="#f0f0f0")  # Light gray background for better readability
        self.root.focus_force()

        # Set ttk theme to 'clam' for color support on macOS
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "Black.TButton",
            foreground="white",
            background="#000000",
            font=("time new roman", 10),
            borderwidth=0,
            focusthickness=3,
            focuscolor="none"
        )
        style.map(
            "Black.TButton",
            background=[("active", "#222222")]
        )

        ##==================================================
        ## ALL VARIABLES
        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()

        self.var_emp_id = StringVar()
        self.var_gender = StringVar()
        self.var_contact = StringVar()
        self.var_name = StringVar()
        self.var_dob = StringVar()
        self.var_doj = StringVar()
        self.var_email = StringVar()
        self.var_pass = StringVar()
        self.var_utype = StringVar()
        self.var_address = StringVar()
        self.var_salary = StringVar()

        ## Search Frame
        SearchFrame = LabelFrame(
            self.root,
            text="Search Employees",
            font=("goudy old style", 12),
            bd=2,
            relief=RIDGE,
            bg="#e6f7ff",  # Light blue-gray background
            fg="black",  # Black text
        )
        SearchFrame.place(x=250, y=20, width=600, height=70)

        ## Option
        cmb_search = ttk.Combobox(
            SearchFrame,
            textvariable=self.var_searchby,
            values=("Select", "Email", "Name", "Contact"),
            state="readonly",
            justify=CENTER,
            font=("time new roman", 10),
        )
        cmb_search.place(x=10, y=10, width=180)
        cmb_search.current(0)

        txt_search = Entry(
            SearchFrame,
            textvariable=self.var_searchtxt,
            font=("time new roman", 10),
            bg="white",
            fg="black",
        )
        txt_search.place(x=200, y=10)

        # Make Search button dark and visible using ttk and clam
        btn_search = ttk.Button(
            SearchFrame,
            text="Search",
            command=self.search,
            style="Black.TButton"
        )
        btn_search.place(x=410, y=9, width=150, height=30)

        ## Title
        Label(
            self.root,
            text="Employee Details",
            font=("goudy old style", 15, "bold"),
            bg="#004d80",  # Dark blue background
            fg="white",  # White text
        ).place(x=50, y=100, width=1000)

        ## Content
        ## Row 1
        Label(
            self.root,
            text="Employee ID",
            font=("goudy old style", 12),
            bg="#f0f0f0",  # Light gray background
            fg="black",  # Black text
        ).place(x=50, y=150)
        Label(
            self.root,
            text="Gender",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=350, y=150)
        Label(
            self.root,
            text="Contact",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=750, y=150)

        txt_empid = Entry(
            self.root,
            textvariable=self.var_emp_id,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=150, y=150, width=180)
        cmb_gender = ttk.Combobox(
            self.root,
            textvariable=self.var_gender,
            values=("Select", "Male", "Female"),
            state="readonly",
            justify=CENTER,
            font=("time new roman", 10),
        )
        cmb_gender.place(x=500, y=150, width=180)
        cmb_gender.current(0)
        txt_contact = Entry(
            self.root,
            textvariable=self.var_contact,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=850, y=150, width=180)

        ## Row 2
        Label(
            self.root,
            text="Name",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=50, y=190)
        Label(
            self.root,
            text="Date Of Birth",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=350, y=190)
        Label(
            self.root,
            text="Date of Joining",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=750, y=190)

        txt_name = Entry(
            self.root,
            textvariable=self.var_name,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=150, y=190, width=180)
        txt_dob = Entry(
            self.root,
            textvariable=self.var_dob,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=500, y=190, width=180)
        txt_doj = Entry(
            self.root,
            textvariable=self.var_doj,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=850, y=190, width=180)

        ## Row 3
        lbl_email = Label(
            self.root,
            text="Email",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=50, y=230)
        lbl_pass = Label(
            self.root,
            text="Password",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=350, y=230)
        lbl_utype = Label(
            self.root,
            text="User Type",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=750, y=230)

        txt_email = Entry(
            self.root,
            textvariable=self.var_email,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=150, y=230, width=180)
        txt_pass = Entry(
            self.root,
            textvariable=self.var_pass,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=500, y=230, width=180)
        cmb_utype = ttk.Combobox(
            self.root,
            textvariable=self.var_utype,
            values=("Admin", "Employee"),
            state="readonly",
            justify=CENTER,
            font=("time new roman", 10),
        )
        cmb_utype.place(x=850, y=230, width=180)
        cmb_utype.current(0)

        ## Row 4
        lbl_add = Label(
            self.root,
            text="Address",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=50, y=270)
        lbl_Salary = Label(
            self.root,
            text="Salary",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=500, y=270)

        self.txt_add = Text(self.root, font=("goudy old style", 12), bg="white", fg="black")
        self.txt_add.place(x=150, y=270, width=300, height=60)
        txt_salary = Entry(
            self.root,
            textvariable=self.var_salary,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=600, y=270, width=180)

        ## Buttons (ttk for macOS color support)
        btn_add = ttk.Button(
            self.root,
            text="Save",
            command=self.add,
            style="Black.TButton"
        )
        btn_add.place(x=500, y=305, width=110, height=28)
        btn_update = ttk.Button(
            self.root,
            text="Update",
            command=self.update,
            style="Black.TButton"
        )
        btn_update.place(x=620, y=305, width=110, height=28)
        btn_delete = ttk.Button(
            self.root,
            text="Delete",
            command=self.delete,
            style="Black.TButton"
        )
        btn_delete.place(x=740, y=305, width=110, height=28)
        btn_clear = ttk.Button(
            self.root,
            text="Clear",
            command=self.clear,
            style="Black.TButton"
        )
        btn_clear.place(x=860, y=305, width=110, height=28)

        ## Employee Details Table
        emp_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#e6f7ff")  # Light blue-gray background
        emp_frame.place(x=0, y=350, relwidth=1, height=150)

        scrolly = Scrollbar(emp_frame, orient=VERTICAL)
        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)

        self.EmployeeTable = ttk.Treeview(
            emp_frame,
            columns=("eid", "name", "email", "gender", "contact", "dob", "doj", "pass", "utype", "address", "salary"),
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set,
        )
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.EmployeeTable.xview)
        scrolly.config(command=self.EmployeeTable.yview)
        self.EmployeeTable.heading("eid", text="EMP ID")
        self.EmployeeTable.heading("name", text="Name")
        self.EmployeeTable.heading("email", text="Email")
        self.EmployeeTable.heading("gender", text="Gender")
        self.EmployeeTable.heading("contact", text="Contact")
        self.EmployeeTable.heading("dob", text="Date of Birth")
        self.EmployeeTable.heading("doj", text="Date of Joining")
        self.EmployeeTable.heading("pass", text="Password")
        self.EmployeeTable.heading("utype", text="User Type")
        self.EmployeeTable.heading("address", text="Address")
        self.EmployeeTable.heading("salary", text="Salary")
        self.EmployeeTable["show"] = "headings"

        self.EmployeeTable.column("eid", width=90)
        self.EmployeeTable.column("name", width=100)
        self.EmployeeTable.column("email", width=100)
        self.EmployeeTable.column("gender", width=100)
        self.EmployeeTable.column("contact", width=100)
        self.EmployeeTable.column("dob", width=100)
        self.EmployeeTable.column("doj", width=100)
        self.EmployeeTable.column("pass", width=100)
        self.EmployeeTable.column("utype", width=100)
        self.EmployeeTable.column("address", width=100)
        self.EmployeeTable.column("salary", width=100)

        self.EmployeeTable.pack(fill=BOTH, expand=1)
        self.EmployeeTable.bind("<ButtonRelease-1>", self.get_data)

        self.show()


##========================================================================================================================
    def add(self):
        name = self.var_name.get()
        
        name = self.var_name.get()
        email = self.var_email.get()
        gender = self.var_gender.get()
        contact = self.var_contact.get()  # Convert to integer

                    # Convert dob and doj to MySQL compatible format (YYYY-MM-DD)
        dob_formatted = self.var_dob.get()
        doj_formatted = self.var_doj.get()

        passw = self.var_pass.get()  # Consider using password hashing
        utype = self.var_utype.get()
        address = self.txt_add.get('1.0', END)
        salary = self.var_salary.get() # Convert to integer
        # Connect to the database
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                   
                            
                    
                       

                # Execute the SQL query to insert data into the employee table
                        cursor.execute("""INSERT INTO employee (name, email, gender, contact, Dob, doj, pass,  address, salary) 
                                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                                (name, email, gender, contact, dob_formatted, doj_formatted, passw,  address, salary))
                        empId = cursor.lastrowid
                        cursor.execute("INSERT INTO usertype(eid, utype) VALUES(%s, %s)", (empId, utype))
                    
                        cursor.execute("Select * from employee where eid =%s",(self.var_emp_id.get(),))
                        row = cursor.fetchone()
                        if row!=None:
                            messagebox.showerror("Error, This EID Already Exists!", parent=self.root)
                        else:
                   
                        




                            connection.commit()
                            messagebox.showinfo("Success", "Employee Added Successfully", parent=self.root)
                            self.show()
                            # Update dashboard counts
                            if self.dashboard:
                                self.dashboard.update_counts()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()


    def show(self):
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT e.eid, e.name, e.email, e.gender, e.contact, e.dob, e.doj, e.pass, u.utype, e.address, e.salary FROM employee e JOIN usertype u ON u.eid = e.eid")
                    rows = cursor.fetchall()

                    # Clear the Treeview widget
                    self.EmployeeTable.delete(*self.EmployeeTable.get_children())
                    
                    # Insert data into the Treeview
                    for row in rows:
                        # Extract values from the row
                        values = (
                            row['eid'], row['name'], row['email'], row['gender'], row['contact'],
                            row['dob'], row['doj'], row['pass'], row['utype'], row['address'], row['salary']
                        )
                        # Insert the tuple of values into the Treeview
                        self.EmployeeTable.insert('', END, values=values)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()



    def get_data(self, ev):
        try:
            # Get the selected item from the Treeview
            selected_item = self.EmployeeTable.selection()[0]
            # Extract values from the selected item
            values = self.EmployeeTable.item(selected_item, 'values')
            
            # Ensure the values are in the correct order as per the Treeview columns
            self.var_emp_id.set(values[0])
            self.var_name.set(values[1])
            self.var_email.set(values[2])
            self.var_gender.set(values[3])
            self.var_contact.set(values[4])
            self.var_dob.set(values[5])
            self.var_doj.set(values[6])
            self.var_pass.set(values[7])
            self.var_utype.set(values[8])
            self.txt_address.delete('1.0', END)
            self.txt_address.insert(END, values[9])
            self.var_salary.set(values[10])
        except IndexError:
            # If no item is selected, do nothing
            pass




    def update(self):
        # Retrieve data from tkinter variables
        name = self.var_name.get()
        email = self.var_email.get()
        gender = self.var_gender.get()
        contact = self.var_contact.get()
        dob_formatted = self.var_dob.get()
        doj_formatted = self.var_doj.get()
        passw = self.var_pass.get()
        utype = self.var_utype.get()
        address = self.txt_add.get('1.0', END)
        salary = self.var_salary.get()
        
        # Get the employee ID
        emp_id = self.var_emp_id.get()
        
        # Check if employee ID is provided
        if emp_id.strip() == "":
            messagebox.showerror("Error", "Employee ID is required", parent=self.root)
            return
        
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    # Check if employee with provided ID exists
                    cursor.execute("SELECT * FROM employee WHERE eid = %s", (emp_id,))
                    row = cursor.fetchone()
                    if row is None:
                        messagebox.showerror("Error", "Invalid Employee ID!", parent=self.root)
                    else:
                        # Execute the SQL query to update employee data
                        cursor.execute("""UPDATE employee SET name=%s, email=%s, gender=%s, 
                                        contact=%s, Dob=%s, doj=%s, pass=%s, address=%s, 
                                        salary=%s WHERE eid=%s""",
                                    (name, email, gender, contact, dob_formatted, doj_formatted, 
                                        passw, address, salary, emp_id))
                        
                        # Update user type
                        cursor.execute("UPDATE usertype SET utype = %s WHERE eid = %s", (utype, emp_id))
                        
                        # Commit changes to the database
                        connection.commit()
                        
                        # Display success message
                        messagebox.showinfo("Success", "Employee Updated Successfully", parent=self.root)
                        
                        # Refresh employee list
                        self.show()
                        # Update dashboard counts
                        if self.dashboard:
                            self.dashboard.update_counts()
        except Exception as ex:
            # Display error message if an exception occurs
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
            # Close database connection
            if connection:
                connection.close()


     

    def delete(self):
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    if self.var_emp_id.get()==" " :
                        messagebox.showerror("Error","Employee ID is Required", parent=self.root)
                    else:
                        cursor.execute("Select * from employee where eid =%s",(self.var_emp_id.get(),))
                        row = cursor.fetchone()
                        if row==None:
                            messagebox.showerror("Error, Invalid EID!", parent=self.root)
                        else:
                            op=messagebox.askyesno("Confirm Deleting the User?", parent=self.root)
                            if op==True:

                                cursor.execute("Delete from employee where eid=%s",(self.var_emp_id.get(),))
                                connection.commit()
                                messagebox.showinfo("Success", "Employee Deleted Successfully", parent=self.root)
                                
                                self.clear()
                                # Update dashboard counts
                                if self.dashboard:
                                    self.dashboard.update_counts()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()            



    def clear(self):
        self.var_emp_id.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select")
        self.var_contact.set("")
        self.var_dob.set("")
        self.var_doj.set("")
        self.var_pass.set("")
        self.var_utype.set("Admin")
        self.txt_address.delete('1.0',END)
        
        self.var_salary.set("")
        self.show()


    def search(self):
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    if self.var_searchby.get() == "Select" or self.var_searchby.get() == "":
                        messagebox.showerror("Error! Search by using Options", parent=self.root)
                    else:
                        # Use parameterized query to prevent SQL injection
                        query = f"SELECT * FROM employee WHERE {self.var_searchby.get()} LIKE %s"
                        cursor.execute(query, ('%' + self.var_searchtxt.get() + '%',))
                        rows = cursor.fetchall()
                        
                        if len(rows) != 0:
                            self.EmployeeTable.delete(*self.EmployeeTable.get_children())
                            for row in rows:
                                 # Extract values from the dictionary and convert to tuple
                                    values = tuple(row.values())
                                    # Insert the tuple of values into the Treeview
                                    self.EmployeeTable.insert('', END, values=values)
                        else:
                            messagebox.showerror("Error! No record Found!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()




if __name__=="__main__":
    root= Tk()
    obj= employeeClass(root)
    root.mainloop() 
