import datetime
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from connectDb import connect

import os


class salesClass:
    def __init__(self,root):
        self.root= root
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Management System") 
        self.root.config(bg="#040f13")
        self.root.focus_force()


     ## ALL VARIABLES
        self.var_searchby= StringVar()
        self.var_searchtxt= StringVar()
        self.bill_list = []
        self.cart_list_list=[]
        





        ##TITLE 
        Label(self.root,text="Customer Bill Details" ,font=("goudy old style",11),bg="#0b2d39",fg="white").place(x=50,y=30,width=1000,height=100)

        btn_clear=Button(self.root,text="Clear" ,command=self.clear,font=("time new roman",10),bg="#1e7898" ,fg="white",cursor="hand2").place(x=860,y=180,width=110 ,height=28)


        ##==============product area ====================================+
        

        SearchFrame=LabelFrame(self.root,text="Search Product" ,font=("goudy old style",12),bd=2,relief=RIDGE, bg="white")
        SearchFrame.place(x=50,y=40,width=330,height=110)


        ##option 
        cmb_search=ttk.Combobox(SearchFrame,textvariable=self.var_searchby,values=("Select" ,"Name " ),state='readonly' , justify=CENTER,font=("time new roman",10))
        cmb_search.place(x=10,y=10,width=80)
        cmb_search.current(0)

        txt_search=Entry(SearchFrame,textvariable=self.var_searchtxt,font=("time new roman",10),bg="lightgrey").place(x=150,y=10)
        btn_search=Button(SearchFrame,text="Search", command=self.search ,font=("time new roman",10),bg="#1e7898" ,fg="white",cursor="hand2").place(x=150,y=30,width=70 ,height=20)

        emp_frame = Frame (self.root , bd= 3 ,relief=RIDGE)
        emp_frame.place(x=50,y=150,width=340,height=330)

        scrolly=Scrollbar(emp_frame, orient=VERTICAL)
        scrollx=Scrollbar(emp_frame, orient=HORIZONTAL)

        self.ProductTable=ttk.Treeview(emp_frame , columns=("pid","name","name","unit_price","name","quantity"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.ProductTable.xview)
        
        scrolly.config(command=self.ProductTable.yview)
        self.ProductTable.heading("pid" , text="Product ID")
        self.ProductTable.heading("name" , text="Name")
        
        self.ProductTable.heading("name" , text="Category")
        self.ProductTable.heading("unit_price" , text="Unit_Price")
        self.ProductTable.heading("name" , text="Brand")
        self.ProductTable.heading("quantity" , text="Quantity")
        
        self.ProductTable["show"] = "headings"


        self.ProductTable.column("pid" , width=40)
        self.ProductTable.column("name" , width=40)
        
        self.ProductTable.column("name" , width=40)
        self.ProductTable.column("unit_price" , width=40)
        self.ProductTable.column("name" , width=40)
        self.ProductTable.column("quantity" , width=40)
        
        
        self.ProductTable.pack(fill=BOTH ,expand=1)
        self.ProductTable.bind("<ButtonRelease-1>",self.get_data_product)

        lbl_note=Label(emp_frame,text="NOTE: Enter 0 Quantity to Remove Product from the Cart",font=("goudy old style",10),anchor="w",bg="white",fg="red").pack(side=BOTTOM,fill=X)


        ##=====================================CUSTOMER +============================================+
        # Customer Details Frame
        customer_frame = Frame(self.root, bd=4, relief=RIDGE)
        customer_frame.place(x=390, y=50, width=400, height=200)
        
        lbl_name = Label(customer_frame, text="Name", font=("Helvetica", 12))
        lbl_name.place(x=10, y=10, width=100)
        self.txt_name = Entry(customer_frame, font=("Helvetica", 12))
        self.txt_name.place(x=180, y=10, width=150, height=20)
        
        lbl_contact = Label(customer_frame, text="Contact No.", font=("Helvetica", 12))
        lbl_contact.place(x=10, y=50, width=100)
        self.txt_contact = Entry(customer_frame, font=("Helvetica", 12))
        self.txt_contact.place(x=180, y=50, width=150, height=20)


        #++++====================Cal and Cart area===================+

        # Cart and Calculator Frame
        cart_calc_frame = Frame(self.root, bd=4, relief=RIDGE)
        cart_calc_frame.place(x=390, y=130, width=400, height=400)
        
        # Calculator
        calc_frame = Frame(cart_calc_frame, bd=4, relief=RIDGE)
        calc_frame.place(x=10, y=10, width=200, height=250)
        
        self.txt_calc = Entry(calc_frame, font=("Helvetica", 18), bd=5, relief=GROOVE)
        self.txt_calc.grid(row=0, column=0, columnspan=11)
        
        btns = [
            '7', '8', '9', '+',
            '4', '5', '6', '-',
            '1', '2', '3', '*',
            'C', '0', '=', '/'
        ]
        
        row = 1
        col = 0
        for btn in btns:
            command = lambda x=btn: self.on_button_click(x)
            b = Button(calc_frame, text=btn, font=("Helvetica", 14), command=command)
            b.grid(row=row, column=col, pady=5, padx=5, sticky="w")
            col += 1
            if col == 4:
                row += 1
                col = 0
        
        # Cart

        self.var_pid=StringVar()
        self.var_pname=StringVar()
        self.var_price=StringVar()
        self.var_pquantity= StringVar()
        self.var_stock=StringVar()




        cart_frame = Frame(cart_calc_frame, bd=4, relief=RIDGE)
        cart_frame.place(x=210, y=10, width=200, height=250)
        
        scrolly1=Scrollbar(cart_frame, orient=VERTICAL)
        scrollx1=Scrollbar(cart_frame, orient=HORIZONTAL)

        self.cart_list = ttk.Treeview(cart_frame, columns=("name", "price", "qty"),yscrollcommand=scrolly1.set,xscrollcommand=scrollx1.set)
        scrollx1.pack(side=BOTTOM, fill=X)
        scrolly1.pack(side=RIGHT, fill=Y)
        scrollx1.config(command=self.cart_list.xview)
        
        scrolly1.config(command=self.cart_list.yview)
        self.cart_list.heading("name", text="Name")
        self.cart_list.heading("price", text="Price")
        self.cart_list.heading("qty", text="Qty")
        self.cart_list['show'] = 'headings'

        self.cart_list.column("name" , width=30)
        self.cart_list.column("price" , width=30)
        
        
        self.cart_list.column("qty" , width=30)
        self.cart_list.pack(fill=BOTH, expand=1)
        ##self.cart_list.bind("<ButtonRelease-1>",self.get_data)





        lbl_p_name=Label(cart_calc_frame,text="Product Name",font=("times new roman",15),bg="white").place(x=5,y=270)
        txt_p_name=Entry(cart_calc_frame,textvariable=self.var_pname,font=("times new roman",15),bg="white",state="readonly").place(x=5,y=300,width=150,height=22)

        lbl_p_price=Label(cart_calc_frame,text="Unit Price",font=("times new roman",15),bg="white").place(x=160,y=270)
        txt_p_price=Entry(cart_calc_frame,textvariable=self.var_price,font=("times new roman",15),bg="white",state="readonly").place(x=160,y=300,width=100,height=22)

        lbl_p_quantity=Label(cart_calc_frame,text="Quantity",font=("times new roman",15),bg="white").place(x=270,y=270)
        txt_p_name=Entry(cart_calc_frame,textvariable=self.var_pquantity,font=("times new roman",15),bg="white").place(x=270,y=300,width=100,height=22)


        self.lbl_instock=Label(cart_calc_frame,text="In Stock ",font=("times new roman",12),bg="white")
        self.lbl_instock.place(x=5,y=330)

        btn_add=Button(cart_calc_frame,text="ADD/Update" ,command=self.add_update_cart,font=("time new roman",8),bg="#1e7898" ,fg="white",cursor="hand2").place(x=160,y=330,width=100 ,height=20)


        ##+++++BILL AREA+==


        bill_frame=Frame(self.root,bd=3,relief=RIDGE)
        bill_frame.place(x=790,y=50,width=300,height=330)
        Label(bill_frame,text="Customer Bill Area" ,font=("goudy old style",11),bg="#0b2d39",fg="white").pack(side=TOP,fill=X)

        scrolly=Scrollbar(bill_frame, orient=VERTICAL)
        
        

        self.bill_area=ttk.Treeview(bill_frame, columns=("sale_id", "eid", "customer_name" , "customer_contact","name","quantity","sale_date","price"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.bill_area.yview)
        self.cart_list.heading("sale_id", text="Sale ID")
        self.cart_list.heading("eid", text="Emp_ID")
        self.cart_list.heading("customer_name", text="Customer_name")
        self.cart_list.heading("customer_contact", text="Contact")
        self.cart_list.heading("name", text="Product_name")
        self.cart_list.heading("quantity", text="Qunatity Sold")
        self.cart_list.heading("sale_date", text="Sale_date")
        self.cart_list.heading("price", text="Total Price")
        self.cart_list['show'] = 'headings'

        self.cart_list.column("sale_id" , width=30)
        self.cart_list.column("eid" , width=30)
        self.cart_list.column("customer_name" , width=30)
        self.cart_list.column("customer_contact" , width=30)
        self.cart_list.column("name" , width=30)
        self.cart_list.column("quantity" , width=30)
        self.cart_list.column("sale_date" , width=30)
        self.cart_list.column("price" , width=30)

        self.bill_area.pack(fill=BOTH,expand=1)

        bill_cal_frame=Frame(self.root,bd=3,relief=RIDGE)
        bill_cal_frame.place(x=790,y=380,width=300,height=120)
        self.lbl_bill_amount1=Label(bill_cal_frame,text="Bill Amount\n",font=("times new roman",15),bg="blue",fg="white")
        self.lbl_bill_amount1.place(x=5,y=0,width=300)

        btn_add=Button(bill_cal_frame,text="Print" ,font=("time new roman",12),bg="#1e7898" ,fg="white",cursor="hand2").place(x=5,y=50,width=100 ,height=50)

        btn_clearall=Button(bill_cal_frame,text="Clear all" ,font=("time new roman",12),bg="#1e7898" ,fg="white",cursor="hand2").place(x=105,y=50,width=100 ,height=50)

        btn_genbill=Button(bill_cal_frame,text="Generate Bill",command=self.generate_bill ,font=("time new roman",11),bg="#1e7898" ,fg="white",cursor="hand2").place(x=205,y=50,width=100 ,height=50)

        self.showProduct()



##++++++++++++++++++++++++++++++++++++++++++++++++++++Functions+++++++++++++++++++++++++++++++++++++++++++++

    def show(self):
        self.sale_list.delete(0,END)
        for i in os.listdir('bill'):
            if i.split('.')[-1]=='txt':
                self.sale_list.insert(END,i)
                self.bill_list.append(i.split('.')[0])
        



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
        self.show()
        self.bill_area.delete('1.0',END)




    def search(self):
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    if self.var_searchby.get() == "Select" or self.var_searchby.get() == "" or self.var_searchby.get() == "Name" or self.var_searchby.get() == "Category":
                        messagebox.showerror("Error! Search by using Options", parent=self.root)
                    else:
                        # Use parameterized query to prevent SQL injection
                        query = f"""SELECT
                                        p.pid,
                                        p.name ,
                                        p.description,
                                        c.name,
                                        p.unit_price,
                                        b.name ,
                                        s.quantity,
                                        sup.name,
                                        e.Expiry_date 
                                        
                                    FROM
                                        Product p
                                    JOIN
                                        Stock s ON p.pid = s.pid
                                    JOIN
                                        Category c ON p.cat_id = c.cat_id
                                    JOIN
                                        Brand b ON p.brand_id = b.brand_id
                                    JOIN
                                        Expiry e ON s.stock_id = e.stock_id
                                    JOIN
                                        Supplier sup ON e.supplier_id = sup.supplier_id WHERE  {self.var_searchby.get()} LIKE %s;"""
                        cursor.execute(query, ('%' + self.var_searchtxt.get() + '%',))
                        rows = cursor.fetchall()
                        
                        if len(rows) != 0:
                            self.ProductTable.delete(*self.ProductTable.get_children())
                            for row in rows:
                                 # Extract values from the dictionary and convert to tuple
                                    values = (row['pid'], row['name'],  row['name'], row['unit_price'],
                                    row['name'], row['quantity'], row['description'],row['name'], row['Expiry_date'])
                                    # Insert the tuple of values into the Treeview
                                    self.ProductTable.insert('', END, values=values)
                        else:
                            messagebox.showerror("Error! No record Found!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()


    def on_button_click(self, char):
        if char == 'C':
            self.txt_calc.delete(0, END)
        elif char == '=':
            try:
                result = eval(self.txt_calc.get())
                self.txt_calc.delete(0, END)
                self.txt_calc.insert(END, str(result))
            except Exception as e:
                messagebox.showerror("Error", f"Invalid Input: {e}")
                self.txt_calc.delete(0, END)
        else:
            current_text = self.txt_calc.get()
            self.txt_calc.delete(0, END)
            self.txt_calc.insert(END, current_text + char)


    def showProduct(self):
        try:
            connection = connect()
            if connection is not None:
                ##self.ProductTable=ttk.Treeview(emp_frame , columns=("pid","name","name","unit_price","name","quantity"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
                with connection.cursor() as cursor:
                    cursor.execute("""SELECT
                                        p.pid,
                                        p.name ,
                                        p.description,
                                        c.name,
                                        p.unit_price,
                                        b.name ,
                                        s.quantity,
                                        sup.name,
                                        e.Expiry_date 
                                    FROM
                                        Product p
                                    JOIN
                                        Stock s ON p.pid = s.pid
                                    JOIN
                                        Category c ON p.cat_id = c.cat_id
                                    JOIN
                                        Brand b ON p.brand_id = b.brand_id
                                    JOIN
                                        Expiry e ON s.stock_id = e.stock_id
                                    JOIN
                                        Supplier sup ON e.supplier_id = sup.supplier_id;""")
                    rows = cursor.fetchall()

                    # Clear the Treeview widget
                    self.ProductTable.delete(*self.ProductTable.get_children())
                    
                    # Insert data into the Treeview
                    for row in rows:
                        print("meow1")
                        # Extract values from the row
                        values = (row['pid'], row['name'],  row['name'], row['unit_price'],
                                row['name'], row['quantity'], row['description'],row['name'], row['Expiry_date'])
                        print("meow2")
                        # Insert the tuple of values into the Treeview
                        self.ProductTable.insert('', END, values=values)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()
    
                             
    def get_data_product(self, ev):
        
            # Get the selected item from the Treeview
            selected_item = self.ProductTable.selection()[0]
            # Extract values from the selected item
            row = self.ProductTable.item(selected_item, 'values') 
            self.var_pid.set(row[0])
            self.var_pname.set(row[1])
            
           
            
            self.var_price.set(row[3])
            self.var_stock.set(row[5])


            self.lbl_instock.config(text=f"In Stock [{str(row[5])}]")
  

    def add_update_cart(self):
        ##name, price, quantity
        if self.var_pquantity.get() == "" or self.var_pid.get() == ""or self.var_pquantity.get() < "0":
            messagebox.showerror("Error! Invalid Qty/Product amount")
            # if self.var_pquantity.get() <0:
            #     messagebox.showerror("Neg qauntity")
        elif int(self.var_pquantity.get()) >int( self.var_stock.get()):
            messagebox.showerror("Cant enter more item than avaible in stock")
        else:
            price_cal = float(int(self.var_pquantity.get()) * float(self.var_price.get()))

            cart_data = [
                self.var_pid.get(),      # Product ID
                self.var_pname.get(),    # Product name
                price_cal,               # Calculated price
                self.var_pquantity.get() # Quantity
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
                op = messagebox.askyesno("Already present!\nUpdate?\nPress 0 to Remove!")
                if op == True:
                    if self.var_pquantity.get() == "0":
                        self.cart_list_list.pop(index)
                    else:
                        self.cart_list_list[index][2] = price_cal
                        self.cart_list_list[index][3] = self.var_pquantity.get()
            else:
                self.cart_list_list.append(cart_data)

            self.show_cart()
            self.bill_update()



    def show_cart(self):
        try:
            self.cart_list.delete(*self.cart_list.get_children())

            # Insert data into the Treeview
            for row in self.cart_list_list:
                print("meow1")
                # Extract values from the row
                values = (
                    row[1],  # pname
                    row[2],  # price_cal
                    row[3]   # quantity
                )
                print("meow2")
                # Insert the tuple of values into the Treeview
                self.cart_list.insert('', END, values=values)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
            


    def bill_update(self):
        bill_amt=0
        for row in self.cart_list_list:
            bill_amt = bill_amt+float(row[2])

        self.lbl_bill_amount1.config(text=f'Bill Amount(Rs. )\n[{str(bill_amt)}]')



    def generate_bill(self):

        connection = connect()
        if connection is not None:
                ##self.ProductTable=ttk.Treeview(emp_frame , columns=("pid","name","name","unit_price","name","quantity"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
            with connection.cursor() as cursor:
            # Get customer details
                customer_name = self.txt_name.get()
                customer_contact = self.txt_contact.get()
                cart_items = self.cart_list.get_children()
                
                # Check if customer details and cart items are valid
                if not customer_name or not customer_contact:
                    messagebox.showerror("Error", "Customer details are required")
                    return
                if not cart_items:
                    messagebox.showerror("Error", "Cart is empty")
                    return

                # Get current datetime
                sale_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

                # Database connection
                # db_connection = connect()
                # cursor = db_connection.cursor()

                try:
                    # Insert customer details and get customer_id
                    cursor.execute("INSERT INTO Customer (customer_name, customer_contact) VALUES (%s, %s) RETURNING customer_id", 
                                (customer_name, customer_contact))
                    customer_id = cursor.fetchone()[0]

                    # Insert sale details and get sale_id
                    cursor.execute("INSERT INTO Sales (customer_id, sale_date) VALUES (%s, %s) RETURNING sale_id", 
                                (customer_id, sale_date))
                    sale_id = cursor.fetchone()[0]

                    # Insert each cart item into Sales_Items and update stock
                    for item in cart_items:
                        item_details = self.cart_list.item(item, 'values')
                        product_name = item_details[0]
                        price = float(item_details[1])
                        quantity = int(item_details[2])

                        # Get product id and current stock
                        cursor.execute("""SELECT p.pid, s.quantity FROM Product as p JOIN
                                                Stock s ON p.pid = s.pid WHERE p.name = %s""", (product_name,))
                        product_data = cursor.fetchone()
                        if not product_data:
                            raise Exception(f"Product {product_name} not found in database")
                        product_id, current_stock = product_data

                        # Check if there's enough stock
                        if current_stock < quantity:
                            raise Exception(f"Not enough stock for product {product_name}")

                        # Insert into Sales_Items
                        cursor.execute("INSERT INTO Sales_Items (sale_id, pid, quantity, price) VALUES (%s, %s, %s, %s)",
                                    (sale_id, product_id, quantity, price))

                        # Update stock in Products table
                        cursor.execute("UPDATE Product SET quantity = quantity - %s WHERE product_id = %s", 
                                    (quantity, product_id))

                    # Commit the transaction
                    connection.commit()

                    messagebox.showinfo("Success", "Bill generated successfully")

                    # Clear cart and customer details
                    self.clear_cart()
                    self.txt_name.delete(0, END)
                    self.txt_contact.delete(0, END)

                except Exception as e:
                    connection.rollback()
                    messagebox.showerror("Error", f"Error generating bill: {str(e)}")

                finally:
                    cursor.close()
                    connection.close()

                print("DONE")



if __name__=="__main__":
    root= Tk()
    obj= salesClass(root)
    root.mainloop() 