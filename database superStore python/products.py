from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from connectDb import connect


class productClass:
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
        style.map(
            "Dark.TButton",
            background=[("active", "#393e46")]
        )

        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()
        self.var_pid = StringVar()
        self.var_name = StringVar()
        self.var_Price = StringVar()
        self.var_quantity = StringVar()
        self.var_supplier = StringVar()
        self.var_sup_list = []
        self.var_category = StringVar()
        self.var_description = StringVar()
        self.var_brand = StringVar()
        self.var_Expiry = StringVar()

        SearchFrame = LabelFrame(
            self.root,
            text="Search Product",
            font=("goudy old style", 12),
            bd=2,
            relief=RIDGE,
            bg="#e6f7ff",
            fg="black",
        )
        SearchFrame.place(x=250, y=20, width=600, height=70)

        cmb_search = ttk.Combobox(
            SearchFrame,
            textvariable=self.var_searchby,
            values=("Select", "Name", "Category"),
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

        Label(
            self.root,
            text="Product Details",
            font=("goudy old style", 15, "bold"),
            bg="#004d80",
            fg="white",
        ).place(x=50, y=100, width=1000)

        Label(
            self.root,
            text="Product ID",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=50, y=150)
        Label(
            self.root,
            text="Name",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=350, y=150)
        Label(
            self.root,
            text="Description",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=750, y=150)

        txt_pid = Entry(
            self.root,
            textvariable=self.var_pid,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=150, y=150, width=180)
        txt_name = Entry(
            self.root,
            textvariable=self.var_name,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=420, y=150, width=180)
        txt_desc = Entry(
            self.root,
            textvariable=self.var_description,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=820, y=150, width=180)

        Label(
            self.root,
            text="Unit Price",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=50, y=190)
        Label(
            self.root,
            text="Brand",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=350, y=190)
        Label(
            self.root,
            text="Quantity",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=750, y=190)

        txt_price = Entry(
            self.root,
            textvariable=self.var_Price,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=150, y=190, width=180)
        txt_Brand = Entry(
            self.root,
            textvariable=self.var_brand,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=420, y=190, width=180)
        txt_Quantity = Entry(
            self.root,
            textvariable=self.var_quantity,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=820, y=190, width=180)

        Label(
            self.root,
            text="Category",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=50, y=270)
        Label(
            self.root,
            text="Supplier",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=350, y=270)
        Label(
            self.root,
            text="Expiry",
            font=("goudy old style", 12),
            bg="#f0f0f0",
            fg="black",
        ).place(x=750, y=270)

        txt_Category = Entry(
            self.root,
            textvariable=self.var_category,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=150, y=270, width=180)
        txt_supplier = Entry(
            self.root,
            textvariable=self.var_supplier,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=470, y=270, width=210)
        txt_exp = Entry(
            self.root,
            textvariable=self.var_Expiry,
            font=("goudy old style", 12),
            bg="white",
            fg="black",
        ).place(x=820, y=270, width=210)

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

        emp_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#e6f7ff")
        emp_frame.place(x=0, y=350, relwidth=1, height=150)

        scrolly = Scrollbar(emp_frame, orient=VERTICAL)
        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)

        self.ProductTable = ttk.Treeview(
            emp_frame,
            columns=("pid", "name", "description", "category_name", "unit_price", "brand_name", "quantity", "supplier_name", "Expiry_date"),
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set,
        )
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.ProductTable.xview)
        scrolly.config(command=self.ProductTable.yview)
        self.ProductTable.heading("pid", text="Product ID")
        self.ProductTable.heading("name", text="Name")
        self.ProductTable.heading("description", text="Description")
        self.ProductTable.heading("category_name", text="Category")
        self.ProductTable.heading("unit_price", text="Unit Price")
        self.ProductTable.heading("brand_name", text="Brand")
        self.ProductTable.heading("quantity", text="Quantity")
        self.ProductTable.heading("supplier_name", text="Supplier")
        self.ProductTable.heading("Expiry_date", text="Expiry")
        self.ProductTable["show"] = "headings"

        self.ProductTable.column("pid", width=90)
        self.ProductTable.column("name", width=100)
        self.ProductTable.column("description", width=100)
        self.ProductTable.column("category_name", width=100)
        self.ProductTable.column("unit_price", width=100)
        self.ProductTable.column("brand_name", width=100)
        self.ProductTable.column("quantity", width=100)
        self.ProductTable.column("supplier_name", width=100)
        self.ProductTable.column("Expiry_date", width=100)
        self.ProductTable.pack(fill=BOTH, expand=1)
        self.ProductTable.bind("<ButtonRelease-1>", self.get_data)
        
        # Status bar instead of footer with text
        self.lbl_status = Label(
            self.root,
            text="",
            font=("times new roman", 15),
            bg="#343a40",
            fg="white",
        )
        self.lbl_status.pack(side=BOTTOM, fill=X)
        
        # Load product data when window opens
        print("DEBUG: Loading product data on window open")
        self.show()

# ###########################################################################################

    def add(self):
        try:
            # Validate required fields
            if not self.var_name.get():
                messagebox.showerror("Error", "Product name is required!", parent=self.root)
                return
            if not self.var_brand.get():
                messagebox.showerror("Error", "Brand name is required!", parent=self.root)
                return
            if not self.var_category.get():
                messagebox.showerror("Error", "Category is required!", parent=self.root)
                return
            if not self.var_supplier.get():
                messagebox.showerror("Error", "Supplier is required!", parent=self.root)
                return
            if not self.var_Price.get():
                messagebox.showerror("Error", "Price is required!", parent=self.root)
                return
            if not self.var_quantity.get():
                messagebox.showerror("Error", "Quantity is required!", parent=self.root)
                return

            # Get all values
            name = self.var_name.get()
            price = self.var_Price.get()
            category = self.var_category.get()
            supplier = self.var_supplier.get()
            brand = self.var_brand.get()
            description = self.var_description.get()
            expiry_date = self.var_Expiry.get()
            quantity = self.var_quantity.get()

            connection = connect()
            try:
                cursor = connection.cursor()
                
                # Check if product name already exists
                cursor.execute("SELECT pid FROM Product WHERE name = %s", (name,))
                if cursor.fetchone():
                    messagebox.showerror("Error", "Product name already exists!", parent=self.root)
                    return

                # IMPORTANT: Let's examine the Brand table structure
                cursor.execute("DESCRIBE Brand")
                brand_columns = cursor.fetchall()
                print("Brand table structure:")
                for col in brand_columns:
                    print(f"  {col['Field']}: {col['Type']}, Null: {col['Null']}, Key: {col['Key']}, Default: {col['Default']}")
                
                # First check if the brand already exists
                cursor.execute("SELECT brand_id FROM Brand WHERE name = %s", (brand,))
                brand_result = cursor.fetchone()
                
                if brand_result:
                    # If brand exists, use its ID
                    brand_id = brand_result['brand_id']
                    print(f"DEBUG: Found existing brand '{brand}' with ID {brand_id}")
                else:
                    # Only create a new brand if it doesn't exist
                    cursor.execute("SELECT MAX(brand_id) as max_id FROM Brand")
                    max_id_result = cursor.fetchone()
                    brand_id = 1  # Default ID if no brands exist yet
                    if max_id_result and max_id_result['max_id'] is not None:
                        brand_id = max_id_result['max_id'] + 1
                    
                    print(f"DEBUG: Creating new brand '{brand}' with ID {brand_id}")
                    cursor.execute("INSERT INTO Brand (brand_id, name) VALUES (%s, %s)", 
                                 (brand_id, brand))
                    connection.commit()
                    print(f"DEBUG: New brand inserted with ID {brand_id}")

                # Similar approach for category
                cursor.execute("DESCRIBE Category")
                cat_columns = cursor.fetchall()
                print("Category table structure:")
                for col in cat_columns:
                    print(f"  {col['Field']}: {col['Type']}, Null: {col['Null']}, Key: {col['Key']}, Default: {col['Default']}")
                
                # First check if the category already exists
                cursor.execute("SELECT cat_id FROM Category WHERE name = %s", (category,))
                cat_result = cursor.fetchone()
                
                if cat_result:
                    # If category exists, use its ID
                    category_id = cat_result['cat_id']
                    print(f"DEBUG: Found existing category '{category}' with ID {category_id}")
                else:
                    # Only create a new category if it doesn't exist
                    cursor.execute("SELECT MAX(cat_id) as max_id FROM Category")
                    max_cat_id = cursor.fetchone()
                    category_id = 1
                    if max_cat_id and max_cat_id['max_id'] is not None:
                        category_id = max_cat_id['max_id'] + 1
                    
                    print(f"DEBUG: Creating new category '{category}' with ID {category_id}")
                    cursor.execute("INSERT INTO Category (cat_id, name) VALUES (%s, %s)", 
                                 (category_id, category))
                    connection.commit()
                    print(f"DEBUG: New category inserted with ID {category_id}")

                # Check supplier exists
                cursor.execute("SELECT supplier_id FROM Supplier WHERE name = %s", (supplier,))
                supplier_row = cursor.fetchone()
                if supplier_row is None:
                    messagebox.showerror("Error", "Supplier not found!", parent=self.root)
                    return
                supplier_id = supplier_row['supplier_id']

                # Validate price and quantity
                try:
                    price_val = float(price)
                    qty_val = int(quantity)
                    if price_val <= 0:
                        messagebox.showerror("Error", "Price must be greater than 0!", parent=self.root)
                        return
                    if qty_val <= 0:
                        messagebox.showerror("Error", "Quantity must be greater than 0!", parent=self.root)
                        return
                except ValueError:
                    messagebox.showerror("Error", "Invalid price or quantity value!", parent=self.root)
                    return

                # Examine Product table structure
                cursor.execute("DESCRIBE Product")
                prod_columns = cursor.fetchall()
                print("Product table structure:")
                for col in prod_columns:
                    print(f"  {col['Field']}: {col['Type']}, Null: {col['Null']}, Key: {col['Key']}, Default: {col['Default']}")

                # Generate a new product ID
                product_id = 1
                cursor.execute("SELECT MAX(pid) as max_id FROM Product")
                max_prod_id = cursor.fetchone()
                if max_prod_id and max_prod_id['max_id'] is not None:
                    product_id = max_prod_id['max_id'] + 1
                
                print(f"DEBUG: Using product_id = {product_id}")
                
                # Insert product with explicit IDs for everything
                cursor.execute("""
                    INSERT INTO Product (pid, name, description, cat_id, unit_price, brand_id)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (product_id, name, description, category_id, price_val, brand_id))
                connection.commit()
                print(f"DEBUG: Product inserted with ID {product_id}")
                
                # Generate a stock ID
                cursor.execute("SELECT MAX(stock_id) as max_id FROM Stock")
                stock_result = cursor.fetchone()
                stock_id = 1
                if stock_result and stock_result['max_id'] is not None:
                    stock_id = stock_result['max_id'] + 1
                
                # Insert Stock with explicit IDs
                cursor.execute("""
                    INSERT INTO Stock (stock_id, pid, quantity) 
                    VALUES (%s, %s, %s)
                """, (stock_id, product_id, qty_val))
                connection.commit()
                print(f"DEBUG: Stock inserted with ID {stock_id}")
                
                # Insert Expiry with explicit IDs
                expiry_value = expiry_date.strip() if expiry_date and expiry_date.strip() else None
                cursor.execute("""
                    INSERT INTO Expiry (stock_id, supplier_id, Expiry_date)
                    VALUES (%s, %s, %s)
                """, (stock_id, supplier_id, expiry_value))
                connection.commit()
                print("DEBUG: Expiry record inserted")

                messagebox.showinfo("Success", "Product Added Successfully", parent=self.root)
                self.show()
                if self.dashboard:
                    self.dashboard.update_counts()
                self.clear()

            except Exception as ex:
                print(f"Inner exception: {str(ex)}")
                connection.rollback()
                raise ex
            finally:
                if cursor:
                    cursor.close()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
            print(f"Error details: {str(ex)}")
        finally:
            if connection:
                connection.close()

    # ...rest of your methods (show, get_data, update, delete, clear, search) remain unchanged...

    # ...rest of your methods (show, get_data, update, delete, clear, search) remain unchanged...




    def show(self):
        try:
            print("DEBUG: show() method called - fetching products")
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    # Update status bar
                    self.lbl_status.config(text="Loading products...")
                    
                    # Use LEFT JOIN to ensure all products are shown even if some related data is missing
                    query = """
                        SELECT
                            p.pid,
                            p.name,
                            p.description,
                            IFNULL(c.name, 'No Category') as category_name,
                            p.unit_price,
                            IFNULL(b.name, 'No Brand') as brand_name,
                            IFNULL(s.quantity, 0) as quantity,
                            IFNULL(sup.name, 'No Supplier') as supplier_name,
                            IFNULL(e.Expiry_date, '') as Expiry_date
                        FROM
                            Product p
                        LEFT JOIN
                            Stock s ON p.pid = s.pid
                        LEFT JOIN
                            Category c ON p.cat_id = c.cat_id
                        LEFT JOIN
                            Brand b ON p.brand_id = b.brand_id
                        LEFT JOIN
                            Expiry e ON s.stock_id = e.stock_id
                        LEFT JOIN
                            Supplier sup ON e.supplier_id = sup.supplier_id
                    """
                    print(f"DEBUG: Executing query: {query}")
                    cursor.execute(query)
                    rows = cursor.fetchall()
                    print(f"DEBUG: Found {len(rows)} products")

                    # Clear the Treeview widget
                    self.ProductTable.delete(*self.ProductTable.get_children())
                    
                    # Insert data into the Treeview
                    for row in rows:
                        values = (
                            row['pid'],
                            row['name'],
                            row['description'],
                            row['category_name'],
                            row['unit_price'],
                            row['brand_name'],
                            row['quantity'],
                            row['supplier_name'],
                            row['Expiry_date']
                        )
                        self.ProductTable.insert('', END, values=values)
                    
                    count = len(self.ProductTable.get_children())
                    print(f"DEBUG: Inserted {count} products into the table")
                    self.lbl_status.config(text=f"Total products: {count}")
        except Exception as ex:
            self.lbl_status.config(text=f"Error: {str(ex)}")
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
            print(f"Show method error: {str(ex)}")
        finally:
            if connection:
                connection.close()


    def get_data(self, ev):
        try:
            # Get the selected item from the Treeview
            selected_item = self.ProductTable.selection()[0]
            # Extract values from the selected item
            values = self.ProductTable.item(selected_item, 'values')
            
            # Set values in tkinter variables
            self.var_pid.set(values[0])
            self.var_name.set(values[1])
            self.var_description.set(values[2])
            self.var_category.set(values[3])
            self.var_Price.set(values[4])
            self.var_brand.set(values[5])
            self.var_quantity.set(values[6])
            self.var_supplier.set(values[7])
            self.var_Expiry.set(values[8])
            
        except IndexError:
            # If no item is selected, do nothing
            pass
        except Exception as ex:
            print(f"Error in get_data: {str(ex)}")



    def update(self):
        try:
            # Validate required fields
            if not self.var_pid.get():
                messagebox.showerror("Error", "Product ID is required!", parent=self.root)
                return
            if not self.var_name.get():
                messagebox.showerror("Error", "Product name is required!", parent=self.root)
                return
            if not self.var_brand.get():
                messagebox.showerror("Error", "Brand name is required!", parent=self.root)
                return
            if not self.var_category.get():
                messagebox.showerror("Error", "Category is required!", parent=self.root)
                return
            if not self.var_supplier.get():
                messagebox.showerror("Error", "Supplier is required!", parent=self.root)
                return
            if not self.var_Price.get():
                messagebox.showerror("Error", "Price is required!", parent=self.root)
                return
            if not self.var_quantity.get():
                messagebox.showerror("Error", "Quantity is required!", parent=self.root)
                return

            # Get all values
            pid = self.var_pid.get()
            name = self.var_name.get()
            price = self.var_Price.get()
            category = self.var_category.get()
            supplier = self.var_supplier.get()
            brand = self.var_brand.get()
            description = self.var_description.get()
            expiry_date = self.var_Expiry.get()
            quantity = self.var_quantity.get()

            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    # Check if product exists
                    cursor.execute("SELECT * FROM product WHERE pid = %s", (pid,))
                    if not cursor.fetchone():
                        messagebox.showerror("Error", "Invalid Product ID!", parent=self.root)
                        return

                    # Get or create brand
                    cursor.execute("SELECT brand_id FROM Brand WHERE name = %s", (brand,))
                    brand_row = cursor.fetchone()
                    if brand_row is None:
                        cursor.execute("INSERT INTO Brand (name) VALUES (%s)", (brand,))
                        connection.commit()
                        brand_id = cursor.lastrowid
                    else:
                        brand_id = brand_row['brand_id']

                    # Get or create category
                    cursor.execute("SELECT cat_id FROM Category WHERE name = %s", (category,))
                    category_row = cursor.fetchone()
                    if category_row is None:
                        cursor.execute("INSERT INTO Category (name) VALUES (%s)", (category,))
                        connection.commit()
                        category_id = cursor.lastrowid
                    else:
                        category_id = category_row['cat_id']

                    # Check supplier
                    cursor.execute("SELECT supplier_id FROM Supplier WHERE name = %s", (supplier,))
                    supplier_row = cursor.fetchone()
                    if supplier_row is None:
                        messagebox.showerror("Error", "Supplier not found!", parent=self.root)
                        return
                    supplier_id = supplier_row['supplier_id']

                    # Validate price and quantity
                    try:
                        price_val = float(price)
                        qty_val = int(quantity)
                        if price_val <= 0:
                            messagebox.showerror("Error", "Price must be greater than 0!", parent=self.root)
                            return
                        if qty_val <= 0:
                            messagebox.showerror("Error", "Quantity must be greater than 0!", parent=self.root)
                            return
                    except ValueError:
                        messagebox.showerror("Error", "Invalid price or quantity value!", parent=self.root)
                        return

                    # Update Product
                    cursor.execute("""
                        UPDATE Product 
                        SET name = %s, description = %s, cat_id = %s, unit_price = %s, brand_id = %s 
                        WHERE pid = %s
                    """, (name, description, category_id, price_val, brand_id, pid))
                    connection.commit()

                    # Update Stock
                    cursor.execute("SELECT stock_id FROM Stock WHERE pid = %s", (pid,))
                    stock_row = cursor.fetchone()
                    if stock_row:
                        stock_id = stock_row['stock_id']
                        cursor.execute("UPDATE Stock SET quantity = %s WHERE pid = %s", (qty_val, pid))
                        connection.commit()

                        # Update Expiry
                        expiry_value = expiry_date.strip() if expiry_date and expiry_date.strip() else None
                        cursor.execute("""
                            UPDATE Expiry 
                            SET supplier_id = %s, Expiry_date = %s 
                            WHERE stock_id = %s
                        """, (supplier_id, expiry_value, stock_id))
                        connection.commit()
                    else:
                        messagebox.showerror("Error", "Stock record not found!", parent=self.root)
                        return

                    messagebox.showinfo("Success", "Product Updated Successfully", parent=self.root)
                    self.show()
                    if self.dashboard:
                        self.dashboard.update_counts()
                    self.clear()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
            print(f"Error details: {str(ex)}")
        finally:
            if connection:
                connection.close()



     

    def delete(self):
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    if self.var_pid.get().strip() == "":
                        messagebox.showerror("Error", "Product ID is Required", parent=self.root)
                        return

                    cursor.execute("SELECT * FROM product WHERE pid = %s", (self.var_pid.get(),))
                    row = cursor.fetchone()
                    if row is None:
                        messagebox.showerror("Error", "Invalid Product ID!", parent=self.root)
                        return

                    op = messagebox.askyesno("Confirm", "Are you sure you want to delete this product?")
                    if not op:
                        return

                    # Delete from Expiry and Stock
                    cursor.execute("SELECT stock_id FROM Stock WHERE pid = %s", (self.var_pid.get(),))
                    stock_rows = cursor.fetchall()
                    for stock_row in stock_rows:
                        stock_id = stock_row['stock_id']
                        cursor.execute("DELETE FROM Expiry WHERE stock_id = %s", (stock_id,))
                        cursor.execute("DELETE FROM Stock WHERE stock_id = %s", (stock_id,))

                    # Finally, delete the product
                    cursor.execute("DELETE FROM Product WHERE pid = %s", (self.var_pid.get(),))
                    connection.commit()

                    messagebox.showinfo("Success", "Product Deleted Successfully", parent=self.root)
                    self.clear()
                    # Update dashboard if available
                    if self.dashboard:
                        self.dashboard.update_counts()

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()  



    def clear(self):
        

        self.var_pid.set("")
        self.var_name.set("")
        self.var_description.set("")
        self.var_category.set("")
        self.var_Price.set("")
        self.var_brand.set("")
        self.var_quantity.set("")
        self.var_supplier.set("")
        self.var_Expiry.set("")


        self.show()


    def search(self):
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    if self.var_searchby.get() == "Select":
                        messagebox.showerror("Error", "Select search criteria", parent=self.root)
                        return
                    
                    search_field = ""
                    if self.var_searchby.get() == "Name":
                        search_field = "p.name"
                    elif self.var_searchby.get() == "Category":
                        search_field = "c.name"
                    else:
                        messagebox.showerror("Error", "Invalid search option", parent=self.root)
                        return
                    
                    # Set status message
                    self.lbl_status.config(text=f"Searching for: {self.var_searchtxt.get()}...")
                    
                    # Use LEFT JOIN to ensure all products are shown even if some related data is missing
                    query = f"""
                        SELECT
                            p.pid,
                            p.name,
                            p.description,
                            IFNULL(c.name, 'No Category') as category_name,
                            p.unit_price,
                            IFNULL(b.name, 'No Brand') as brand_name,
                            IFNULL(s.quantity, 0) as quantity,
                            IFNULL(sup.name, 'No Supplier') as supplier_name,
                            IFNULL(e.Expiry_date, '') as Expiry_date
                        FROM
                            Product p
                        LEFT JOIN
                            Stock s ON p.pid = s.pid
                        LEFT JOIN
                            Category c ON p.cat_id = c.cat_id
                        LEFT JOIN
                            Brand b ON p.brand_id = b.brand_id
                        LEFT JOIN
                            Expiry e ON s.stock_id = e.stock_id
                        LEFT JOIN
                            Supplier sup ON e.supplier_id = sup.supplier_id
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
                                row['description'],
                                row['category_name'],
                                row['unit_price'],
                                row['brand_name'],
                                row['quantity'],
                                row['supplier_name'],
                                row['Expiry_date']
                            )
                            self.ProductTable.insert('', END, values=values)
                        self.lbl_status.config(text=f"Found {len(rows)} product(s)")
                    else:
                        self.ProductTable.delete(*self.ProductTable.get_children())
                        self.lbl_status.config(text="No products found matching your search")
                        messagebox.showinfo("Information", "No products found matching your search", parent=self.root)
        except Exception as ex:
            self.lbl_status.config(text=f"Error: {str(ex)}")
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()




if __name__=="__main__":
    root= Tk()
    obj= productClass(root)
    root.mainloop()