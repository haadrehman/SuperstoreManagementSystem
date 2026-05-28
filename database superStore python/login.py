import tkinter as tk
from tkinter import messagebox
import os
import sys
from connectDb import connect

class Login:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        
        # Initialize variables
        self.logeid = tk.StringVar()
        self.var_pass = tk.StringVar()
        
        # Create and place the components in the window
        label_title = tk.Label(self.root, text="Login", font=("Times New Roman", 20))
        label_title.pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        label_employee_id = tk.Label(frame, text="Employee ID")
        label_employee_id.grid(row=0, column=0, pady=5)

        self.entry_employee_id = tk.Entry(frame, textvariable=self.logeid)
        self.entry_employee_id.grid(row=0, column=1, pady=5)

        label_password = tk.Label(frame, text="Password")
        label_password.grid(row=1, column=0, pady=5)

        self.entry_password = tk.Entry(frame, show='*', textvariable=self.var_pass)
        self.entry_password.grid(row=1, column=1, pady=5)

        button_login = tk.Button(self.root, text="Log In", command=self.login)
        button_login.pack(pady=20)

    def login(self):
        try:
            connection = connect()
            if connection is not None:
                with connection.cursor() as cursor:
                    if self.logeid.get() == "" or self.var_pass.get() == "":
                        messagebox.showerror("Error", "All fields are required", parent=self.root)
                    else:
                        cursor.execute(
                            "SELECT u.utype FROM usertype as u JOIN employee as e ON u.eid=e.eid WHERE e.eid=%s AND e.pass=%s",
                            (self.logeid.get(), self.var_pass.get())
                        )
                        user = cursor.fetchone()
                        print("Fetched user:", user)
                        if user is None:
                            messagebox.showerror("Error", "Invalid Credentials", parent=self.root)
                        else:
                            # Handle both tuple and dict cursor results
                            user_type = user['utype'] if isinstance(user, dict) else user[0]
                            print(f"User type: {user_type}")  # Debug print
                            
                            # Get current directory path
                            current_dir = os.path.dirname(os.path.abspath(__file__))
                            dashboard_path = os.path.join(current_dir, "dashboard.py")
                            billingarea_path = os.path.join(current_dir, "billingarea.py")
                            
                            print(f"Dashboard path: {dashboard_path}")  # Debug print
                            print(f"Billing area path: {billingarea_path}")  # Debug print
                            
                            self.root.destroy()
                            
                            # Use os.system instead of subprocess
                            if user_type == "Admin":
                                print("Launching dashboard...")  # Debug print
                                os.system(f'"{sys.executable}" "{dashboard_path}" "{self.logeid.get()}"')
                            elif user_type == "Employee":
                                print("Launching billing area...")  # Debug print
                                os.system(f'"{sys.executable}" "{billingarea_path}" "{self.logeid.get()}"')
                            else:
                                print(f"Unknown user type: {user_type}")  # Debug print
                                messagebox.showerror("Error", "Invalid user type", parent=self.root)
        except Exception as ex:
            print(f"Login error: {ex}")  # Debug print
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            if connection:
                connection.close()

# Run the main event loop
if __name__ == "__main__":
    root = tk.Tk()
    app = Login(root)
    root.mainloop()
