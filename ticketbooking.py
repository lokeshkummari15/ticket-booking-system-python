import csv
import os
import uuid
from datetime import date

CSV_FILE = "bookings.csv"
FIELDNAMES = [
    "booking_id",
    "date",
    "name",
    "show_id",
    "show_name",
    "time",
    "qty",
    "total",
    "status",
]

# Base show details (fresh capacity available every day)
SHOWS = {
    "1": {"name": "Morning Movie Show", "time": "10:00 AM", "price": 150, "capacity": 30},
    "2": {"name": "Matinee Movie Show", "time": "02:00 PM", "price": 200, "capacity": 25},
    "3": {"name": "Evening Stand-Up", "time": "06:30 PM", "price": 350, "capacity": 20},
}


def load_bookings():
    """Load all booking records from the CSV file."""
    if not os.path.exists(CSV_FILE):
        return []

    bookings = []
    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["qty"] = int(row["qty"])
            row["total"] = int(row["total"])
            bookings.append(row)
    return bookings


def save_bookings(bookings):
    """Save all booking records back to the CSV file."""
    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(bookings)


def get_available_seats(show_id, target_date, bookings):
    """Calculate remaining seats for a show on a specific date."""
    booked = sum(
        b["qty"]
        for b in bookings
        if b["show_id"] == show_id
        and b["date"] == target_date
        and b["status"] == "Confirmed"
    )
    return SHOWS[show_id]["capacity"] - booked


def view_shows(bookings, today):
    print(f"\n--- Available Shows for {today} ---")
    print(f"{'ID':<4} {'Show Name':<22} {'Time':<10} {'Price':<8} {'Seats Left'}")
    print("-" * 58)
    for show_id, info in SHOWS.items():
        seats_left = get_available_seats(show_id, today, bookings)
        print(
            f"{show_id:<4} {info['name']:<22} {info['time']:<10} "
            f"₹{info['price']:<7} {seats_left}/{info['capacity']}"
        )
    print()


def book_ticket(bookings, today):
    view_shows(bookings, today)
    show_id = input("Enter Show ID to book: ").strip()

    if show_id not in SHOWS:
        print("Invalid Show ID. Please try again.\n")
        return

    name = input("Enter Passenger/Customer Name: ").strip()
    if not name:
        print("Name cannot be empty.\n")
        return

    try:
        qty = int(input("Enter number of tickets: "))
    except ValueError:
        print("Please enter a valid number.\n")
        return

    if qty <= 0:
        print("Number of tickets must be at least 1.\n")
        return

    seats_left = get_available_seats(show_id, today, bookings)
    if qty > seats_left:
        print(f"Sorry, only {seats_left} seat(s) are available today.\n")
        return

    total_amount = qty * SHOWS[show_id]["price"]
    booking_id = "BK" + str(uuid.uuid4())[:6].upper()

    new_booking = {
        "booking_id": booking_id,
        "date": today,
        "name": name,
        "show_id": show_id,
        "show_name": SHOWS[show_id]["name"],
        "time": SHOWS[show_id]["time"],
        "qty": qty,
        "total": total_amount,
        "status": "Confirmed",
    }

    bookings.append(new_booking)
    save_bookings(bookings)

    print("\nBooking Confirmed!")
    print(f"Booking ID : {booking_id}")
    print(f"Date       : {today}")
    print(f"Name       : {name}")
    print(f"Show       : {SHOWS[show_id]['name']} ({SHOWS[show_id]['time']})")
    print(f"Tickets    : {qty}")
    print(f"Total Paid : ₹{total_amount}\n")


def view_bookings(bookings, today):
    if not bookings:
        print("\nNo bookings found yet.\n")
        return

    print("\n1. View Today's Bookings")
    print("2. View All Bookings (History)")
    filter_choice = input("Choose an option (1-2): ").strip()

    records = [b for b in bookings if b["date"] == today] if filter_choice == "1" else bookings

    if not records:
        print("\nNo bookings found for this selection.\n")
        return

    print("\n--- Bookings ---")
    for b in records:
        print(
            f"[{b['booking_id']}] {b['date']} | {b['name']} | "
            f"{b['show_name']} ({b['time']}) | Qty: {b['qty']} | "
            f"₹{b['total']} | {b['status']}"
        )
    print()


def cancel_booking(bookings, today):
    booking_id = input("\nEnter Booking ID to cancel: ").strip().upper()

    for b in bookings:
        if b["booking_id"] == booking_id:
            if b["status"] == "Cancelled":
                print("This booking is already cancelled.\n")
                return
            if b["date"] != today:
                print("Only today's bookings can be cancelled.\n")
                return

            b["status"] = "Cancelled"
            save_bookings(bookings)
            print(
                f"Booking {booking_id} cancelled. "
                f"{b['qty']} seat(s) restored for {b['show_name']}.\n"
            )
            return

    print("Booking ID not found.\n")


def main():
    bookings = load_bookings()

    while True:
        today = date.today().isoformat()
        print(f"=== Ticket Booking System ({today}) ===")
        print("1. View Available Shows")
        print("2. Book Tickets")
        print("3. View Bookings")
        print("4. Cancel Booking")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            view_shows(bookings, today)
        elif choice == "2":
            book_ticket(bookings, today)
        elif choice == "3":
            view_bookings(bookings, today)
        elif choice == "4":
            cancel_booking(bookings, today)
        elif choice == "5":
            print("Thank you for using the Ticket Booking System!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.\n")


if __name__ == "__main__":
    main()