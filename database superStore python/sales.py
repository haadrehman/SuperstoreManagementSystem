from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from connectDb import connect
import os

class salesClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Management System")
        self.root.config(bg="#1a1a2e")  # Darker blue background
        self.root.focus_force()

        # Create necessary database views on startup
        self.create_database_views()
        
        # Create stored procedures
        self.create_stored_procedures()

        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "Dark.TButton",
            foreground="white",
            background="#0f3460",  # Deep blue button
            font=("time new roman", 12, "bold"),
            borderwidth=1,
            focusthickness=3,
            focuscolor="none",
            padding=4
        )
        style.map(
            "Dark.TButton",
            background=[("active", "#16213e")]
        )

        # Enhanced header style
        style.configure(
            "Header.TLabel",
            foreground="white",
            background="#0f3460",
            font=("goudy old style", 14, "bold"),
            padding=10
        )

        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()
        self.bill_list = []

        # TITLE
        Label(
            self.root,
            text="Customer Bill Details",
            font=("goudy old style", 20, "bold"),
            bg="#0f3460",  # Deep blue
            fg="white",
        ).place(x=50, y=30, width=1000, height=50)

        # Search Frame
        search_frame = LabelFrame(self.root, text="Search Bills", font=("goudy old style", 12, "bold"),
                               bd=2, relief=RIDGE, bg="#16213e", fg="#e94560")
        search_frame.place(x=50, y=100, width=660, height=70)
        
        # Search dropdown
        cmb_search = ttk.Combobox(search_frame, textvariable=self.var_searchby,
                               values=("Select", "Bill Number", "Customer Name"), state='readonly', justify=CENTER,
                               font=("goudy old style", 11))
        cmb_search.place(x=10, y=10, width=180)
        cmb_search.current(0)
        
        # Search entry
        txt_search = Entry(search_frame, textvariable=self.var_searchtxt,
                        font=("goudy old style", 11), bg="#f1faee", fg="#1d3557")
        txt_search.place(x=200, y=10, width=200)
        
        # Search button
        btn_search = ttk.Button(search_frame, text="Search", 
                               command=self.search_bills,
                               style="Dark.TButton", cursor="hand2")
        btn_search.place(x=410, y=9, width=100, height=30)

        # Clear Button - More visible placement
        btn_clear = ttk.Button(
            self.root,
            text="Clear",
            command=self.clear,
            style="Dark.TButton",
            cursor="hand2"
        )
        btn_clear.place(x=720, y=120, width=100, height=35)

        # Refresh Button
        btn_refresh = ttk.Button(
            self.root,
            text="Refresh Bills",
            command=self.show,
            style="Dark.TButton",
            cursor="hand2"
        )
        btn_refresh.place(x=830, y=120, width=120, height=35)

        # Sale Frame - List of bills
        sale_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#16213e")
        sale_frame.place(x=50, y=180, width=200, height=300)
        
        # Bill list header
        Label(
            sale_frame,
            text="Bill Files",
            font=("goudy old style", 12, "bold"),
            bg="#0f3460",
            fg="white",
        ).pack(side=TOP, fill=X)

        scrolly = Scrollbar(sale_frame, orient=VERTICAL)

        self.sale_list = Listbox(
            sale_frame,
            font=("goudy old style", 12),
            bg="#f1faee",  # Light background for better readability
            fg="#1d3557",  # Dark text
            yscrollcommand=scrolly.set,
            selectbackground="#e94560",
            selectforeground="white"
        )
        scrolly.pack(side=RIGHT, fill=Y)
        scrolly.config(command=self.sale_list.yview)

        self.sale_list.pack(fill=BOTH, expand=1)
        self.sale_list.bind("<ButtonRelease-1>", self.get_data)

        # Bill Area
        bill_frame = Frame(self.root, bd=3, relief=RIDGE, bg="#16213e")
        bill_frame.place(x=280, y=180, width=500, height=300)
        Label(
            bill_frame,
            text="Customer Bill",
            font=("goudy old style", 14, "bold"),
            bg="#0f3460",
            fg="white",
        ).pack(side=TOP, fill=X)

        scrolly = Scrollbar(bill_frame, orient=VERTICAL)

        self.bill_area = Text(
            bill_frame,
            font=("Courier New", 12),  # Monospaced font for better alignment
            bg="#f1faee",  # Light background
            fg="#1d3557",  # Dark text
            yscrollcommand=scrolly.set,
            insertbackground="#1d3557"  # Cursor color
        )
        scrolly.pack(side=RIGHT, fill=Y)
        scrolly.config(command=self.bill_area.yview)

        self.bill_area.pack(fill=BOTH, expand=1)
        
        # Status bar
        self.lbl_status = Label(
            self.root,
            text="Status: Ready",
            font=("goudy old style", 10),
            bg="#0f3460",
            fg="white",
            anchor="w",
            padx=10
        )
        self.lbl_status.place(x=0, y=480, relwidth=1, height=20)
        
        # Load bills on startup
        self.show()

    def create_database_views(self):
        """Create database views for easier querying"""
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    # Create view for bill summary (includes customer info)
                    cursor.execute("""
                        CREATE OR REPLACE VIEW vw_bill_summary AS
                        SELECT 
                            s.sale_id, 
                            s.eid, 
                            IFNULL(c.customer_name, 'Customer') AS customer_name, 
                            IFNULL(c.customer_contact, '') AS customer_contact,
                            s.sale_date, 
                            s.price
                        FROM 
                            Sale s
                        LEFT JOIN 
                            customer c ON s.customer_id = c.customer_id
                    """)
                    
                    # Create view for bill items (products in each bill)
                    cursor.execute("""
                        CREATE OR REPLACE VIEW vw_bill_items AS
                        SELECT 
                            si.sale_id,
                            p.name AS product_name,
                            si.quantity,
                            si.unit_price,
                            (si.quantity * si.unit_price) AS total_price
                        FROM 
                            Sales_Items si
                        JOIN 
                            Product p ON si.product_id = p.pid
                    """)
                    
                    # Create view for aggregated products per bill
                    cursor.execute("""
                        CREATE OR REPLACE VIEW vw_bill_products AS
                        SELECT 
                            sale_id,
                            GROUP_CONCAT(product_name SEPARATOR ', ') AS products,
                            SUM(quantity) AS total_quantity,
                            SUM(total_price) AS total_amount
                        FROM 
                            vw_bill_items
                        GROUP BY 
                            sale_id
                    """)
                    
                    connection.commit()
                    print("Database views created successfully")
        except Exception as ex:
            print(f"Error creating database views: {str(ex)}")
        finally:
            if connection:
                connection.close()
    
    def create_stored_procedures(self):
        """Create stored procedures for bill operations"""
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    # Create logsale table if it doesn't exist
                    cursor.execute("""
                        CREATE TABLE IF NOT EXISTS logsale (
                            log_id INT PRIMARY KEY AUTO_INCREMENT,
                            sale_id INT,
                            log_date DATETIME DEFAULT CURRENT_TIMESTAMP,
                            FOREIGN KEY (sale_id) REFERENCES Sale(sale_id)
                        )
                    """)
                    
                    # Log any unlogged sales
                    cursor.execute("""
                        INSERT INTO logsale (sale_id, log_date)
                        SELECT s.sale_id, s.sale_date
                        FROM Sale s
                        LEFT JOIN logsale l ON s.sale_id = l.sale_id
                        WHERE l.sale_id IS NULL
                    """)
                    connection.commit()
                    
                    # 1. Stored procedure to get bill details by ID
                    cursor.execute("""
                        DROP PROCEDURE IF EXISTS sp_GetBillById;
                    """)
                    
                    cursor.execute("""
                        CREATE PROCEDURE sp_GetBillById(IN bill_id INT)
                        BEGIN
                            -- Bill header information
                            SELECT 
                                bs.*, 
                                bp.products, 
                                bp.total_quantity
                            FROM 
                                vw_bill_summary bs
                            LEFT JOIN 
                                vw_bill_products bp ON bs.sale_id = bp.sale_id
                            WHERE 
                                bs.sale_id = bill_id;
                                
                            -- Bill item details
                            SELECT * FROM vw_bill_items
                            WHERE sale_id = bill_id;
                        END
                    """)
                    
                    # 2. Stored procedure to search bills
                    cursor.execute("""
                        DROP PROCEDURE IF EXISTS sp_SearchBills;
                    """)
                    
                    cursor.execute("""
                        CREATE PROCEDURE sp_SearchBills(
                            IN search_type VARCHAR(50),
                            IN search_text VARCHAR(100)
                        )
                        BEGIN
                            IF search_type = 'bill_number' THEN
                                SELECT 
                                    sale_id, 
                                    customer_name 
                                FROM 
                                    vw_bill_summary
                                WHERE 
                                    sale_id LIKE CONCAT('%', search_text, '%');
                            ELSEIF search_type = 'customer_name' THEN
                                SELECT 
                                    sale_id, 
                                    customer_name 
                                FROM 
                                    vw_bill_summary
                                WHERE 
                                    customer_name LIKE CONCAT('%', search_text, '%');
                            ELSE
                                -- Return all bills if search type is invalid
                                SELECT 
                                    sale_id, 
                                    customer_name 
                                FROM 
                                    vw_bill_summary
                                ORDER BY 
                                    sale_id DESC;
                            END IF;
                        END
                    """)
                    
                    # 3. Stored procedure to get all bills
                    cursor.execute("""
                        DROP PROCEDURE IF EXISTS sp_GetAllBills;
                    """)
                    
                    cursor.execute("""
                        CREATE PROCEDURE sp_GetAllBills()
                        BEGIN
                            SELECT 
                                sale_id, 
                                customer_name 
                            FROM 
                                vw_bill_summary
                            ORDER BY 
                                sale_id DESC;
                        END
                    """)
                    
                    # 4. Stored procedure to log a sale 
                    cursor.execute("""
                        DROP PROCEDURE IF EXISTS sp_LogSale;
                    """)
                    
                    cursor.execute("""
                        CREATE PROCEDURE sp_LogSale(IN p_sale_id INT)
                        BEGIN
                            INSERT INTO logsale (sale_id, log_date)
                            VALUES (p_sale_id, NOW());
                        END
                    """)
                    
                    # 5. Stored procedure to format bill content
                    cursor.execute("""
                        DROP PROCEDURE IF EXISTS sp_FormatBillContent;
                    """)
                    
                    cursor.execute("""
                        CREATE PROCEDURE sp_FormatBillContent(IN p_sale_id INT)
                        BEGIN
                            -- Get bill header
                            SELECT 
                                bs.sale_id,
                                bs.customer_name,
                                bs.customer_contact,
                                bs.sale_date,
                                bs.price,
                                GROUP_CONCAT(
                                    CONCAT(
                                        RPAD(bi.product_name, 30, ' '),
                                        RPAD(bi.quantity, 10, ' '),
                                        RPAD(bi.total_price, 10, ' ')
                                    )
                                    SEPARATOR '\n'
                                ) AS formatted_items
                            FROM 
                                vw_bill_summary bs
                            JOIN
                                vw_bill_items bi ON bs.sale_id = bi.sale_id
                            WHERE 
                                bs.sale_id = p_sale_id
                            GROUP BY
                                bs.sale_id, bs.customer_name, bs.customer_contact, bs.sale_date, bs.price;
                        END
                    """)
                    
                    # 6. Stored procedure to get total sales count
                    cursor.execute("""
                        DROP PROCEDURE IF EXISTS sp_GetSalesCount;
                    """)
                    
                    cursor.execute("""
                        CREATE PROCEDURE sp_GetSalesCount()
                        BEGIN
                            SELECT COUNT(*) AS total_sales FROM Sale;
                        END
                    """)
                    
                    connection.commit()
                    print("Stored procedures created successfully")
        except Exception as ex:
            print(f"Error creating stored procedures: {str(ex)}")
        finally:
            if connection:
                connection.close()

    ##++++++++++++++++++++++++++++++++++++++++++++++++++++Functions+++++++++++++++++++++++++++++++++++++++++++++

    def show(self):
        # Ensure the 'bill' directory exists
        if not os.path.exists('bill'):
            os.makedirs('bill')
            self.lbl_status.config(text="Status: Created new bill directory")
            
        # Clear existing items
        self.sale_list.delete(0, END)
        self.bill_list.clear()
        
        # Count how many bills we find
        bill_count = 0
        
        # First try to load bills from the database using stored procedure
        try:
            from connectDb import connect
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    # Call stored procedure to get all bills
                    cursor.execute("CALL sp_GetAllBills()")
                    db_bills = cursor.fetchall()
                    
                    # Add DB bills to the list
                    for bill in db_bills:
                        sale_id = bill['sale_id']
                        customer_name = bill['customer_name'] if bill['customer_name'] else "Customer"
                        file_name = f"bill_{sale_id}_{customer_name.replace(' ', '_')}.txt"
                        
                        # Check if bill file exists, if not create a placeholder
                        if not os.path.exists(f"bill/{file_name}"):
                            # Try to use sp_FormatBillContent to get formatted bill content
                            try:
                                cursor.execute("CALL sp_FormatBillContent(%s)", (sale_id,))
                                formatted_result = cursor.fetchone()
                                
                                if formatted_result and 'formatted_items' in formatted_result:
                                    # Create formatted bill content from stored procedure result
                                    bill_content = "\n" + "="*50 + "\n"
                                    bill_content += "\tInventory Management System\n"
                                    bill_content += "="*50 + "\n"
                                    bill_content += f"Bill Number: {formatted_result['sale_id']}\n"
                                    bill_content += f"Customer Name: {formatted_result['customer_name']}\n"
                                    bill_content += f"Customer Contact: {formatted_result['customer_contact']}\n"
                                    bill_content += f"Date: {formatted_result['sale_date']}\n"
                                    bill_content += "="*50 + "\n"
                                    bill_content += f"{'Product':<30}{'Qty':<10}{'Price':<10}\n"
                                    bill_content += "-"*50 + "\n"
                                    bill_content += formatted_result['formatted_items'] + "\n"
                                    bill_content += "\n" + "-"*50 + "\n"
                                    bill_content += f"{'Total Amount:':<40}{formatted_result['price']:>10.2f}\n"
                                    bill_content += "="*50 + "\n"
                                    bill_content += "\nThank you for shopping with us!\n"
                                    
                                    with open(f'bill/{file_name}', 'w') as fp:
                                        fp.write(bill_content)
                                else:
                                    # Fallback to simple placeholder if formatting fails
                                    with open(f'bill/{file_name}', 'w') as fp:
                                        fp.write(f"Bill #{sale_id}\nCustomer: {customer_name}\n\nThis is a database bill record.\nThe original bill details might be stored in the database.")
                            except Exception as format_ex:
                                print(f"Error using bill format procedure: {str(format_ex)}")
                                # Fallback to simple placeholder
                                with open(f'bill/{file_name}', 'w') as fp:
                                    fp.write(f"Bill #{sale_id}\nCustomer: {customer_name}\n\nThis is a database bill record.\nThe original bill details might be stored in the database.")
                        
                        # Add to listbox and internal list
                        self.sale_list.insert(END, file_name)
                        self.bill_list.append(f"bill_{sale_id}")
                        bill_count += 1
                        
                    # Call sp_LogSale for any bills that aren't logged yet
                    try:
                        cursor.execute("""
                            SELECT s.sale_id 
                            FROM Sale s 
                            LEFT JOIN logsale l ON s.sale_id = l.sale_id 
                            WHERE l.sale_id IS NULL
                        """)
                        unlogged_sales = cursor.fetchall()
                        
                        for sale in unlogged_sales:
                            cursor.execute("CALL sp_LogSale(%s)", (sale['sale_id'],))
                        
                        if unlogged_sales:
                            connection.commit()
                            print(f"Logged {len(unlogged_sales)} previously unlogged sales")
                    except Exception as log_ex:
                        print(f"Error logging sales: {str(log_ex)}")
        except Exception as ex:
            print(f"Error loading bills from database: {str(ex)}")
            # Continue to file loading if database fails
        finally:
            if connection:
                connection.close()
                
        # Get all bill files (those not already added from the database)
        try:
            existing_ids = set(self.bill_list)
            for i in os.listdir('bill'):
                if i.split('.')[-1] == 'txt':
                    # Extract bill ID from filename
                    bill_id = ""
                    if i.startswith("bill_") and "_" in i:
                        bill_id = i.split("_")[1]
                    
                    # Only add if not already in list
                    if f"bill_{bill_id}" not in existing_ids:
                        self.sale_list.insert(END, i)
                        self.bill_list.append(i.split('.')[0])
                        bill_count += 1
            
            if bill_count > 0:
                self.lbl_status.config(text=f"Status: Found {bill_count} bill file(s)")
            else:
                self.lbl_status.config(text="Status: No bill files found")
                self.bill_area.delete('1.0', END)
                self.bill_area.insert(END, "No bills found.\n\nPossible reasons:\n1. No sales have been made yet\n2. Bills are stored in a different location\n\nTry generating a new bill from the billing area.")
        except Exception as ex:
            self.lbl_status.config(text=f"Status: Error loading bills - {str(ex)}")
            messagebox.showerror("Error", f"Error loading bills: {str(ex)}", parent=self.root)

    def get_data(self, ev):
        try:
            index = self.sale_list.curselection()
            if not index:
                return
                
            file_name = self.sale_list.get(index)
            
            # Clear previous bill content
            self.bill_area.delete('1.0', END)
            
            # Extract bill ID if present
            bill_id = None
            if file_name.startswith("bill_") and "_" in file_name:
                bill_id = file_name.split("_")[1]
            
            # First try to get from database if we have a bill ID, using stored procedure
            if bill_id:
                try:
                    from connectDb import connect
                    connection = connect()
                    if connection is not None:
                        with connection.cursor() as cursor:
                            # First, ensure the sale is logged (using sp_LogSale)
                            try:
                                cursor.execute("SELECT * FROM logsale WHERE sale_id = %s", (bill_id,))
                                log_entry = cursor.fetchone()
                                
                                if not log_entry:
                                    # If not logged, log it now
                                    cursor.execute("CALL sp_LogSale(%s)", (bill_id,))
                                    connection.commit()
                                    print(f"Logged sale {bill_id} on view")
                                    
                                    # Update dashboard if available
                                    if hasattr(self, 'dashboard') and self.dashboard:
                                        self.dashboard.update_counts()
                            except Exception as log_ex:
                                print(f"Error checking/creating log: {str(log_ex)}")
                            
                            # Call stored procedure to get bill details
                            cursor.execute("CALL sp_GetBillById(%s)", (bill_id,))
                            
                            # Get the bill header info (first result set)
                            sale_details = cursor.fetchone()
                            
                            # Move to the next result set (bill items)
                            cursor.nextset()
                            sale_items = cursor.fetchall()
                            
                            if sale_details:
                                # Format bill from database
                                bill_content = "\n" + "="*50 + "\n"
                                bill_content += "\tInventory Management System\n"
                                bill_content += "="*50 + "\n"
                                bill_content += f"Bill Number: {sale_details['sale_id']}\n"
                                bill_content += f"Customer Name: {sale_details['customer_name']}\n"
                                bill_content += f"Customer Contact: {sale_details['customer_contact']}\n"
                                bill_content += f"Date: {sale_details['sale_date']}\n"
                                bill_content += "="*50 + "\n"
                                bill_content += f"{'Product':<30}{'Qty':<10}{'Price':<10}\n"
                                bill_content += "-"*50 + "\n"
                                
                                for item in sale_items:
                                    product_name = item['product_name']
                                    quantity = item['quantity']
                                    price = item['total_price']
                                    bill_content += f"{product_name:<30}{quantity:<10}{price:<10.2f}\n"
                                
                                bill_content += "\n" + "-"*50 + "\n"
                                bill_content += f"{'Total Amount:':<40}{sale_details['price']:>10.2f}\n"
                                bill_content += "="*50 + "\n"
                                bill_content += "\nThank you for shopping with us!\n"
                                
                                # Save the formatted bill to a file
                                with open(f'bill/{file_name}', 'w') as fp:
                                    fp.write(bill_content)
                                
                                # Display the bill
                                self.bill_area.insert(END, bill_content)
                                self.lbl_status.config(text=f"Status: Loaded bill {bill_id} from database")
                                return
                except Exception as db_ex:
                    print(f"Error getting bill from database: {str(db_ex)}")
                    # Continue to file loading
                finally:
                    if connection:
                        connection.close()
                    
            # If database failed or not found, try to get from file
            if os.path.exists(f'bill/{file_name}'):
                with open(f'bill/{file_name}', 'r') as fp:
                    bill_content = fp.read()
                    self.bill_area.insert(END, bill_content)
                    
                self.lbl_status.config(text=f"Status: Loaded bill {file_name}")
            else:
                self.bill_area.insert(END, f"Error: Bill file '{file_name}' not found.")
                self.lbl_status.config(text=f"Status: Bill file not found")
                
        except Exception as ex:
            self.lbl_status.config(text=f"Status: Error loading bill - {str(ex)}")
            messagebox.showerror("Error", f"Error loading bill: {str(ex)}", parent=self.root)

    def search_bills(self):
        search_by = self.var_searchby.get()
        search_text = self.var_searchtxt.get().strip()
        
        if search_by == "Select" or not search_text:
            messagebox.showinfo("Info", "Please select search criteria and enter search text", parent=self.root)
            return
            
        # Clear existing items
        self.sale_list.delete(0, END)
        self.bill_list.clear()
        
        # Get all bill files
        bill_files = []
        if os.path.exists('bill'):
            bill_files = [f for f in os.listdir('bill') if f.endswith('.txt')]
        
        # Filter bills based on search criteria
        found_count = 0
        
        if search_by == "Bill Number":
            # Search by bill number
            for file in bill_files:
                if file.startswith("bill_") and "_" in file:
                    try:
                        bill_id = file.split("_")[1]
                        if search_text in bill_id:
                            self.sale_list.insert(END, file)
                            self.bill_list.append(file.split('.')[0])
                            found_count += 1
                    except:
                        pass
                        
        elif search_by == "Customer Name":
            # Search by customer name
            for file in bill_files:
                try:
                    if "_" in file and file.count("_") >= 2:
                        # Extract customer name from bill_ID_CustomerName.txt format
                        customer_name = "_".join(file.split("_")[2:]).replace(".txt", "")
                        if search_text.lower() in customer_name.lower().replace("_", " "):
                            self.sale_list.insert(END, file)
                            self.bill_list.append(file.split('.')[0])
                            found_count += 1
                except:
                    pass
                    
        # Also try database search using stored procedure
        try:
            from connectDb import connect
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    # Map search type to procedure parameter
                    search_type = "bill_number" if search_by == "Bill Number" else "customer_name"
                    
                    # Call the stored procedure for searching
                    cursor.execute("CALL sp_SearchBills(%s, %s)", (search_type, search_text))
                    db_bills = cursor.fetchall()
                    
                    for bill in db_bills:
                        sale_id = bill['sale_id']
                        customer_name = bill['customer_name'] if bill['customer_name'] else "Customer"
                        file_name = f"bill_{sale_id}_{customer_name.replace(' ', '_')}.txt"
                        
                        # Only add if not already in the list
                        if file_name not in bill_files:
                            self.sale_list.insert(END, file_name)
                            self.bill_list.append(f"bill_{sale_id}")
                            found_count += 1
        except Exception as ex:
            print(f"Database search error: {str(ex)}")
        
        # Update status
        if found_count > 0:
            self.lbl_status.config(text=f"Status: Found {found_count} bill(s) matching '{search_text}'")
        else:
            self.lbl_status.config(text=f"Status: No bills found matching '{search_text}'")
            self.bill_area.delete('1.0', END)
            self.bill_area.insert(END, f"No bills found matching '{search_text}'.\n\nTry a different search term or criteria.")
            
        return found_count

    def clear(self):
        self.show()
        self.bill_area.delete('1.0', END)
        self.lbl_status.config(text="Status: View cleared")

if __name__ == "__main__":
    root = Tk()
    obj = salesClass(root)
    root.mainloop()