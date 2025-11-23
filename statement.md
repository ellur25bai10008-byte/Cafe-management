Small-scale restaurants and cafes often struggle with manual record-keeping methods, such as using pen and paper for menus and order taking. These manual processes lead to several issues:

Calculation Errors: Manually tallying bills often results in mathematical mistakes, leading to revenue loss or customer dissatisfaction.

Inefficiency: Searching for item prices or checking past orders in physical logbooks is time-consuming.

Lack of Insights: It is difficult to manually aggregate daily sales data to understand business performance.

Menu Rigidity: Updating physical menus (prices or descriptions) is difficult and often messy.

This project aims to solve these issues by digitizing the management process through a centralized Console-Based Restaurant Management System.


Scope of the Project
The scope of this project defines the boundaries of the software's capabilities based on the current codebase:


In-Scope:

Menu Administration: Complete control over the menu database (Add, Edit, Search, Delete items).

Order Processing: Real-time bill calculation and order entry for customers.

Sales Aggregation: Automatic tracking of total revenue and order counts grouped by date.

Data Visualization: Displaying data in organized, readable tables using Pandas.

Console Interface: A text-based interaction model suitable for desktop terminals.


Out-of-Scope:

Graphical User Interface (GUI).

Online ordering or payment gateway integration.

Ingredient-level inventory management.

Permanent database storage (currently operates on runtime memory).


Target Users
This system is designed for the following users:

Restaurant Managers/Owners:

To manage the catalog of food items, update prices based on demand, and view daily sales performance to make business decisions.

Cashiers/Billing Staff:

To quickly input customer orders, generate accurate bill totals instantly, and record customer details without manual math.


Data Entry Operators:

To maintain the accuracy of the digital records by modifying or deleting obsolete entries.

High-Level Features
1. Dynamic Menu Management (CRUD) The system allows for complete Create, Read, Update, and Delete operations on the menu. Users can define categories, set prices, and write descriptions. It includes duplicate ID detection to ensure data integrity.

2. Automated Billing & Order Entry The core feature is the ordering system where items are added by ID. The system:

Validates that the item exists.

Automatically sums the prices to update the Current Bill.

Links the specific order to a customer name and timestamp.

3. Sales Analytics The system maintains a Sales dictionary that acts as a ledger. When an order is finalized, the bill amount is automatically added to that specific date's total revenue, providing an instant snapshot of the day's earnings.

4. Advanced Search Capabilities Users are not limited to searching by ID. The system implements specific logic to search by:

Menu: Name, Category, or Price.

Orders: Customer Name or Date.

Sales: Specific Date.

5. Robust Error Handling The application is built to be crash-resistant. It uses try-except blocks throughout the input cycles to handle ValueError (e.g., entering text when a number is expected), ensuring the program continues running smoothly even if the user makes a typo.