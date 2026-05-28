from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from connectDb import connect


class categoryClass:
    def __init__(self, root, dashboard=None):
        self.root = root
        self.dashboard = dashboard
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Management System")
        self.root.config(bg="#f0f0f0")  # Light gray background for better readability
        self.root.focus_force()

        # Set ttk theme to 'clam' for color support and define a dark button style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "Dark.TButton",
            foreground="white",
            background="#222831",  # Very dark blue/black
            font=("time new roman", 10, "bold"),
            borderwidth=0,
            focusthickness=3,
            focuscolor="none"
        )
        style.map(
            "Dark.TButton",
            background=[("active", "#393e46")]
        )

        ##==================================================
        ## ALL VARIABLES
        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()
        self.var_cat_id = StringVar()
        self.var_cat_name = StringVar()

        ## Search Frame
        SearchFrame = LabelFrame(
            self.root,
            text="Search Category",
            font=("goudy old style", 12),
            bd=2,
            relief=RIDGE,
            bg="#e6f7ff",  # Light blue background
            fg="black",  # Black text
        )
        SearchFrame.place(x=250, y=20, width=600, height=70)

        ## Option
        cmb_search = ttk.Combobox(
            SearchFrame,
            textvariable=self.var_searchby,
            values=("Select", "Name"),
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
        ).place(x=200, y=10)
        btn_search = ttk.Button(
            SearchFrame,
            text="Search",
            command=self.search,
            style="Dark.TButton"
        )
        btn_search.place(x=410, y=9, width=150, height=30)

        ## Title
        Label(
            self.root,
            text="Category Details",
            font=("goudy old style", 15, "bold"),
            bg="#004d80",  # Dark blue background
            fg="white",  # White text
        ).place(x=50, y=100, width=1000)

        ## Content
        Label(
            self.root,
            text="Category ID",
            font=("goudy old style", 12),
            bg="#f0f0f0",  # Light gray background
            fg="black",  # Black text
        ).place(x=50, y=150)

        txt_cat_id = Entry(
            self.root,
            textvariable=self.var_cat_id,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        )
        txt_cat_id.place(x=150, y=150, width=180)

        Label(
            self.root,
            text="Category Name",
            font=("goudy old style", 12),
            bg="#f0f0f0",  # Light gray background
            fg="black",  # Black text
        ).place(x=50, y=190)
        txt_name = Entry(
            self.root,
            textvariable=self.var_cat_name,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        )
        txt_name.place(x=200, y=190, width=180)

        ## Buttons (ttk for color support)
        btn_add = ttk.Button(
            self.root,
            text="Save",
            command=self.add,
            style="Dark.TButton"
        )
        btn_add.place(x=500, y=305, width=110, height=28)
        btn_update = ttk.Button(
            self.root,
            text="Update",
            command=self.update,
            style="Dark.TButton"
        )
        btn_update.place(x=620, y=305, width=110, height=28)
        btn_delete = ttk.Button(
            self.root,
            text="Delete",
            command=self.delete,
            style="Dark.TButton"
        )
        btn_delete.place(x=740, y=305, width=110, height=28)
        btn_clear = ttk.Button(
            self.root,
            text="Clear",
            command=self.clear,
            style="Dark.TButton"
        )
        btn_clear.place(x=860, y=305, width=110, height=28)

        ## Employees Details
        emp_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#e6f7ff")  # Light blue background
        emp_frame.place(x=0, y=350, relwidth=1, height=150)

        scrolly = Scrollbar(emp_frame, orient=VERTICAL)
        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)

        self.CategoryTable = ttk.Treeview(
            emp_frame,
            columns=("cat_id", "name"),
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set,
        )
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.CategoryTable.xview)
        scrolly.config(command=self.CategoryTable.yview)
        self.CategoryTable.heading("cat_id", text="Category ID")
        self.CategoryTable.heading("name", text="Name")
        self.CategoryTable["show"] = "headings"

        self.CategoryTable.column("cat_id", width=90)
        self.CategoryTable.column("name", width=100)

        self.CategoryTable.pack(fill=BOTH, expand=1)
        self.CategoryTable.bind("<ButtonRelease-1>", self.get_data)

        self.show()
##========================================================================================================================
    def add(self):
        name = self.var_cat_name.get()
       
        cat_id = self.var_cat_id.get()
        

        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    cursor.execute("INSERT INTO category (name) VALUES (%s)",
                                (name,))
                    connection.commit()
                    messagebox.showinfo("Success", "Category Added Successfully", parent=self.root)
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
                    cursor.execute("SELECT * FROM category")
                    rows = cursor.fetchall()

                    # Clear the Treeview widget
                    self.CategoryTable.delete(*self.CategoryTable.get_children())
                    
                    if rows:  # Check if there are any rows returned
                        # Insert data into the Treeview
                        for row in rows:
                            # Extract values from the row
                            values = (row['cat_id'],  row['name'])  # Adjust indices as per your table schema
                            # Insert the tuple of values into the Treeview
                            self.CategoryTable.insert('', END, values=values)
                    else:
                        messagebox.showinfo("Info", "No Categories found.")
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()




    def get_data(self, ev):
        try:
            # Get the selected item from the Treeview
            selected_item = self.CategoryTable.selection()[0]
            # Extract values from the selected item
            values = self.CategoryTable.item(selected_item, 'values')
            
            # Set values in tkinter variables
            self.var_cat_id.set(values[0])
        
            self.var_cat_name.set(values[1])
            
        except IndexError:
            # If no item is selected, do nothing
            pass



    def update(self):
        
        
        name = self.var_cat_name.get()
        
        cat_id = self.var_cat_id.get()
        # Convert to integer

                    # Convert dob and doj to MySQL compatible format (YYYY-MM-DD)
       
        # Connect to the database
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    cursor.execute("UPDATE category SET name=%s WHERE cat_id=%s",
                                (name, cat_id))
                    connection.commit()
                    messagebox.showinfo("Success", "Category Updated Successfully", parent=self.root)
                    self.show()
                    # Update dashboard counts
                    if self.dashboard:
                        self.dashboard.update_counts()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()
       


     

    def delete(self):
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    cursor.execute("DELETE FROM category WHERE cat_id=%s", (self.var_cat_id.get(),))
                    connection.commit()
                    messagebox.showinfo("Success", "Category Deleted Successfully", parent=self.root)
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
        self.var_cat_id.set("")
        
        self.var_cat_name.set("")
       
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
                        query = f"SELECT * FROM category WHERE {self.var_searchby.get()} LIKE %s"
                        cursor.execute(query, ('%' + self.var_searchtxt.get() + '%',))
                        rows = cursor.fetchall()
                        
                        if len(rows) != 0:
                            self.CategoryTable.delete(*self.CategoryTable.get_children())
                            for row in rows:
                                 # Extract values from the dictionary and convert to tuple
                                    values = tuple(row.values())
                                    # Insert the tuple of values into the Treeview
                                    self.CategoryTable.insert('', END, values=values)
                        else:
                            messagebox.showerror("Error! No record Found!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()




if __name__=="__main__":
    root= Tk()
    obj= categoryClass(root)
    root.mainloop()