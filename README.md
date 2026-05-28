# Superstore Management System (Inventory Management System)

A Python-based desktop application for managing a superstore's inventory, billing, employees, and suppliers. The application provides an easy-to-use graphical user interface (GUI) built with **Tkinter** and uses a relational database for data persistence.

## Features
- **Dashboard:** An overview of total employees, suppliers, categories, products, and sales.
- **Employee Management:** Add, update, delete, and view employee records.
- **Supplier Management:** Manage supplier details and track supply sources.
- **Category Management:** Organize products into different categories.
- **Product Management:** Keep track of inventory, prices, and stock levels.
- **Sales & Billing:** Generate bills, manage sales records, and process transactions.
- **Authentication:** Secure login and logout system for administrators and employees.

## Technologies Used
- **Python 3**
- **Tkinter:** For building the graphical user interface.
- **Database:** Relational database integration (e.g., MySQL/SQLite) using standard Python connectors (`pymysql`).

## Prerequisites
- Python 3.x
- Required Python libraries:
  ```bash
  pip install pymysql
  ```
  *(Make sure to install any other dependencies mentioned in your specific environment)*

## How to Run
1. Navigate to the `database superStore python` directory.
2. Run the `login.py` file to start the application and access the login screen:
   ```bash
   python login.py
   ```
3. Alternatively, you can directly launch the dashboard (if testing):
   ```bash
   python dashboard.py
   ```

## Project Structure
- `login.py` - Application entry point and authentication logic.
- `dashboard.py` - Main dashboard UI and navigation.
- `employee.py` - Employee management module.
- `supplier.py` - Supplier management module.
- `categories.py` - Product categories management module.
- `products.py` - Product inventory module.
- `sales.py` & `billingarea.py` - Sales and billing modules.
- `connectDb.py` / `create_db.py` - Database connection and initialization.

---
*Happy Shopping and Managing!*
