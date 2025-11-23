Restaurant Management System

Overview of the Project
This project is a Command Line Interface (CLI) Restaurant Management System built using Python. It is designed to help small restaurant owners or managers streamline their day-to-day operations. The system utilizes an in-memory database (dictionaries) to manage three core operational areas: Menu Management, Order Processing, and Sales Tracking.

Key features include a user-friendly text interface and data visualization using the Pandas library to render clean, formatted tables.


Features
1. Menu Management
Add Items: Input new dishes with ID, Name, Category, Price, and Description.

Display Menu: View the complete menu in a formatted grid table.

Search: Find items by Name, Category, or Price.

Modify: Update existing item details (e.g., change price or fix a typo in the name).

Delete: Remove discontinued items from the menu.


2. Order Processing
Place Order: create a new order using a unique Order ID. The system calculates the bill automatically as items are added.

Customer Details: Captures customer name, date, and time for every order.

Validation: Checks if items exist before adding them to the bill.


3. Sales Reporting
Daily Sales: Tracks total revenue and total orders count per date.

Search: Retrieve sales records for specific dates.


4. Data Presentation
Tabular View: Uses Pandas to display lists (Menu, Orders, Sales) in a clean Markdown grid format.

Error Handling: Includes try-except blocks to handle invalid inputs (e.g., entering text where a number is required) without crashing the program.

Technologies/Tools Used
Programming Language: Python 3.13

Data Manipulation: Pandas Library (pandas)

Data Formatting: Tabulate (Required dependency for Pandas Markdown export)

Interface: Standard Console/Terminal I/O


Steps to Install & Run the Project
Prerequisites
Ensure you have Python installed on your system. You will also need to install the external libraries used for data formatting.


Installation
Copy the code: Save the provided Python script into a file named Cafemanagement.py.

Install Dependencies: Open your terminal or command prompt and run the following command to install Pandas and Tabulate:

Bash

pip install pandas tabulate
Running the Application
Navigate to the folder where you saved the file.


Run the script:

Bash
python Cafemanagement.py


Instructions for Testing
To verify that the system works correctly, follow this testing workflow:

Populate the Menu:

Select Option 1 (Access Menu) -> Option 1 (Add Menu).

Add 2-3 items (e.g., ID: 101, Name: Burger, Price: 5.99).

Check: Go to Display menu to see if they appear in the table.


Place an Order:

Go back to the main menu and select Option 2 (Take an order).

Select Place an order. Enter a unique Order ID (e.g., 500).

Enter the Item IDs you added in step 1.

Type 'N' to finish ordering and enter Customer Name, Date (dd/mm/yyyy), and Time.


Check Sales:

Go to the main menu and select Option 3 (Sales).

Select Display all sales.

Check: Verify that the bill amount from your order is reflected in the sales for that date.


Modify Data:

Go to Menu or Order settings and try the Modify option to change a price or a customer name.

Verify the change using the Display option.


