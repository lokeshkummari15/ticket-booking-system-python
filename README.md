# Ticket Booking System (Python)

A menu-driven console application built in Python to browse shows, book tickets, generate unique Booking IDs, and manage cancellations with persistent CSV storage.

## Features
- **View Available Shows:** Displays show timings, ticket prices, and live remaining seat counts.
- **Book Tickets:** Validates Show ID, customer name, and ticket quantity to prevent invalid entries or overbooking.
- **Unique Booking IDs:** Automatically generates a short unique ID (e.g., `BK4F9A12`) using Python's `uuid` module.
- **Automatic Daily Seat Reset:** Calculates remaining seats dynamically by date, so every show resets to full capacity each new day while keeping past records intact.
- **Booking History & Filters:** View either today's bookings or the complete booking history.
- **Status-Based Cancellations:** Cancels today's bookings by updating status to `Cancelled` (instead of deleting rows) and restores seats automatically.
- **Persistent Storage:** Saves all records in `bookings.csv` automatically.

## Tech Used
- Python 3 (built-in modules: `csv`, `os`, `uuid`, `datetime`)

## How to Run
1. Make sure Python 3 is installed on your computer.
2. Download `ticket_booking.py`.
3. And run the code to get the output.
