from tkinter import *
from tkinter import messagebox
import csv
import os
import smtplib
from email.mime.text import MIMEText
from views.optional_survey import open_survey
from services.email_service import send_low_stock_email
from config import cookie_csv_path, data_path,MULTIPLIERS
ADMIN_EMAIL = "co.sabe2310@gmail.com"
SENDER_EMAIL = "co.sabe2310@gmail.com"
SENDER_PASSWORD = "jrpz stty oycg vpss"  # Use app password here


def purchase_screen():
    class Cookies:
        def __init__(self, name, size):
            self.name = name
            self.size = size
            self.base_price, self.current_stocks = self.load_from_csv()

        def load_from_csv(self):
            filename = cookie_csv_path(self.name)
            if not os.path.exists(filename):
                raise FileNotFoundError(f"{filename} is missing.")
            with open(filename, newline='') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if row['Size'] == self.size:
                        return float(row['BasePrice']), int(row['Stock'])
            raise ValueError(f"Size {self.size} not found in {filename}")

        def update_csv(self):
            filename = cookie_csv_path(self.name)
            rows = []
            with open(filename, newline='') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if row['Size'] == self.size:
                        row['Stock'] = str(self.current_stocks)
                    rows.append(row)
            with open(filename, 'w', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=['Size', 'BasePrice', 'Stock'])
                writer.writeheader()
                writer.writerows(rows)

        def stock_now(self):
            return self.current_stocks

    class Oatmeal(Cookies):
        def price_setting(self):
            # Use centralised multipliers from config.py
            return self.base_price * MULTIPLIERS[self.name].get(self.size, 1.0)
        def make_purchase(self, quantity, price):
            if quantity > self.current_stocks:
                return f"Only {self.current_stocks} units available."
            self.current_stocks -= quantity
            self.update_csv()
            cost = quantity * price
            # Send low stock alert if stock falls below 5
            if self.current_stocks < 5:
                send_low_stock_email(self.name, self.size, self.current_stocks)
            with open(data_path("stats.csv"), "a", newline='') as file:
                writer = csv.writer(file)
                writer.writerow([self.name, self.size, quantity])
            open_survey()
            return f"You purchased {quantity} {self.name} ({self.size}) for ${cost:.2f}"


    class Chocolate(Cookies):
        def price_setting(self):
            return self.base_price * MULTIPLIERS[self.name].get(self.size, 1.0)
        def make_purchase(self, quantity, price):
            if quantity > self.current_stocks:
                return f"Only {self.current_stocks} units available."
            self.current_stocks -= quantity
            self.update_csv()
            cost = quantity * price
            # Send low stock alert if stock falls below 5
            if self.current_stocks < 5:
                send_low_stock_email(self.name, self.size, self.current_stocks)
            with open(data_path("stats.csv"), "a", newline='') as file:  #repeated code do smt about it later
                writer =csv.writer(file)
                writer.writerow([self.name, self.size, quantity])
            open_survey()
            return f"You purchased {quantity} {self.name} ({self.size}) for ${cost:.2f}"

    class Sugar(Cookies):
        def price_setting(self):
            return self.base_price * MULTIPLIERS[self.name].get(self.size, 1.0)

        def make_purchase(self, quantity, price):
            if quantity > self.current_stocks:
                return f"Only {self.current_stocks} units available."
            self.current_stocks -= quantity
            self.update_csv()
            cost = quantity * price
            # Send low stock alert if stock falls below 5
            with open(data_path("stats.csv"), "a", newline='') as file:  #repeated code do smt about it later
                writer =csv.writer(file)
                writer.writerow([self.name, self.size, quantity])
            if self.current_stocks < 5:
                send_low_stock_email(self.name, self.size, self.current_stocks)
            open_survey()

            return f"You purchased {quantity} {self.name} ({self.size}) for ${cost:.2f}"

    # Initialize cookie instances
    cookies = {
        "Oatmeal": {
            "S": Oatmeal("Oatmeal", "S"),
            "M": Oatmeal("Oatmeal", "M"),
            "L": Oatmeal("Oatmeal", "L"),
        },
        "Chocolate": {
            "S": Chocolate("Chocolate", "S"),
            "M": Chocolate("Chocolate", "M"),
            "L": Chocolate("Chocolate", "L"),
        },
        "Sugar": {
            "S": Sugar("Sugar", "S"),
            "M": Sugar("Sugar", "M"),
            "L": Sugar("Sugar", "L"),
        },
    }

    def user_window():
        def update_stock_display():
            cookie_type = cookie_type_var.get()
            cookie_size = cookie_size_var.get()
            if cookie_type and cookie_size:
                stock = cookies[cookie_type][cookie_size].stock_now()
                stock_label.config(text=f"Current Stock: {stock}")
            else:
                stock_label.config(text="Current Stock: N/A")

        def show_price():
            cookie_type = cookie_type_var.get()
            cookie_size = cookie_size_var.get()
            if cookie_type and cookie_size:
                price = cookies[cookie_type][cookie_size].price_setting()
                result_label.config(text=f"Price: ${price:.2f}")
            else:
                result_label.config(text="Please select a cookie type and size.")

        def make_purchase():
            cookie_type = cookie_type_var.get()
            cookie_size = cookie_size_var.get()
            if cookie_type and cookie_size:
                try:
                    quantity = int(entry_quantity.get())
                    if quantity <= 0:
                        raise ValueError
                    selected_cookie = cookies[cookie_type][cookie_size]
                    price = selected_cookie.price_setting()
                    message = selected_cookie.make_purchase(quantity, price)
                    result_label.config(text=message)
                    update_stock_display()
                except ValueError:
                    result_label.config(text="Please enter a valid quantity.")
            else:
                result_label.config(text="Please select a cookie type and size.")

        root = Tk()
        root.title("Cookie Purchase System")
        root.geometry("500x400")
        root.configure(bg="#FFFFED")

        Label(root, text="Cookie Purchase System", font=("Arial", 18, "bold"),
              bg="#FFFFED", fg="#333").pack(pady=10)

        frame_type = Frame(root, bg="#FFFFED")
        frame_type.pack(pady=10)
        Label(frame_type, text="Select Cookie Type:", font=("Arial", 12), bg="#FFFFED").grid(row=0, column=0, padx=5)
        cookie_type_var = StringVar(value="")
        OptionMenu(frame_type, cookie_type_var, *cookies.keys(),
                   command=lambda _: update_stock_display()).grid(row=0, column=1, padx=5)

        frame_size = Frame(root, bg="#FFFFED")
        frame_size.pack(pady=10)
        Label(frame_size, text="Select Cookie Size:", font=("Arial", 12), bg="#FFFFED").grid(row=0, column=0, padx=5)
        cookie_size_var = StringVar(value="")
        OptionMenu(frame_size, cookie_size_var, "S", "M", "L",
                   command=lambda _: update_stock_display()).grid(row=0, column=1, padx=5)

        frame_quantity = Frame(root, bg="#FFFFED")
        frame_quantity.pack(pady=10)
        Label(frame_quantity, text="Enter Quantity:", font=("Arial", 12), bg="#FFFFED").grid(row=0, column=0, padx=5)
        entry_quantity = Entry(frame_quantity, width=10)
        entry_quantity.grid(row=0, column=1, padx=5)

        stock_label = Label(root, text="Current Stock: N/A", font=("Arial", 12), bg="#FFFFED", fg="#555")
        stock_label.pack(pady=5)

        frame_actions = Frame(root, bg="#FFFFED")
        frame_actions.pack(pady=10)
        Button(frame_actions, text="Show Price", command=show_price, bg="#4CAF50", fg="white",
               font=("Arial", 12), width=12).grid(row=0, column=0, padx=5)
        Button(frame_actions, text="Purchase", command=make_purchase, bg="#2196F3", fg="white",
               font=("Arial", 12), width=12).grid(row=0, column=1, padx=5)

        result_label = Label(root, text="", font=("Arial", 12), bg="#FFFFED", fg="#555")
        result_label.pack(pady=10)

        root.mainloop()

    user_window()
