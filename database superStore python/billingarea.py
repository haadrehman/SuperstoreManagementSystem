from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import datetime
import globals
from connectDb import connect
import os
import sys
import subprocess

class billingarea:
    def __init__(self, root, dashboard=None):
        self.root = root
        self.dashboard = dashboard
        self.root.geometry("1200x700+100+30")
        self.root.title("Inventory Management System")
        self.root.config(bg="#181a1b")
        self.root.focus_force()
        
        # Get employee ID from command line args if available
        self.employee_id = None
        if len(sys.argv) > 1:
            self.employee_id = sys.argv[1]
            print(f"Employee ID from command line: {self.employee_id}")

        # Set ttk theme to 'clam' and configure dark and grey button styles
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "Dark.TButton",
            foreground="white",
            background="#2c3e50",
            font=("Segoe UI", 10, "bold"),
            borderwidth=1,
            focusthickness=3,
            focuscolor="none",
            padding=4
        )
        style.map(
            "Dark.TButton",
            background=[("active", "#3498db")]
        )
        style.configure(
            "Grey.TButton",
            foreground="white",
            background="#34495e",
            font=("Segoe UI", 10, "bold"),
            borderwidth=1,
            focusthickness=3,
            focuscolor="none"
        )
        style.map(
            "Grey.TButton",
            background=[("active", "#7f8c8d")]
        )

        # Configure calculator button style
        style.configure(
            "Calc.TButton",
            foreground="white",
            background="#2980b9",
            font=("Segoe UI", 9, "bold"),
            padding=2
        )
        style.map(
            "Calc.TButton",
            background=[("active", "#3498db")]
        )

        # Configure cart button style
        style.configure(
            "Cart.TButton",
            foreground="white",
            background="#e74c3c",
            font=("Segoe UI", 11, "bold"),
            padding=3
        )
        style.map(
            "Cart.TButton",
            background=[("active", "#c0392b")]
        )
        
        # Configure Generate Bill button style
        style.configure(
            "Gen.TButton",
            foreground="white",
            background="#27ae60",
            font=("Segoe UI", 12, "bold"),
            padding=5
        )
        style.map(
            "Gen.TButton",
            background=[("active", "#2ecc71")]
        )

        # Variables
        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()
        self.bill_list = []
        self.cart_list_list = []
        self.var_pid = StringVar()
        self.var_pname = StringVar()
        self.var_price = StringVar()
        self.var_pquantity = StringVar()
        self.var_stock = StringVar()

        # Title
        Label(self.root, text="Customer Bill Details", font=("Segoe UI", 22, "bold"),
              bg="#00acc1", fg="white").place(x=0, y=0, relwidth=1, height=50)

        # Logout Button (Grey)
        btn_logout = ttk.Button(self.root, text="Logout", command=self.logout, style="Grey.TButton", cursor="hand2")
        btn_logout.place(x=1050, y=10, height=30, width=120)

        # Search Frame
        SearchFrame = LabelFrame(self.root, text="Search Product", font=("Segoe UI", 11, "bold"),
                                 bd=2, relief=RIDGE, bg="#23272e", fg="#00acc1")
        SearchFrame.place(x=20, y=60, width=350, height=90)

        cmb_search = ttk.Combobox(SearchFrame, textvariable=self.var_searchby,
                                  values=("Select", "Name"), state='readonly', justify=CENTER,
                                  font=("Segoe UI", 10))
        cmb_search.place(x=10, y=10, width=100)
        cmb_search.current(0)

        # Darken the search entry
        txt_search = Entry(SearchFrame, textvariable=self.var_searchtxt, font=("Segoe UI", 10), bg="#181a1b", fg="white", insertbackground="white")
        txt_search.place(x=120, y=10, width=130)

        # Configure search button style
        style.configure(
            "Search.TButton",
            foreground="white",
            background="#3498db",
            font=("Segoe UI", 10, "bold"),
            padding=3
        )
        style.map(
            "Search.TButton",
            background=[("active", "#2980b9")]
        )
        
        # Configure clear button style
        style.configure(
            "Clear.TButton",
            foreground="white",
            background="#e74c3c",
            font=("Segoe UI", 10, "bold"),
            padding=3
        )
        style.map(
            "Clear.TButton",
            background=[("active", "#c0392b")]
        )
        
        # Position buttons side by side with smaller width
        btn_search = ttk.Button(SearchFrame, text="Search", command=self.search, style="Search.TButton", cursor="hand2")
        btn_search.place(x=40, y=50, width=100, height=28)

        btn_clear = ttk.Button(SearchFrame, text="Clear", command=self.clear_search, style="Clear.TButton", cursor="hand2")
        btn_clear.place(x=190, y=50, width=100, height=28)

        # Product Table Frame
        emp_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#23272e")
        emp_frame.place(x=20, y=150, width=350, height=360)

        scrolly = Scrollbar(emp_frame, orient=VERTICAL)
        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)
        self.ProductTable = ttk.Treeview(emp_frame, columns=("pid", "name", "category_name", "unit_price", "brand_name", "quantity"),
                                         yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.ProductTable.xview)
        scrolly.config(command=self.ProductTable.yview)
        for col, txt in zip(("pid", "name", "category_name", "unit_price", "brand_name", "quantity"),
                            ("ID", "Name", "Category", "Unit Price", "Brand", "Qty")):
            self.ProductTable.heading(col, text=txt)
            self.ProductTable.column(col, width=60, anchor=CENTER)
        self.ProductTable["show"] = "headings"
        self.ProductTable.pack(fill=BOTH, expand=1)
        self.ProductTable.bind("<ButtonRelease-1>", self.get_data_product)

        lbl_note = Label(emp_frame, text="NOTE: Enter 0 Quantity to Remove Product from the Cart",
                         font=("Segoe UI", 9), anchor="w", bg="#23272e", fg="#ff5252")
        lbl_note.pack(side=BOTTOM, fill=X)

        # Customer Information Frame - Repositioned
        customer_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#23272e")
        customer_frame.place(x=20, y=520, width=350, height=80)
        
        # Add header
        Label(customer_frame, text="CUSTOMER INFORMATION", font=("Segoe UI", 11, "bold"), 
              bg="#00acc1", fg="white").place(x=0, y=0, width=350, height=25)
              
        # Customer fields
        Label(customer_frame, text="Name:", font=("Segoe UI", 10, "bold"), bg="#23272e", fg="white").place(x=10, y=30)
        self.txt_name = Entry(customer_frame, font=("Segoe UI", 10), bg="#181a1b", fg="white", insertbackground="white")
        self.txt_name.place(x=70, y=30, width=100, height=25)
        
        Label(customer_frame, text="Contact:", font=("Segoe UI", 10, "bold"), bg="#23272e", fg="white").place(x=180, y=30)
        self.txt_contact = Entry(customer_frame, font=("Segoe UI", 10), bg="#181a1b", fg="white", insertbackground="white")
        self.txt_contact.place(x=240, y=30, width=100, height=25)

        # Middle column - Calculator, Product Details, Cart
        middle_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#23272e")
        middle_frame.place(x=380, y=60, width=380, height=540)

        # Calculator section - More compact
        Label(middle_frame, text="CALCULATOR", font=("Segoe UI", 11, "bold"), 
              bg="#00acc1", fg="white").place(x=0, y=0, width=380, height=25)
              
        # Calculator display
        self.txt_calc = Entry(middle_frame, font=("Segoe UI", 12), bd=1, relief=GROOVE, 
                              justify=RIGHT, bg="#23272e", fg="white")
        self.txt_calc.place(x=10, y=30, width=360, height=30)

        # Calculator buttons - 4x4 grid, more compact
        calc_buttons = [
            ('7', 10, 65), ('8', 70, 65), ('9', 130, 65), ('+', 190, 65),
            ('4', 10, 95), ('5', 70, 95), ('6', 130, 95), ('-', 190, 95),
            ('1', 10, 125), ('2', 70, 125), ('3', 130, 125), ('*', 190, 125),
            ('C', 10, 155), ('0', 70, 155), ('=', 130, 155), ('/', 190, 155)
        ]
        
        for (text, x, y) in calc_buttons:
            btn = ttk.Button(
                middle_frame,
                text=text,
                style="Calc.TButton",
                command=lambda char=text: self.calculator_button_click(char)
            )
            btn.place(x=x, y=y, width=40, height=25)
        
        # Product details section
        Label(middle_frame, text="PRODUCT DETAILS", font=("Segoe UI", 11, "bold"), 
              bg="#00acc1", fg="white").place(x=0, y=190, width=380, height=25)
              
        product_frame = Frame(middle_frame, bd=2, relief=RIDGE, bg="#2c3e50")
        product_frame.place(x=10, y=220, width=360, height=100)
        
        # Product details - more compact layout
        Label(product_frame, text="Product:", font=("Segoe UI", 10), 
              bg="#2c3e50", fg="white").place(x=10, y=10)
        Label(product_frame, textvariable=self.var_pname, font=("Segoe UI", 10), 
              bg="#2c3e50", fg="#3498db", anchor="w").place(x=80, y=10, width=270)
        
        # Price and stock on one line
        Label(product_frame, text="Price:", font=("Segoe UI", 10), 
              bg="#2c3e50", fg="white").place(x=10, y=40)
        Label(product_frame, textvariable=self.var_price, font=("Segoe UI", 10), 
              bg="#2c3e50", fg="#3498db", anchor="w").place(x=80, y=40, width=80)
              
        Label(product_frame, text="Stock:", font=("Segoe UI", 10), 
              bg="#2c3e50", fg="white").place(x=170, y=40)
        self.lbl_stock = Label(product_frame, textvariable=self.var_stock, font=("Segoe UI", 10), 
              bg="#2c3e50", fg="#3498db", anchor="w")
        self.lbl_stock.place(x=220, y=40, width=50)
        
        # Quantity input
        Label(product_frame, text="Quantity:", font=("Segoe UI", 10, "bold"), 
              bg="#2c3e50", fg="#f1c40f").place(x=10, y=70)
        quantity_entry = Entry(product_frame, textvariable=self.var_pquantity,
                               font=("Segoe UI", 10), bg="white", fg="black")
        quantity_entry.place(x=80, y=70, width=50, height=25)
        self.var_pquantity.set("1")
        
        # Store instock label for reference (hidden)
        self.lbl_instock = Label(product_frame, text="", bg="#2c3e50", fg="#2c3e50")
        self.lbl_instock.place(x=0, y=0, width=1, height=1)

        # Cart section
        Label(middle_frame, text="SHOPPING CART", font=("Segoe UI", 11, "bold"), 
              bg="#00acc1", fg="white").place(x=0, y=330, width=380, height=25)
              
        cart_frame = Frame(middle_frame, bd=2, relief=RIDGE, bg="#23272e")
        cart_frame.place(x=10, y=360, width=360, height=120)
        
        # Cart treeview
        scrolly = Scrollbar(cart_frame, orient=VERTICAL)
        scrollx = Scrollbar(cart_frame, orient=HORIZONTAL)
        self.cart_list = ttk.Treeview(cart_frame, columns=("name", "price", "qty"),
                                      yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.cart_list.xview)
        scrolly.config(command=self.cart_list.yview)
        
        self.cart_list.heading("name", text="Name")
        self.cart_list.heading("price", text="Price")
        self.cart_list.heading("qty", text="Qty")
        self.cart_list["show"] = "headings"
        
        self.cart_list.column("name", width=130, anchor=CENTER)
        self.cart_list.column("price", width=100, anchor=CENTER)
        self.cart_list.column("qty", width=60, anchor=CENTER)
        self.cart_list.pack(fill=BOTH, expand=1)
        
        # Add to cart button - more visible and at bottom
        btn_add_cart = ttk.Button(
            middle_frame,
            text="Add to Cart",
            command=self.add_update_cart,
            style="Cart.TButton"
        )
        btn_add_cart.place(x=130, y=490, width=120, height=35)
        
        # Bill Area
        bill_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#23272e")
        bill_frame.place(x=770, y=60, width=410, height=490)
        
        Label(bill_frame, text="Customer Bill Area", font=("Segoe UI", 11, "bold"), 
              bg="#00acc1", fg="white").place(x=0, y=0, width=410, height=25)
              
        scrolly = Scrollbar(bill_frame, orient=VERTICAL)
        scrollx = Scrollbar(bill_frame, orient=HORIZONTAL)
        self.bill_area = ttk.Treeview(bill_frame, columns=("sale_id", "eid", "customer_name", "customer_contact", "name", "quantity", "sale_date", "price"),
                                      yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.pack(side=BOTTOM, fill=X)
        
        for col, txt in zip(("sale_id", "eid", "customer_name", "customer_contact", "name", "quantity", "sale_date", "price"),
                            ("Sale ID", "Emp_ID", "Customer Name", "Contact", "Product", "Qty", "Date", "Price")):
            self.bill_area.heading(col, text=txt)
            self.bill_area.column(col, width=60, anchor=CENTER)
        self.bill_area['show'] = 'headings'
        self.bill_area.pack(fill=BOTH, expand=1)
        # Bind click event to display bill details
        self.bill_area.bind("<ButtonRelease-1>", self.bill_area_click)

        # Bill Calculation Frame
        bill_cal_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#23272e")
        bill_cal_frame.place(x=770, y=560, width=410, height=40)
        self.lbl_bill_amount1 = Label(bill_cal_frame, text="Bill Amount: Rs. 0.00", font=("Segoe UI", 13, "bold"),
                                      bg="#3498db", fg="white")
        self.lbl_bill_amount1.place(x=0, y=0, width=410, height=40)

        # Generate Bill Button - Positioned below bill amount
        btn_generate_bill_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#23272e")
        btn_generate_bill_frame.place(x=770, y=610, width=410, height=40)
        
        btn_genbill = ttk.Button(btn_generate_bill_frame, text="Generate Bill", 
                                command=self.generate_bill, style="Gen.TButton", cursor="hand2")
        btn_genbill.place(x=0, y=0, width=410, height=40)

        self.showProduct()
        self.show_bill()

        # Log the initialization
        print(f"Billing area initialized for employee ID: {self.employee_id}")

    def search(self):
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    if self.var_searchby.get() == "Select":
                        # If no search criteria selected, show all products
                        self.showProduct()
                        return
                    
                    if self.var_searchtxt.get().strip() == "":
                        messagebox.showerror("Error", "Enter search text", parent=self.root)
                        return
                    
                    search_field = ""
                    if self.var_searchby.get() == "Name":
                        search_field = "p.name"
                    else:
                        messagebox.showerror("Error", "Invalid search option", parent=self.root)
                        return
                    
                    # Use LEFT JOINs to handle missing related data
                    query = f"""
                        SELECT
                            p.pid,
                            p.name,
                            IFNULL(c.name, 'No Category') as category_name,
                            p.unit_price,
                            IFNULL(b.name, 'No Brand') as brand_name,
                            IFNULL(s.quantity, 0) as quantity
                        FROM
                            Product p
                        LEFT JOIN
                            Stock s ON p.pid = s.pid
                        LEFT JOIN
                            Category c ON p.cat_id = c.cat_id
                        LEFT JOIN
                            Brand b ON p.brand_id = b.brand_id
                        WHERE
                            {search_field} LIKE %s
                    """
                    cursor.execute(query, ('%' + self.var_searchtxt.get() + '%',))
                    rows = cursor.fetchall()
                    
                    if rows:
                        self.ProductTable.delete(*self.ProductTable.get_children())
                        for row in rows:
                            values = (
                                row['pid'],
                                row['name'],
                                row['category_name'],
                                row['unit_price'],
                                row['brand_name'],
                                row['quantity']
                            )
                            self.ProductTable.insert('', END, values=values)
                    else:
                        messagebox.showinfo("Information", "No products found", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()

    def showProduct(self):
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    # Use LEFT JOINs and IFNULL to handle missing data
                    query = """
                        SELECT
                            p.pid,
                            p.name,
                            IFNULL(c.name, 'No Category') as category_name,
                            p.unit_price,
                            IFNULL(b.name, 'No Brand') as brand_name,
                            IFNULL(s.quantity, 0) as quantity
                        FROM
                            Product p
                        LEFT JOIN
                            Stock s ON p.pid = s.pid
                        LEFT JOIN
                            Category c ON p.cat_id = c.cat_id
                        LEFT JOIN
                            Brand b ON p.brand_id = b.brand_id
                    """
                    cursor.execute(query)
                    rows = cursor.fetchall()

                    self.ProductTable.delete(*self.ProductTable.get_children())
                    for row in rows:
                        values = (
                            row['pid'],
                            row['name'],
                            row['category_name'],
                            row['unit_price'],
                            row['brand_name'],
                            row['quantity']
                        )
                        self.ProductTable.insert('', END, values=values)
        except Exception as ex:
            messagebox.showerror("Error", f"Error loading products: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()
                             
    def get_data_product(self, ev):
        try:
            # Get the selected item from the Treeview
            selected_item = self.ProductTable.selection()[0]
            # Extract values from the selected item
            row = self.ProductTable.item(selected_item, 'values') 
            self.var_pid.set(row[0])
            self.var_pname.set(row[1])
            self.var_price.set(row[3])
            self.var_stock.set(row[5])

            # Update the stock display more visibly
            self.lbl_stock.config(text=f"{row[5]} units")
            self.lbl_instock.config(text=f"In Stock [{str(row[5])}]")

            # Show a popup notification that product is selected
            messagebox.showinfo("Product Selected", 
                               f"Selected: {row[1]}\nPrice: {row[3]}\nStock: {row[5]}\n\nNow enter quantity and click ADD TO CART", 
                               parent=self.root)
        except IndexError:
            pass
        except Exception as ex:
            print(f"Error in get_data_product: {str(ex)}")

    def show_bill(self):
        try:
            # Clear the bill area first to prevent duplicates
            self.bill_area.delete(*self.bill_area.get_children())
            
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    # First check if customer table exists, create if not
                    cursor.execute("""
                        CREATE TABLE IF NOT EXISTS customer (
                            customer_id INT PRIMARY KEY AUTO_INCREMENT,
                            customer_name VARCHAR(255) NOT NULL,
                            customer_contact VARCHAR(50)
                        )
                    """)
                    connection.commit()
                    
                    # Check if the Sale table has a customer_id column
                    cursor.execute("DESCRIBE Sale")
                    sale_columns = cursor.fetchall()
                    has_customer_id = False
                    
                    for col in sale_columns:
                        if col['Field'] == 'customer_id':
                            has_customer_id = True
                            break
                    
                    # If Sale table doesn't have customer_id column, alter it
                    if not has_customer_id:
                        try:
                            # Add customer_id column to Sale table
                            cursor.execute("""
                                ALTER TABLE Sale 
                                ADD COLUMN customer_id INT,
                                ADD FOREIGN KEY (customer_id) REFERENCES customer(customer_id)
                            """)
                            connection.commit()
                            print("Added customer_id column to Sale table")
                        except Exception as ex:
                            print(f"Error adding customer_id column: {str(ex)}")
                            # If we can't alter the table, we'll use a different query later
                    
                    # Check if Sales_Items table exists, create if not
                    cursor.execute("""
                        CREATE TABLE IF NOT EXISTS Sales_Items (
                            sales_item_id INT PRIMARY KEY AUTO_INCREMENT,
                            sale_id INT,
                            product_id INT,
                            quantity INT,
                            unit_price DECIMAL(10,2),
                            FOREIGN KEY (sale_id) REFERENCES Sale(sale_id),
                            FOREIGN KEY (product_id) REFERENCES Product(pid)
                        )
                    """)
                    connection.commit()
                    
                    # Try to fetch sales data with proper error handling
                    try:
                        # Check if the sale table has customer_id column for proper JOIN
                        if has_customer_id:
                            # Group sales items by sale_id to avoid duplicates
                            cursor.execute("""
                                SELECT s.sale_id, s.eid, c.customer_name, c.customer_contact,
                                       GROUP_CONCAT(p.name SEPARATOR ', ') as products, 
                                       SUM(st.quantity) as total_quantity,
                                       s.sale_date, s.price
                                FROM Sale s
                                JOIN customer c ON s.customer_id = c.customer_id
                                JOIN Sales_Items st ON st.sale_id = s.sale_id
                                JOIN Product p ON p.pid = st.product_id
                                GROUP BY s.sale_id
                                ORDER BY s.sale_id DESC
                            """)
                        else:
                            # Fall back to a simpler query without customer JOIN
                            cursor.execute("""
                                SELECT s.sale_id, s.eid, 'Customer' as customer_name, '' as customer_contact, 
                                       GROUP_CONCAT(p.name SEPARATOR ', ') as products,
                                       SUM(st.quantity) as total_quantity,
                                       s.sale_date, s.price
                                FROM Sale s
                                JOIN Sales_Items st ON st.sale_id = s.sale_id
                                JOIN Product p ON p.pid = st.product_id
                                GROUP BY s.sale_id
                                ORDER BY s.sale_id DESC
                            """)
                        
                        rows = cursor.fetchall()

                        if not rows:
                            # If no database records, try loading from bill files
                            self.load_bill_files()
                            return

                        for row in rows:
                            values = (
                                row['sale_id'], 
                                row['eid'],  
                                row['customer_name'], 
                                row['customer_contact'],
                                row['products'],  # Use concatenated products
                                row['total_quantity'],  # Use total quantity 
                                row['sale_date'], 
                                row['price']
                            )
                            self.bill_area.insert('', END, values=values)
                    except Exception as ex:
                        print(f"Query execution error: {str(ex)}")
                        # Check if there are any bill files to display
                        self.load_bill_files()
        except Exception as ex:
            print(f"Error in show_bill: {str(ex)}")
            # Fall back to file-based bills
            self.load_bill_files()
        finally:
            if connection:
                connection.close()

    def load_bill_files(self):
        """Load bills from the bill directory if database query fails"""
        try:
            # Don't clear if already cleared in show_bill
            if len(self.bill_area.get_children()) == 0:
                # Check if bill directory exists
                if not os.path.exists('bill'):
                    os.makedirs('bill')
                    return
                    
                # List all bill files
                bill_files = [f for f in os.listdir('bill') if f.endswith('.txt')]
                
                if not bill_files:
                    # Insert a placeholder row if no bills
                    self.bill_area.insert('', END, values=("No bills found", "", "", "", "", "", "", ""))
                    return
                    
                # Sort by newest first (assuming bill_X naming convention)
                bill_files.sort(reverse=True)
                
                # Keep track of seen bill IDs to avoid duplicates
                seen_bill_ids = set()
                
                # Add each bill as a row
                for bill_file in bill_files:
                    try:
                        # Extract bill ID and customer name from filename
                        parts = bill_file.replace('.txt', '').split('_')
                        if len(parts) >= 3:
                            bill_id = parts[1]
                            customer_name = ' '.join(parts[2:])
                        else:
                            bill_id = bill_file.replace('.txt', '')
                            customer_name = "Customer"
                        
                        # Skip if we've already seen this bill ID
                        if bill_id in seen_bill_ids:
                            continue
                            
                        seen_bill_ids.add(bill_id)
                        
                        # Add the bill to the table
                        self.bill_area.insert('', END, values=(
                            bill_id,
                            "1",  # Default employee ID
                            customer_name,
                            "",  # No contact info from filename
                            "See bill file",  # Product placeholder
                            "",  # No quantity from filename
                            "",  # No date from filename
                            ""   # No price from filename
                        ))
                    except Exception as e:
                        print(f"Error processing bill file {bill_file}: {str(e)}")
                        
        except Exception as ex:
            print(f"Error loading bill files: {str(ex)}")
    
    def bill_area_click(self, event):
        """Handle bill area click to display bill details"""
        try:
            # Get the selected item
            selection = self.bill_area.selection()
            if not selection:
                return
                
            item = self.bill_area.item(selection[0])
            values = item['values']
            
            if not values or not values[0]:
                return
                
            # Get the bill ID from the selected row
            bill_id = values[0]
            
            # Try to find the bill file
            bill_files = []
            if os.path.exists('bill'):
                bill_files = [f for f in os.listdir('bill') if f.endswith('.txt') and str(bill_id) in f]
            
            if bill_files:
                # Open the first matching bill file
                with open(os.path.join('bill', bill_files[0]), 'r') as f:
                    bill_content = f.read()
                    
                # Show the bill in a new window
                bill_window = Toplevel(self.root)
                bill_window.title(f"Bill #{bill_id}")
                bill_window.geometry("500x600")
                bill_window.config(bg="#2c3e50")
                
                # Bill display area
                bill_text = Text(bill_window, font=("Courier New", 12), bg="#f8f9fa", fg="#2c3e50")
                bill_text.pack(fill=BOTH, expand=1, padx=10, pady=10)
                bill_text.insert('1.0', bill_content)
                bill_text.config(state=DISABLED)  # Make read-only
                
                # Close button
                ttk.Button(
                    bill_window, 
                    text="Close", 
                    command=bill_window.destroy,
                    style="Dark.TButton"
                ).pack(pady=10)
            else:
                messagebox.showinfo("Bill Not Found", "Could not find the bill file for this transaction.")
        except Exception as ex:
            print(f"Error displaying bill: {str(ex)}")
                
    def add_update_cart(self):
        try:
            # Log the cart update
            print(f"DEBUG - Product ID: {self.var_pid.get()}")
            print(f"DEBUG - Product Name: {self.var_pname.get()}")
            print(f"DEBUG - Price: {self.var_price.get()}")
            print(f"DEBUG - Quantity: {self.var_pquantity.get()}")
            print(f"DEBUG - Stock: {self.var_stock.get()}")
            
            # Fix the validation checks
            if self.var_pquantity.get() == "" or self.var_pid.get() == "":
                messagebox.showerror("Error", "Product or quantity not specified", parent=self.root)
                return
                
            try:
                quantity = int(self.var_pquantity.get())
                if quantity < 0:
                    messagebox.showerror("Error", "Quantity cannot be negative", parent=self.root)
                    return
            except ValueError:
                messagebox.showerror("Error", "Quantity must be a number", parent=self.root)
                return
                
            if self.var_stock.get() == "":
                messagebox.showerror("Error", "Stock information not available", parent=self.root)
                return
                
            try:
                stock = int(self.var_stock.get())
                if quantity > stock:
                    messagebox.showerror("Error", f"Cannot add more than available stock ({stock})", parent=self.root)
                    return
            except ValueError:
                messagebox.showerror("Error", "Invalid stock value", parent=self.root)
                return
                
            # Calculate the price
            price_cal = float(quantity * float(self.var_price.get()))
            print(f"DEBUG - Calculated price: {price_cal}")

            cart_data = [
                self.var_pid.get(),      # Product ID
                self.var_pname.get(),    # Product name
                price_cal,               # Calculated price
                str(quantity)            # Quantity as string
            ]

            ##=========update===========
            present = 'no'
            index = 0
            for row in self.cart_list_list:
                if self.var_pid.get() == row[0]:  # Check by product ID
                    present = 'yes'
                    break
                index += 1

            if present == 'yes':
                op = messagebox.askyesno("Already present!\nUpdate?\nPress 0 to Remove!", parent=self.root)
                if op == True:
                    if quantity == 0:
                        self.cart_list_list.pop(index)
                    else:
                        self.cart_list_list[index][2] = price_cal
                        self.cart_list_list[index][3] = str(quantity)
            else:
                self.cart_list_list.append(cart_data)

            self.show_cart()
            self.bill_update()
            messagebox.showinfo("Success", f"Added {quantity} x {self.var_pname.get()} to cart", parent=self.root)

        except Exception as ex:
            print(f"Error in add_update_cart: {str(ex)}")
            messagebox.showerror("Error", f"Failed to add to cart: {str(ex)}", parent=self.root)

    def show_cart(self):
        try:
            self.cart_list.delete(*self.cart_list.get_children())

            # Insert data into the Treeview
            for row in self.cart_list_list:
                
                # Extract values from the row
                values = (
                    row[1],  # pname
                    row[2],  # price_cal
                    row[3]   # quantity
                )
                
                # Insert the tuple of values into the Treeview
                self.cart_list.insert('', END, values=values)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
    
    def bill_update(self):
        bill_amt = 0
        for row in self.cart_list_list:
            bill_amt = bill_amt + float(row[2])

        self.lbl_bill_amount1.config(text=f'Bill Amount: Rs. {bill_amt:.2f}')

    def generate_bill(self):
        try:
            bill_amt = 0
            for row in self.cart_list_list:
                bill_amt = bill_amt+float(row[2])
            
            if not self.txt_name.get() or not self.txt_contact.get():
                messagebox.showerror("Error", "Customer details are required", parent=self.root)
                return
            
            if not self.cart_list.get_children():
                messagebox.showerror("Error", "Cart is empty", parent=self.root)
                return

            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    try:
                        # First, ensure the customer table exists
                        cursor.execute("""
                            CREATE TABLE IF NOT EXISTS customer (
                                customer_id INT PRIMARY KEY AUTO_INCREMENT,
                                customer_name VARCHAR(255) NOT NULL,
                                customer_contact VARCHAR(50)
                            )
                        """)
                        connection.commit()
                        
                        # Check if Employee table exists, create it if not
                        cursor.execute("""
                            CREATE TABLE IF NOT EXISTS Employee (
                                eid INT PRIMARY KEY AUTO_INCREMENT,
                                name VARCHAR(255) DEFAULT 'Default Employee',
                                gender VARCHAR(10) DEFAULT 'Other',
                                email VARCHAR(255) DEFAULT 'default@example.com',
                                contact VARCHAR(20) DEFAULT '0000000000',
                                Dob DATE DEFAULT '2000-01-01',
                                doj DATE DEFAULT '2023-01-01',
                                address VARCHAR(255) DEFAULT 'Default Address'
                            )
                        """)
                        connection.commit()
                        
                        # Check if there's at least one employee record
                        cursor.execute("SELECT COUNT(*) as count FROM Employee")
                        count = cursor.fetchone()['count']
                        
                        # If no employee exists, create a default one
                        if count == 0:
                            cursor.execute("""
                                INSERT INTO Employee (eid, name, gender, email, contact, Dob, doj, address) 
                                VALUES (1, 'Default Employee', 'Other', 'default@example.com', '0000000000', 
                                        '2000-01-01', '2023-01-01', 'Default Address')
                            """)
                            connection.commit()
                        
                        # Get current datetime
                        sale_date = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                        
                        # Use a transaction for data consistency
                        connection.autocommit = False
                        
                        # Get or create customer
                        customer_name = self.txt_name.get()
                        customer_contact = self.txt_contact.get()
                        
                        # Check if customer already exists
                        cursor.execute("SELECT customer_id FROM customer WHERE customer_name = %s AND customer_contact = %s", 
                                    (customer_name, customer_contact))
                        customer_row = cursor.fetchone()
                        
                        if customer_row:
                            customer_id = customer_row['customer_id']
                        else:
                            # Insert new customer
                            cursor.execute("INSERT INTO customer (customer_name, customer_contact) VALUES (%s, %s)", 
                                        (customer_name, customer_contact))
                            connection.commit()
                            cursor.execute("SELECT customer_id FROM customer WHERE customer_name = %s AND customer_contact = %s", 
                                        (customer_name, customer_contact))
                            customer_row = cursor.fetchone()
                            if customer_row:
                                customer_id = customer_row['customer_id']
                            else:
                                raise Exception("Failed to create customer record")
                        
                        # Get a valid employee ID
                        cursor.execute("SELECT eid FROM Employee LIMIT 1")
                        emp_row = cursor.fetchone()
                        eid = emp_row['eid'] if emp_row else 1
                        
                        # Check if Sale table has the correct structure
                        try:
                            # Try to insert a sale record
                            cursor.execute("INSERT INTO Sale (customer_id, sale_date, eid, price) VALUES (%s, %s, %s, %s)", 
                                        (customer_id, sale_date, eid, bill_amt))
                        except Exception as ex:
                            # If there's a constraint error, we might need to recreate the table
                            if "foreign key constraint" in str(ex).lower():
                                # First drop any dependent tables
                                try:
                                    cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
                                    cursor.execute("DROP TABLE IF EXISTS logsale")
                                    cursor.execute("DROP TABLE IF EXISTS Sales_Items")
                                    cursor.execute("DROP TABLE IF EXISTS Sale")
                                    cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
                                    
                                    # Recreate Sale table with correct constraints
                                    cursor.execute("""
                                        CREATE TABLE Sale (
                                            sale_id INT PRIMARY KEY AUTO_INCREMENT,
                                            eid INT NOT NULL,
                                            customer_id INT,
                                            cus_name VARCHAR(255) DEFAULT 'Customer',
                                            sale_date DATETIME NOT NULL,
                                            price DECIMAL(10, 2) NOT NULL,
                                            FOREIGN KEY (eid) REFERENCES Employee(eid),
                                            FOREIGN KEY (customer_id) REFERENCES customer(customer_id)
                                        )
                                    """)
                                    connection.commit()
                                    
                                    # Try the insert again
                                    cursor.execute("""
                                        INSERT INTO Sale (customer_id, sale_date, eid, price, cus_name) 
                                        VALUES (%s, %s, %s, %s, %s)
                                    """, (customer_id, sale_date, eid, bill_amt, customer_name))
                                except Exception as ex2:
                                    raise Exception(f"Failed to recreate Sale table: {str(ex2)}")
                            else:
                                raise ex

                        connection.commit()
                        
                        # Get the sale ID
                        cursor.execute("SELECT LAST_INSERT_ID() as sale_id")
                        sale_id_row = cursor.fetchone()
                        if sale_id_row:
                            sale_id = sale_id_row['sale_id']
                        else:
                            raise Exception("Failed to retrieve sale ID")

                        # Create Sales_Items table if it doesn't exist
                        cursor.execute("""
                            CREATE TABLE IF NOT EXISTS Sales_Items (
                                sales_item_id INT PRIMARY KEY AUTO_INCREMENT,
                                sale_id INT,
                                product_id INT,
                                quantity INT,
                                unit_price DECIMAL(10,2),
                                FOREIGN KEY (sale_id) REFERENCES Sale(sale_id),
                                FOREIGN KEY (product_id) REFERENCES Product(pid)
                            )
                        """)
                        connection.commit()
                        
                        # Insert each cart item
                        for item in self.cart_list.get_children():
                            item_details = self.cart_list.item(item, 'values')
                            product_name = item_details[0]
                            price = float(item_details[1])
                            quantity = int(item_details[2])

                            # Get product ID
                            cursor.execute("SELECT pid FROM Product WHERE name = %s", (product_name,))
                            product_row = cursor.fetchone()
                            if not product_row:
                                raise Exception(f"Product {product_name} not found in database")
                            
                            product_id = product_row['pid']
                            
                            # Get current stock
                            cursor.execute("SELECT quantity FROM Stock WHERE pid = %s", (product_id,))
                            stock_row = cursor.fetchone()
                            
                            if not stock_row:
                                raise Exception(f"Stock record for {product_name} not found")
                            
                            current_stock = stock_row['quantity']
                            
                            # Check if enough stock
                            if int(current_stock) < int(quantity):
                                raise Exception(f"Not enough stock for {product_name}")
                               
                            # Insert into Sales_Items
                            cursor.execute("""
                                INSERT INTO Sales_Items (sale_id, product_id, quantity, unit_price) 
                                VALUES (%s, %s, %s, %s)
                                """, (sale_id, product_id, quantity, price/quantity))
                            
                            # Update stock
                            cursor.execute("UPDATE Stock SET quantity = quantity - %s WHERE pid = %s", 
                                        (quantity, product_id))
                        
                        # Create LogSale table if it doesn't exist
                        cursor.execute("""
                            CREATE TABLE IF NOT EXISTS logsale (
                                log_id INT PRIMARY KEY AUTO_INCREMENT,
                                sale_id INT,
                                log_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                                FOREIGN KEY (sale_id) REFERENCES Sale(sale_id)
                            )
                        """)
                        connection.commit()
                        
                        # Log the sale
                        cursor.execute("""
                            INSERT INTO logsale (sale_id, log_date)
                            VALUES (%s, %s)
                            ON DUPLICATE KEY UPDATE log_date = VALUES(log_date)
                        """, (sale_id, sale_date))
                        
                        # Commit all changes
                        connection.commit()

                        # Generate bill text file
                        # Create bill directory if not exists
                        if not os.path.exists('bill'):
                            os.makedirs('bill')
                            
                        # Create a bill file with sale_id as the name
                        bill_filename = f"bill_{sale_id}_{customer_name.replace(' ', '_')}.txt"
                        bill_path = os.path.join('bill', bill_filename)
                        
                        with open(bill_path, 'w') as fp:
                            fp.write(f"\n{'='*50}\n")
                            fp.write(f"\tInventory Management System\n")
                            fp.write(f"{'='*50}\n")
                            fp.write(f"Bill Number: {sale_id}\n")
                            fp.write(f"Customer Name: {customer_name}\n")
                            fp.write(f"Customer Contact: {customer_contact}\n")
                            fp.write(f"Date: {sale_date}\n")
                            fp.write(f"{'='*50}\n")
                            fp.write(f"{'Product':<30}{'Qty':<10}{'Price':<10}\n")
                            fp.write(f"{'-'*50}\n")
                            
                            # Add items to the bill
                            for item in self.cart_list.get_children():
                                item_details = self.cart_list.item(item, 'values')
                                product_name = item_details[0]
                                price = float(item_details[1])
                                quantity = int(item_details[2])
                                fp.write(f"{product_name:<30}{quantity:<10}{price:<10}\n")
                                
                            fp.write(f"\n{'-'*50}\n")
                            fp.write(f"{'Total Amount:':<40}{bill_amt:>10}\n")
                            fp.write(f"{'='*50}\n")
                            fp.write(f"\nThank you for shopping with us!\n")
                        
                        # Clear cart and show success message
                        self.cart_list_list = []
                        self.show_cart()
                        self.bill_update()
                        messagebox.showinfo("Success", f"Bill generated successfully! Bill amount: {bill_amt}", parent=self.root)
                        
                        # Update dashboard if available
                        if self.dashboard:
                            self.dashboard.update_counts()
                        
                        # Refresh the bill area to show the new sale
                        self.show_bill()
                        
                    except Exception as ex:
                        # Log the error
                        print(f"Error in generate_bill: {str(ex)}")
                        connection.rollback()
                        messagebox.showerror("Error", f"Failed to generate bill: {str(ex)}", parent=self.root)
                    finally:
                        # Reset autocommit
                        connection.autocommit = True
            
        except Exception as ex:
            messagebox.showerror("Error", "Database connection failed", parent=self.root)

    def logout(self):
        # Log the logout
        print(f"User logged out for employee ID: {self.employee_id}")
        self.root.destroy()
        # Get the current directory and construct the path to login.py
        current_dir = os.path.dirname(os.path.abspath(__file__))
        login_path = os.path.join(current_dir, "login.py")
        os.system(f"python \"{login_path}\"")

    def get_data(self,ev):
        self.bill_list[:]
        index=self.sale_list.curselection()
        file_name=self.sale_list.get(index)

        self.bill_area.delete('1.0' ,END)


        fp=open(f'bill/{file_name}' ,'r')
        for i in fp:
            self.bill_area.insert(END,i)
            

        fp.close

    def clear(self):
        """Clear the bill display area"""
        self.var_searchby.set("Select")
        self.var_searchtxt.set("")
        self.showProduct()
        
        # Re-display bills from database/files
        self.bill_area.delete(*self.bill_area.get_children())
        self.show_bill()

    # --- Calculator Logic ---
    def calculator_button_click(self, char):
        if char == 'C':
            self.txt_calc.delete(0, END)
        elif char == '=':
            try:
                expression = self.txt_calc.get()
                # Only allow safe characters
                if not all(c in "0123456789+-*/.()" for c in expression):
                    raise ValueError("Invalid character in expression")
                result = eval(expression)
                self.txt_calc.delete(0, END)
                self.txt_calc.insert(END, str(result))
            except Exception as e:
                messagebox.showerror("Error", f"Invalid Input: {e}", parent=self.root)
                self.txt_calc.delete(0, END)
        else:
            self.txt_calc.insert(END, char)

    def show(self):
        self.sale_list.delete(0,END)
        for i in os.listdir('bill'):
            if i.split('.')[-1]=='txt':
                self.sale_list.insert(END,i)
                self.bill_list.append(i.split('.')[0])
        
    def clear_search(self):
        """Clear search fields and refresh product list"""
        self.var_searchby.set("Select")
        self.var_searchtxt.set("")
        self.showProduct()

if __name__=="__main__":
    root = Tk()
    root.geometry("800x600")
    root.title("Billing Area")
    obj = billingarea(root)
    # Display employee ID if provided
    if len(sys.argv) > 1:
        print(f"Employee ID: {sys.argv[1]}")
    root.mainloop() 