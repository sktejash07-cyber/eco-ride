# 🚲 EcoRide - Bike Rental Management System

## Project Description
EcoRide is a Python-based Bike Rental Management System. It manages bike inventory, customer details, bookings, rental charges, and rental analytics through a menu-driven program.

## Project Objectives
- Manage bike inventory and availability.
- Register and search customer records.
- Create, cancel, and complete bike rentals.
- Calculate rental charges automatically.
- Analyse rental history and revenue.
- Save and load records using CSV and JSON files.

## Project Modules

### 1. Bike Inventory Management
- Add and display bikes.
- Search bikes by ID or model.
- Update bike details.
- Show rented bikes.
- View category-wise availability.

### 2. Customer Management
- Register customers.
- Display customer records.
- Search customers by Customer ID.

### 3. Rental Processing
- Check whether a bike is available.
- Verify that the customer exists.
- Create a booking with a booking ID and start time.
- Calculate rental charges.
- Cancel active bookings.
- Complete rentals and update bike availability.

**Rental charge formula:**

Rental Charge = Hourly Rental Price × Rental Duration

### 4. Data Analytics
- Find the top three most rented bikes.
- Calculate total revenue from completed rentals.
- Identify the most popular bike category.
- Calculate average rental duration.
- Identify the most frequent customer(s).
- Generate monthly rental and revenue statistics.

## Technologies and Python Concepts
- Python 3
- Functions
- Lists and dictionaries
- Loops and conditional statements
- List comprehensions
- CSV file handling
- JSON file handling
- Date and time handling

## Project Files
- `main.py` - Complete application source code.
- `bikes.csv` - Bike inventory records (created automatically).
- `customers.json` - Customer records (created automatically).
- `bookings.json` - Rental transaction records (created automatically).

The CSV and JSON data files are generated when the program saves records. They do not need to be created manually.

## How to Run
1. Install Python 3.
2. Clone or download this repository.
3. Open the project folder in VS Code or a terminal.
4. Run:

   `python main.py`

5. Choose an option from the menu.

## Data Storage
- Bike inventory is stored in CSV format.
- Customer information is stored in JSON format.
- Rental bookings are stored in JSON format.
- Previously saved records are loaded when the application starts.
- Records are saved when the user chooses Save or Exit.

## Team Contributions
The project is divided into four areas:
1. Bike Inventory Management
2. Customer Management
3. Rental Processing
4. Data Analytics and Data Management

All modules use shared bike, customer, and booking records.

## Notes and Limitations
This is an educational, beginner-level rental management project. A bike is marked as rented while an active booking exists. It does not implement advance reservations or detailed date-and-time overlap checking. The rental charge is based on the entered duration and hourly rate.

## Conclusion
EcoRide demonstrates how Python can be used to build a simple integrated rental management system combining inventory, customers, rental processing, analytics, and file handling.
