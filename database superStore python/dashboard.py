import os
from tkinter import *
from tkinter import ttk
from billingarea import billingarea  # Keep this import for backward compatibility
from categories import categoryClass
from employee import employeeClass
from sales import salesClass
from supplier import supplierClass
from products import productClass
from connectDb import connect
import sys

class IMS:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+0+0")
        self.root.title("Inventory Management System")
        self.root.config(bg="#f0f0f0")  # Light gray background for better readability
        
        # Get employee ID from command line args if available
        self.employee_id = None
        if len(sys.argv) > 1:
            self.employee_id = sys.argv[1]
            print(f"Admin logged in with ID: {self.employee_id}")

        ## Title Label (Centered at Top, not overlapped)
        title = Label(
            self.root,
            text="Inventory Management System",
            font=("times new roman", 40, "bold"),
            bg="#004d80",
            fg="white",
            anchor="center",
            justify="center",
            pady=10
        )
        title.place(x=0, y=0, relwidth=1, height=70)

        ## Clock Bar (Date left, Welcome center, Time right)
        clock_bar = Frame(self.root, bg="#343a40")
        clock_bar.place(x=0, y=70, relwidth=1, height=30)

        self.lbl_date = Label(
            clock_bar,
            text="Date : 06-10-2025",
            font=("times new roman", 15),
            bg="#343a40",
            fg="white",
            anchor="w",
            padx=20
        )
        self.lbl_date.pack(side=LEFT, fill=Y)

        self.lbl_clock = Label(
            clock_bar,
            text="Welcome",
            font=("times new roman", 15),
            bg="#343a40",
            fg="white",
            anchor="center"
        )
        self.lbl_clock.pack(side=LEFT, expand=True, fill=BOTH)

        self.lbl_time = Label(
            clock_bar,
            text="Time : 06:34",
            font=("times new roman", 15),
            bg="#343a40",
            fg="white",
            anchor="e",
            padx=20
        )
        self.lbl_time.pack(side=RIGHT, fill=Y)

        # Set ttk theme to 'clam' for color support
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "Blue.TButton",
            foreground="white",
            background="#004d80",
            font=("times new roman", 20),
            borderwidth=0,
            focusthickness=3,
            focuscolor="none"
        )
        style.map(
            "Blue.TButton",
            background=[("active", "#1565a5")]
        )
        style.configure(
            "Red.TButton",
            foreground="white",
            background="#dc3545",
            font=("times new roman", 15, "bold"),
            borderwidth=0,
            focusthickness=3,
            focuscolor="none"
        )
        style.map(
            "Red.TButton",
            background=[("active", "#a71d2a")]
        )

        ## Left Menu
        LeftMenu = Frame(self.root, bd=2, relief=RIDGE, bg="#e6f7ff")
        LeftMenu.place(x=0, y=102, width=200, height=565)

        lbl_menu = Label(
            LeftMenu,
            text="Menu",
            font=("times new roman", 20),
            bg="#004d80",  # Dark blue background
            fg="white",
        )
        lbl_menu.pack(side=TOP, fill=X)

        btn_emp = ttk.Button(
            LeftMenu,
            text="Employees",
            command=self.employee,
            style="Blue.TButton"
        )
        btn_emp.pack(side=TOP, fill=X)

        btn_supplier = ttk.Button(
            LeftMenu,
            text="Supplier",
            command=self.supplier,
            style="Blue.TButton"
        )
        btn_supplier.pack(side=TOP, fill=X)

        btn_Catagory = ttk.Button(
            LeftMenu,
            text="Category",
            command=self.category,
            style="Blue.TButton"
        )
        btn_Catagory.pack(side=TOP, fill=X)

        btn_Products = ttk.Button(
            LeftMenu,
            text="Products",
            command=self.product,
            style="Blue.TButton"
        )
        btn_Products.pack(side=TOP, fill=X)

        btn_Sales = ttk.Button(
            LeftMenu,
            text="Sales",
            command=self.sales,
            style="Blue.TButton"
        )
        btn_Sales.pack(side=TOP, fill=X)

        btn_Exit = ttk.Button(
            LeftMenu,
            text="Exit",
            command=self.root.quit,
            style="Blue.TButton"
        )
        btn_Exit.pack(side=TOP, fill=X)

        # Logout Button as ttk.Button with Red.TButton style
        btn_logout = ttk.Button(
            self.root,
            text="Logout",
            command=self.logout,
            style="Red.TButton"
        )
        btn_logout.place(x=1200, y=10, height=50, width=130)

        ## Contents (complementary blue scheme)
        widget_bg = "#e3f0fa"  # Light blue
        widget_fg = "#004d80"  # Dark blue

        self.lbl_employee = Label(
            self.root,
            text="Total Employees\n [ 0 ]",
            bd=5,
            relief=RIDGE,
            bg=widget_bg,
            fg=widget_fg,
            font=("goudy old style", 15, "bold"),
        )
        self.lbl_employee.place(x=300, y=120, height=150, width=300)

        self.lbl_supplier = Label(
            self.root,
            text="Total Suppliers\n [ 0 ]",
            bd=5,
            relief=RIDGE,
            bg=widget_bg,
            fg=widget_fg,
            font=("goudy old style", 15, "bold"),
        )
        self.lbl_supplier.place(x=750, y=120, height=150, width=300)

        self.lbl_Catagories = Label(
            self.root,
            text="Total Categories\n [ 0 ]",
            bd=5,
            relief=RIDGE,
            bg=widget_bg,
            fg=widget_fg,
            font=("goudy old style", 15, "bold"),
        )
        self.lbl_Catagories.place(x=300, y=300, height=150, width=300)

        self.lbl_product = Label(
            self.root,
            text="Total Products\n [ 0 ]",
            bd=5,
            relief=RIDGE,
            bg=widget_bg,
            fg=widget_fg,
            font=("goudy old style", 15, "bold"),
        )
        self.lbl_product.place(x=750, y=300, height=150, width=300)

        self.lbl_sales = Label(
            self.root,
            text="Total Sales\n [ 0 ]",
            bd=5,
            relief=RIDGE,
            bg=widget_bg,
            fg=widget_fg,
            font=("goudy old style", 15, "bold"),
        )
        self.lbl_sales.place(x=520, y=500, height=150, width=300)

        self.update_counts()  # Update counts at startup

        ## Footer
        lbl_footer = Label(
            self.root,
            text="Happy Shopping!",
            font=("times new roman", 15),
            bg="#343a40",  # Dark gray background
            fg="white",  # White text
        )
        lbl_footer.pack(side=BOTTOM, fill=X)

    def update_counts(self):
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    # Employee count
                    cursor.execute("SELECT COUNT(*) FROM employee")
                    result = cursor.fetchone()
                    emp_count = result['COUNT(*)'] if result else 0
                    self.lbl_employee.config(text=f"Total Employees\n [ {emp_count} ]")
                    
                    # Supplier count
                    cursor.execute("SELECT COUNT(*) FROM supplier")
                    result = cursor.fetchone()
                    sup_count = result['COUNT(*)'] if result else 0
                    self.lbl_supplier.config(text=f"Total Suppliers\n [ {sup_count} ]")
                    
                    # Category count
                    cursor.execute("SELECT COUNT(*) FROM category")
                    result = cursor.fetchone()
                    cat_count = result['COUNT(*)'] if result else 0
                    self.lbl_Catagories.config(text=f"Total Categories\n [ {cat_count} ]")
                    
                    # Product count
                    cursor.execute("SELECT COUNT(*) FROM product")
                    result = cursor.fetchone()
                    prod_count = result['COUNT(*)'] if result else 0
                    self.lbl_product.config(text=f"Total Products\n [ {prod_count} ]")
                    
                    # Sales count - using stored procedure
                    try:
                        cursor.execute("CALL sp_GetSalesCount()")
                        result = cursor.fetchone()
                        sales_count = result['total_sales'] if result else 0
                        self.lbl_sales.config(text=f"Total Sales\n [ {sales_count} ]")
                    except Exception as sales_ex:
                        print(f"Sales count error: {str(sales_ex)}")
                        # Fallback to direct query if stored procedure fails
                        try:
                            cursor.execute("SELECT COUNT(*) FROM Sale")
                            result = cursor.fetchone()
                            sales_count = result['COUNT(*)'] if result else 0
                            self.lbl_sales.config(text=f"Total Sales\n [ {sales_count} ]")
                        except:
                            self.lbl_sales.config(text="Total Sales\n [ 0 ]")
        except Exception as e:
            print("Update counts error:", e)
            self.lbl_employee.config(text="Total Employees\n [ Error ]")
        finally:
            if 'connection' in locals() and connection:
                connection.close()

    ## Function to open the employee window
    def employee(self):
        self.new_window = Toplevel(self.root)
        self.new_obj = employeeClass(self.new_window, self)
        # Set employee_id if available
        if hasattr(self.new_obj, 'employee_id') and self.employee_id:
            self.new_obj.employee_id = self.employee_id

    def supplier(self):
        self.new_window = Toplevel(self.root)
        self.new_obj = supplierClass(self.new_window, self)
        # Set employee_id if available
        if hasattr(self.new_obj, 'employee_id') and self.employee_id:
            self.new_obj.employee_id = self.employee_id

    def category(self):
        self.new_window = Toplevel(self.root)
        self.new_obj = categoryClass(self.new_window, self)
        # Set employee_id if available
        if hasattr(self.new_obj, 'employee_id') and self.employee_id:
            self.new_obj.employee_id = self.employee_id

    def product(self):
        self.new_window = Toplevel(self.root)
        self.new_obj = productClass(self.new_window, self)
        # Set employee_id if available
        if hasattr(self.new_obj, 'employee_id') and self.employee_id:
            self.new_obj.employee_id = self.employee_id

    def sales(self):
        self.new_window = Toplevel(self.root)
        
        # Try to use salesClass first, fall back to billingarea if it fails
        try:
            self.new_obj = salesClass(self.new_window, self)
            # Set employee_id if available
            if hasattr(self.new_obj, 'employee_id') and self.employee_id:
                self.new_obj.employee_id = self.employee_id
        except Exception as e:
            print(f"Error opening salesClass: {str(e)}")
            try:
                # Fall back to using billingarea if salesClass fails
                self.new_obj = billingarea(self.new_window, self)
                # Set employee_id if available
                if hasattr(self.new_obj, 'employee_id') and self.employee_id:
                    self.new_obj.employee_id = self.employee_id
            except Exception as e2:
                print(f"Error opening billingarea: {str(e2)}")
                # Show error message in the window
                Label(
                    self.new_window,
                    text="Error loading Sales module.\nPlease install required packages with:\npip install pymysql",
                    font=("times new roman", 15),
                    bg="#f0f0f0",
                    fg="red"
                ).pack(pady=50)

    def logout(self):
        self.root.destroy()
        # Get the current directory and construct the path to login.py
        current_dir = os.path.dirname(os.path.abspath(__file__))
        login_path = os.path.join(current_dir, "login.py")
        os.system(f"python \"{login_path}\"")

if __name__ == "__main__":
    root = Tk()
    obj = IMS(root)
    root.mainloop()