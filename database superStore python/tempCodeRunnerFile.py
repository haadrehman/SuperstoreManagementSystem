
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