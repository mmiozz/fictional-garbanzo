from tkinter import *
import sqlite3

window = Tk()
window.geometry("1920x1080")
window.title("Simple Flight Reservation")

icon = PhotoImage(file='7893979.png')
window.iconphoto(True, icon)

window.config(background="white")

def init_db():
    conn = sqlite3.connect("flights.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reservations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        flight_number TEXT NOT NULL,
        departure TEXT NOT NULL,
        destination TEXT NOT NULL,
        date TEXT NOT NULL,
        seat_number TEXT
    )
    """)
    conn.commit()
    conn.close()

init_db()  # <-- call this before MainApp


from tkinter import *
import sqlite3

# ----------------- Initialize Database -----------------
def init_db():
    conn = sqlite3.connect("flights.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            flight_number TEXT NOT NULL,
            departure TEXT NOT NULL,
            destination TEXT NOT NULL,
            date TEXT NOT NULL,
            seat_number TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ----------------- Main Window -----------------
window = Tk()
window.geometry("800x600")
window.title("Simple Flight Reservation")
window.config(background="white")

# ----------------- Pages -----------------
class HomePage(Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="white")
        Label(self, text="🏠 Home Page", font=("Arial", 24, "bold"), bg="white").pack(pady=50)
        Button(self, text="Go to Reservation Page", font=("Arial", 16),
               command=lambda: controller.show_frame(ReservationPage)).pack(pady=20)

class ReservationPage(Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="white")
        Label(self, text="✈️ Reservation Page", font=("Arial", 24, "bold"), bg="white").pack(pady=10)

        # ----------------- Form Fields -----------------
        self.name_var = StringVar()
        self.flight_var = StringVar()
        self.departure_var = StringVar()
        self.destination_var = StringVar()
        self.date_var = StringVar()
        self.seat_var = StringVar()

        # Labels + Entries
        Label(self, text="Passenger Name:", bg="white").pack()
        Entry(self, textvariable=self.name_var).pack()

        Label(self, text="Flight Number:", bg="white").pack()
        Entry(self, textvariable=self.flight_var).pack()

        Label(self, text="Departure:", bg="white").pack()
        Entry(self, textvariable=self.departure_var).pack()

        Label(self, text="Destination:", bg="white").pack()
        Entry(self, textvariable=self.destination_var).pack()

        Label(self, text="Date (YYYY-MM-DD):", bg="white").pack()
        Entry(self, textvariable=self.date_var).pack()

        Label(self, text="Seat Number:", bg="white").pack()
        Entry(self, textvariable=self.seat_var).pack()

        # ----------------- Buttons -----------------
        Button(self, text="📑 Book Reservation", width=25, command=self.book_reservation).pack(pady=5)
        Button(self, text="✏️ Update Reservation", width=25, command=self.update_reservation).pack(pady=5)
        Button(self, text="🗑️ Delete Reservation", width=25, command=self.delete_reservation).pack(pady=5)
        Button(self, text="⬅ Back to Home", width=25, command=lambda: controller.show_frame(HomePage)).pack(pady=20)

    # ----------------- Database Functions -----------------
    def book_reservation(self):
        conn = sqlite3.connect("flights.db")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            self.name_var.get(),
            self.flight_var.get(),
            self.departure_var.get(),
            self.destination_var.get(),
            self.date_var.get(),
            self.seat_var.get()
        ))
        conn.commit()
        conn.close()
        print("Reservation booked successfully ✅")
        self.clear_fields()

    def update_reservation(self):
        conn = sqlite3.connect("flights.db")
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE reservations
            SET departure=?, destination=?, date=?, seat_number=?
            WHERE name=? AND flight_number=?
        """, (
            self.departure_var.get(),
            self.destination_var.get(),
            self.date_var.get(),
            self.seat_var.get(),
            self.name_var.get(),
            self.flight_var.get()
        ))
        conn.commit()
        conn.close()
        print("Reservation updated ✅")
        self.clear_fields()

    def delete_reservation(self):
        conn = sqlite3.connect("flights.db")
        cursor = conn.cursor()
        cursor.execute("""
            DELETE FROM reservations
            WHERE name=? AND flight_number=?
        """, (
            self.name_var.get(),
            self.flight_var.get()
        ))
        conn.commit()
        conn.close()
        print("Reservation deleted ✅")
        self.clear_fields()

    # ----------------- Helper Function -----------------
    def clear_fields(self):
        self.name_var.set("")
        self.flight_var.set("")
        self.departure_var.set("")
        self.destination_var.set("")
        self.date_var.set("")
        self.seat_var.set("")

# ----------------- Main App Controller -----------------
class MainApp:
    def __init__(self, window):
        self.window = window
        container = Frame(window, bg="white")
        container.pack(fill="both", expand=True)

        self.frames = {}
        for F in (HomePage, ReservationPage):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(HomePage)

    def show_frame(self, page):
        frame = self.frames[page]
        frame.tkraise()

# ----------------- Run App -----------------
app = MainApp(window)
window.mainloop()
