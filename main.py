# ==========================================================
# ECORIDE - BIKE RENTAL MANAGEMENT SYSTEM
# Modules: Bike Inventory, Customer Management,
# Rental Processing, Data Analytics and File Management
# ==========================================================

import csv
import json
import os
from datetime import datetime

bikes = []
customers = []
bookings = []

BIKE_FILE = "bikes.csv"
CUSTOMER_FILE = "customers.json"
BOOKING_FILE = "bookings.json"


# ---------------- MODULE 1: BIKE INVENTORY ----------------

def add_bike():
    bike_id = input("Enter Bike ID: ").strip()

    if any(b["bike_id"] == bike_id for b in bikes):
        print("Bike ID already exists!")
        return

    model = input("Enter Bike Model: ").strip()
    category = input("Enter Bike Type/Category: ").strip()

    try:
        price = float(input("Enter Rental Price per Hour: "))
        if price <= 0:
            print("Price must be greater than zero!")
            return
    except ValueError:
        print("Please enter a valid price!")
        return

    bikes.append({
        "bike_id": bike_id,
        "model": model,
        "category": category,
        "price": price,
        "availability": "Available"
    })
    print("Bike added successfully!")


def display_bikes():
    if not bikes:
        print("No bikes available.")
        return

    print("\n--- BIKE INVENTORY ---")
    for bike in bikes:
        print(
            "ID:", bike["bike_id"],
            "| Model:", bike["model"],
            "| Category:", bike["category"],
            "| Price/hour: Rs.", bike["price"],
            "| Status:", bike["availability"]
        )


def search_bike():
    search = input("Enter Bike ID or Model: ").strip().lower()
    found = False

    for bike in bikes:
        if (search == bike["bike_id"].lower()
                or search in bike["model"].lower()):
            print(bike)
            found = True

    if not found:
        print("Bike not found!")


def update_bike():
    bike_id = input("Enter Bike ID to update: ").strip()

    for bike in bikes:
        if bike["bike_id"] == bike_id:
            print("1. Update Model")
            print("2. Update Category")
            print("3. Update Rental Price")
            choice = input("Enter choice: ")

            if choice == "1":
                bike["model"] = input("Enter new model: ").strip()
            elif choice == "2":
                bike["category"] = input("Enter new category: ").strip()
            elif choice == "3":
                try:
                    price = float(input("Enter new hourly price: "))
                    if price <= 0:
                        print("Price must be greater than zero!")
                        return
                    bike["price"] = price
                except ValueError:
                    print("Invalid price!")
                    return
            else:
                print("Invalid choice!")
                return

            print("Bike details updated!")
            return

    print("Bike not found!")


def show_unavailable_bikes():
    unavailable = [b for b in bikes if b["availability"] == "Rented"]

    if not unavailable:
        print("No bikes are currently rented.")
        return

    for bike in unavailable:
        print(bike["bike_id"], "-", bike["model"])


def category_availability():
    counts = {}

    for bike in bikes:
        category = bike["category"]
        if category not in counts:
            counts[category] = {"Available": 0, "Rented": 0}
        counts[category][bike["availability"]] += 1

    if not counts:
        print("No bike records available.")
        return

    for category, values in counts.items():
        print(category, "-> Available:", values["Available"],
              "| Rented:", values["Rented"])


def bike_inventory_menu():
    while True:
        print("\n--- BIKE INVENTORY MANAGEMENT ---")
        print("1. Add Bike")
        print("2. Display Bikes")
        print("3. Search Bike")
        print("4. Update Bike")
        print("5. Show Unavailable Bikes")
        print("6. Category-wise Availability")
        print("7. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            add_bike()
        elif choice == "2":
            display_bikes()
        elif choice == "3":
            search_bike()
        elif choice == "4":
            update_bike()
        elif choice == "5":
            show_unavailable_bikes()
        elif choice == "6":
            category_availability()
        elif choice == "7":
            break
        else:
            print("Invalid choice!")


# ---------------- MODULE 2: CUSTOMER MANAGEMENT ----------------

def add_customer():
    customer_id = input("Enter Customer ID: ").strip()

    if any(c["customer_id"] == customer_id for c in customers):
        print("Customer ID already exists!")
        return

    name = input("Enter Customer Name: ").strip()
    phone = input("Enter Phone Number: ").strip()

    customers.append({
        "customer_id": customer_id,
        "name": name,
        "phone": phone
    })
    print("Customer registered successfully!")


def display_customers():
    if not customers:
        print("No customers registered.")
        return

    for customer in customers:
        print(customer)


def search_customer():
    customer_id = input("Enter Customer ID: ").strip()

    for customer in customers:
        if customer["customer_id"] == customer_id:
            print("Customer found:", customer)
            return

    print("Customer not found!")


def customer_menu():
    while True:
        print("\n--- CUSTOMER MANAGEMENT ---")
        print("1. Register Customer")
        print("2. Display Customers")
        print("3. Search Customer")
        print("4. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            add_customer()
        elif choice == "2":
            display_customers()
        elif choice == "3":
            search_customer()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")


# ---------------- MODULE 3: RENTAL PROCESSING ----------------

def check_availability(bike_id):
    for bike in bikes:
        if bike["bike_id"] == bike_id:
            return bike["availability"] == "Available"
    return False


def calculate_charge(hourly_price, duration):
    return hourly_price * duration


def create_booking():
    booking_id = input("Enter Booking ID: ").strip()

    if any(b["booking_id"] == booking_id for b in bookings):
        print("Booking ID already exists!")
        return

    customer_id = input("Enter Customer ID: ").strip()
    bike_id = input("Enter Bike ID: ").strip()

    if not any(c["customer_id"] == customer_id for c in customers):
        print("Customer not found. Register the customer first.")
        return

    if not check_availability(bike_id):
        print("Bike does not exist or is not available!")
        return

    try:
        duration = float(input("Enter Rental Duration in Hours: "))
        if duration <= 0:
            print("Duration must be greater than zero!")
            return
    except ValueError:
        print("Please enter a valid duration!")
        return

    for bike in bikes:
        if bike["bike_id"] == bike_id:
            charge = calculate_charge(bike["price"], duration)

            booking = {
                "booking_id": booking_id,
                "customer_id": customer_id,
                "bike_id": bike_id,
                "start_time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "duration": duration,
                "total_charge": charge,
                "status": "Active"
            }

            bookings.append(booking)
            bike["availability"] = "Rented"

            print("Booking successful!")
            print("Total rental charge: Rs.", charge)
            return


def cancel_booking():
    booking_id = input("Enter Booking ID to cancel: ").strip()

    for booking in bookings:
        if booking["booking_id"] == booking_id:
            if booking["status"] != "Active":
                print("This booking is not active!")
                return

            booking["status"] = "Cancelled"
            release_bike(booking["bike_id"])
            print("Booking cancelled successfully!")
            return

    print("Booking not found!")


def complete_rental():
    booking_id = input("Enter Booking ID to complete: ").strip()

    for booking in bookings:
        if booking["booking_id"] == booking_id:
            if booking["status"] != "Active":
                print("This booking is not active!")
                return

            booking["status"] = "Completed"
            release_bike(booking["bike_id"])
            print("Rental completed successfully!")
            return

    print("Booking not found!")


def release_bike(bike_id):
    # A bike is released only when no other active booking uses it.
    another_active_booking = any(
        b["bike_id"] == bike_id and b["status"] == "Active"
        for b in bookings
    )

    if not another_active_booking:
        for bike in bikes:
            if bike["bike_id"] == bike_id:
                bike["availability"] = "Available"
                break


def display_bookings():
    if not bookings:
        print("No bookings available.")
        return

    for booking in bookings:
        print(booking)


def rental_menu():
    while True:
        print("\n--- RENTAL PROCESSING ---")
        print("1. Create Booking")
        print("2. Cancel Booking")
        print("3. Complete Rental")
        print("4. Display Bookings")
        print("5. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            create_booking()
        elif choice == "2":
            cancel_booking()
        elif choice == "3":
            complete_rental()
        elif choice == "4":
            display_bookings()
        elif choice == "5":
            break
        else:
            print("Invalid choice!")


# ---------------- MODULE 4: DATA ANALYTICS ----------------

def completed_bookings():
    return [b for b in bookings if b["status"] == "Completed"]


def top_three_bikes():
    counts = {}

    for booking in completed_bookings():
        bike_id = booking["bike_id"]
        counts[bike_id] = counts.get(bike_id, 0) + 1

    if not counts:
        print("No completed rentals available.")
        return

    ranked = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    print("\n--- TOP 3 MOST RENTED BIKES ---")

    for bike_id, total in ranked[:3]:
        print("Bike ID:", bike_id, "| Rentals:", total)


def total_revenue():
    revenue = sum(b["total_charge"] for b in completed_bookings())
    print("Total rental revenue: Rs.", revenue)


def popular_category():
    category_counts = {}

    for booking in completed_bookings():
        for bike in bikes:
            if bike["bike_id"] == booking["bike_id"]:
                category = bike["category"]
                category_counts[category] = category_counts.get(category, 0) + 1
                break

    if not category_counts:
        print("No completed rentals available.")
        return

    popular = max(category_counts, key=category_counts.get)
    print("Most popular category:", popular)


def average_duration():
    records = completed_bookings()

    if not records:
        print("No completed rentals available.")
        return

    average = sum(b["duration"] for b in records) / len(records)
    print("Average rental duration:", round(average, 2), "hours")


def frequent_customers():
    counts = {}

    for booking in completed_bookings():
        customer_id = booking["customer_id"]
        counts[customer_id] = counts.get(customer_id, 0) + 1

    if not counts:
        print("No completed rentals available.")
        return

    highest = max(counts.values())
    print("--- MOST FREQUENT CUSTOMER(S) ---")

    for customer_id, total in counts.items():
        if total == highest:
            print("Customer ID:", customer_id, "| Rentals:", total)


def monthly_statistics():
    months = {}

    for booking in completed_bookings():
        month = booking["start_time"][:7]

        if month not in months:
            months[month] = {"rentals": 0, "revenue": 0}

        months[month]["rentals"] += 1
        months[month]["revenue"] += booking["total_charge"]

    if not months:
        print("No completed rentals available.")
        return

    for month, data in sorted(months.items()):
        print(month, "| Rentals:", data["rentals"],
              "| Revenue: Rs.", data["revenue"])


def analytics_menu():
    while True:
        print("\n--- DATA ANALYTICS ---")
        print("1. Top 3 Most Rented Bikes")
        print("2. Total Rental Revenue")
        print("3. Most Popular Bike Category")
        print("4. Average Rental Duration")
        print("5. Frequent Customers")
        print("6. Monthly Statistics")
        print("7. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            top_three_bikes()
        elif choice == "2":
            total_revenue()
        elif choice == "3":
            popular_category()
        elif choice == "4":
            average_duration()
        elif choice == "5":
            frequent_customers()
        elif choice == "6":
            monthly_statistics()
        elif choice == "7":
            break
        else:
            print("Invalid choice!")


# ---------------- DATA MANAGEMENT: CSV AND JSON ----------------

def save_all_data():
    # Save bike inventory in CSV format.
    with open(BIKE_FILE, "w", newline="", encoding="utf-8") as file:
        fields = ["bike_id", "model", "category", "price", "availability"]
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(bikes)

    # Save customers and bookings in JSON format.
    with open(CUSTOMER_FILE, "w", encoding="utf-8") as file:
        json.dump(customers, file, indent=4)

    with open(BOOKING_FILE, "w", encoding="utf-8") as file:
        json.dump(bookings, file, indent=4)

    print("All records saved successfully!")


def load_data():
    global bikes, customers, bookings

    if os.path.exists(BIKE_FILE):
        with open(BIKE_FILE, "r", newline="", encoding="utf-8") as file:
            bikes = []
            for row in csv.DictReader(file):
                row["price"] = float(row["price"])
                bikes.append(row)

    if os.path.exists(CUSTOMER_FILE):
        with open(CUSTOMER_FILE, "r", encoding="utf-8") as file:
            customers = json.load(file)

    if os.path.exists(BOOKING_FILE):
        with open(BOOKING_FILE, "r", encoding="utf-8") as file:
            bookings = json.load(file)

    # Rebuild bike availability from active bookings after loading.
    active_bike_ids = {
        b["bike_id"] for b in bookings if b["status"] == "Active"
    }

    for bike in bikes:
        bike["availability"] = (
            "Rented" if bike["bike_id"] in active_bike_ids else "Available"
        )

    print("Saved records loaded successfully!")


# ---------------- MAIN MENU ----------------

def main():
    load_data()

    while True:
        print("\n====================================")
        print("       ECORIDE BIKE RENTAL SYSTEM")
        print("====================================")
        print("1. Bike Inventory Management")
        print("2. Customer Management")
        print("3. Rental Processing")
        print("4. Data Analytics")
        print("5. Display All Bookings")
        print("6. Save All Records")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            bike_inventory_menu()
        elif choice == "2":
            customer_menu()
        elif choice == "3":
            rental_menu()
        elif choice == "4":
            analytics_menu()
        elif choice == "5":
            display_bookings()
        elif choice == "6":
            save_all_data()
        elif choice == "7":
            save_all_data()
            print("Thank you for using EcoRide!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
