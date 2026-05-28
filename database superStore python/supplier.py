from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from connectDb import connect

class supplierClass:
    def __init__(self, root, dashboard=None):
        self.root = root
        self.dashboard = dashboard
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Management System")
        self.root.config(bg="#f0f0f0")
        self.root.focus_force()

        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "Dark.TButton",
            foreground="white",
            background="#222831",
            font=("time new roman", 10, "bold"),
            borderwidth=0,
            focusthickness=3,
            focuscolor="none"
        )
        style.map("Dark.TButton", background=[("active", "#393e46")])

        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()
        self.var_sup_id = StringVar()
        self.var_phone = StringVar()
        self.var_name = StringVar()
        self.var_email = StringVar()

        SearchFrame = LabelFrame(self.root, text="Search Supplier", font=("goudy old style", 12), bd=2,
                                 relief=RIDGE, bg="#e6f7ff", fg="black")
        SearchFrame.place(x=250, y=20, width=600, height=70)

        cmb_search = ttk.Combobox(SearchFrame, textvariable=self.var_searchby,
                                  values=("Select", "email", "name", "phone"),
                                  state="readonly", justify=CENTER,
                                  font=("time new roman", 10))
        cmb_search.place(x=10, y=10, width=180)
        cmb_search.current(0)

        Entry(SearchFrame, textvariable=self.var_searchtxt, font=("time new roman", 10), bg="white", fg="black").place(x=200, y=10)
        ttk.Button(SearchFrame, text="Search", command=self.search, style="Dark.TButton").place(x=410, y=9, width=150, height=30)

        Label(self.root, text="Supplier Details", font=("goudy old style", 15, "bold"), bg="#004d80", fg="white").place(x=50, y=100, width=1000)

        Label(self.root, text="Supplier ID", font=("goudy old style", 12), bg="#f0f0f0", fg="black").place(x=50, y=150)
        Entry(self.root, textvariable=self.var_sup_id, font=("goudy old style", 12), bg="white", fg="black").place(x=150, y=150, width=180)

        Label(self.root, text="Name", font=("goudy old style", 12), bg="#f0f0f0", fg="black").place(x=50, y=190)
        Entry(self.root, textvariable=self.var_name, font=("goudy old style", 12), bg="white", fg="black").place(x=150, y=190, width=180)

        Label(self.root, text="Phone", font=("goudy old style", 12), bg="#f0f0f0", fg="black").place(x=50, y=230)
        Entry(self.root, textvariable=self.var_phone, font=("goudy old style", 12), bg="white", fg="black").place(x=150, y=230, width=180)

        Label(self.root, text="Email", font=("goudy old style", 12), bg="#f0f0f0", fg="black").place(x=50, y=270)
        Entry(self.root, textvariable=self.var_email, font=("goudy old style", 12), bg="white", fg="black").place(x=150, y=270, width=180)

        ttk.Button(self.root, text="Save", command=self.add, style="Dark.TButton").place(x=500, y=305, width=110, height=28)
        ttk.Button(self.root, text="Update", command=self.update, style="Dark.TButton").place(x=620, y=305, width=110, height=28)
        ttk.Button(self.root, text="Delete", command=self.delete, style="Dark.TButton").place(x=740, y=305, width=110, height=28)
        ttk.Button(self.root, text="Clear", command=self.clear, style="Dark.TButton").place(x=860, y=305, width=110, height=28)

        emp_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#e6f7ff")
        emp_frame.place(x=0, y=350, relwidth=1, height=150)

        scrolly = Scrollbar(emp_frame, orient=VERTICAL)
        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)

        self.SupplierTable = ttk.Treeview(emp_frame,
                                          columns=("supplier_id", "phone", "email", "name"),
                                          yscrollcommand=scrolly.set,
                                          xscrollcommand=scrollx.set)

        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.SupplierTable.xview)
        scrolly.config(command=self.SupplierTable.yview)

        self.SupplierTable.heading("supplier_id", text="Supplier ID")
        self.SupplierTable.heading("phone", text="Phone")
        self.SupplierTable.heading("email", text="Email")
        self.SupplierTable.heading("name", text="Name")
        self.SupplierTable["show"] = "headings"

        self.SupplierTable.column("supplier_id", width=90)
        self.SupplierTable.column("phone", width=100)
        self.SupplierTable.column("email", width=100)
        self.SupplierTable.column("name", width=100)

        self.SupplierTable.pack(fill=BOTH, expand=1)
        self.SupplierTable.bind("<ButtonRelease-1>", self.get_data)

        self.show()

    def add(self):
        try:
            connection = connect()
            if connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT * FROM supplier WHERE supplier_id = %s", (self.var_sup_id.get(),))
                    if cursor.fetchone():
                        messagebox.showerror("Error", "This Supplier ID Already Exists!", parent=self.root)
                    else:
                        cursor.execute("""INSERT INTO supplier (supplier_id, phone, name, email) 
                                          VALUES (%s, %s, %s, %s)""",
                                       (self.var_sup_id.get(), self.var_phone.get(), self.var_name.get(), self.var_email.get()))
                        connection.commit()
                        messagebox.showinfo("Success", "Supplier Added Successfully", parent=self.root)
                        self.show()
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
            if connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT * FROM supplier")
                    rows = cursor.fetchall()
                    self.SupplierTable.delete(*self.SupplierTable.get_children())
                    for row in rows:
                        values = (row['supplier_id'], row['phone'], row['email'], row['name'])
                        self.SupplierTable.insert('', END, values=values)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()

    def get_data(self, ev):
        try:
            selected_item = self.SupplierTable.selection()[0]
            values = self.SupplierTable.item(selected_item, 'values')
            self.var_sup_id.set(values[0])
            self.var_phone.set(values[1])
            self.var_email.set(values[2])
            self.var_name.set(values[3])
        except IndexError:
            pass

    def update(self):
        try:
            connection = connect()
            if connection:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT * FROM supplier WHERE supplier_id = %s", (self.var_sup_id.get(),))
                    if not cursor.fetchone():
                        messagebox.showerror("Error", "Invalid Supplier ID!", parent=self.root)
                    else:
                        cursor.execute("""UPDATE supplier SET phone=%s, name=%s, email=%s 
                                          WHERE supplier_id=%s""",
                                       (self.var_phone.get(), self.var_name.get(), self.var_email.get(), self.var_sup_id.get()))
                        connection.commit()
                        messagebox.showinfo("Success", "Supplier Updated Successfully", parent=self.root)
                        self.show()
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
            if connection:
                with connection.cursor() as cursor:
                    if self.var_sup_id.get() == "":
                        messagebox.showerror("Error", "Supplier is Required", parent=self.root)
                    else:
                        cursor.execute("SELECT * FROM supplier WHERE supplier_id = %s", (self.var_sup_id.get(),))
                        if not cursor.fetchone():
                            messagebox.showerror("Error", "Invalid Supplier ID!", parent=self.root)
                        else:
                            if messagebox.askyesno("Confirm", "Delete this supplier?", parent=self.root):
                                cursor.execute("DELETE FROM supplier WHERE supplier_id = %s", (self.var_sup_id.get(),))
                                connection.commit()
                                messagebox.showinfo("Success", "Supplier Deleted Successfully", parent=self.root)
                                self.clear()
                                if self.dashboard:
                                    self.dashboard.update_counts()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()

    def clear(self):
        self.var_sup_id.set("")
        self.var_phone.set("")
        self.var_email.set("")
        self.var_name.set("")
        self.show()

    def search(self):
        try:
            connection = connect()
            if connection:
                with connection.cursor() as cursor:
                    if self.var_searchby.get() == "Select":
                        messagebox.showerror("Error", "Search by using options", parent=self.root)
                    else:
                        query = f"SELECT * FROM supplier WHERE {self.var_searchby.get()} LIKE %s"
                        cursor.execute(query, ('%' + self.var_searchtxt.get() + '%',))
                        rows = cursor.fetchall()
                        self.SupplierTable.delete(*self.SupplierTable.get_children())
                        if rows:
                            for row in rows:
                                values = (row['supplier_id'], row['phone'], row['email'], row['name'])
                                self.SupplierTable.insert('', END, values=values)
                        else:
                            messagebox.showerror("Error", "No record found!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()

if __name__ == "__main__":
    root = Tk()
    obj = supplierClass(root)
    root.mainloop()
