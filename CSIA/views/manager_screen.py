from tkinter import *
import csv
from tkinter import messagebox
from views.change_price import change_price
from views.revenue_screen import show_revenue_window
from views.chart import show_sales_pie
from config import data_path, cookie_csv_path, MULTIPLIERS

def manager_initial():
    def load_revenue():
        revenue = {"Chocolate": 0, "Sugar": 0, "Oatmeal": 0}
        try:
            with open("stats.csv", newline='') as file:
                reader = csv.reader(file)
                for row in reader:
                    cookie, size, qty = row
                    qty = int(qty)
                    price = get_price(cookie, size)
                    revenue[cookie] += price * qty
        except FileNotFoundError:
            messagebox.showerror("Error", "stats.csv not found.")
        return revenue

    def get_price(cookie, size):
        """
        Reads base price from the cookie's CSV and applies size multipliers from config.
        """
        try:
            with open(cookie_csv_path(cookie), newline="") as f:
                for row in csv.DictReader(f):
                    if row["Size"] == size:
                        base = float(row["BasePrice"])
                        # Use centralised multipliers from config.py
                        return base * MULTIPLIERS[cookie].get(size, 1.0)
        except Exception:
            return 0

    def load_base_prices():
        prices = {}
        for cookie in ["Chocolate", "Sugar", "Oatmeal"]:
            try:
                with open(f"{cookie}.csv", newline='') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        if row["Size"] == "S":
                            prices[cookie] = float(row["BasePrice"])
                            break
            except:
                prices[cookie] = 0
        return prices


    def show_manager_screen():
        revenue = load_revenue()
        prices = load_base_prices()

        root = Toplevel()
        root.title("Manager Screen")
        root.geometry("700x400")
        root.configure(bg="white")

        Label(root, text="Welcome to the manager screen", font=("Arial", 18, "bold"), bg="white").pack(pady=20)

        frame = Frame(root, bg="white")
        frame.pack(expand=True, fill="both", padx=40)

        left = Frame(frame, bg="white")
        left.pack(side=LEFT, expand=True, fill="both", padx=20)

        right = Frame(frame, bg="white")
        right.pack(side=RIGHT, expand=True, fill="both", padx=20)

        Label(left, text="View revenue in detail", font=("Arial", 14, "bold"), bg="white").pack(pady=10)
        Button(left, text="📊", font=("Arial", 14), width=6,command=show_revenue_window).pack(pady=5)

        Label(left, text="Revenue over view", font=("Arial", 12, "bold"), bg="white").pack(pady=5)
        for k, v in revenue.items():
            Label(left, text=f"• {k} cookie: ${v:.2f}", font=("Arial", 12), bg="white").pack(anchor="w", padx=30)

        Button(left, text="📈 Pie Chart (Units)", font=("Arial", 12),
               command=lambda: show_sales_pie(master=None, metric="units")).pack(pady=5)

        Button(left, text="💰 Pie Chart (Revenue)", font=("Arial", 12),
               command=lambda: show_sales_pie(master=None, metric="revenue")).pack(pady=5)

        Label(right, text="Change price setting", font=("Arial", 14, "bold"), bg="white").pack(pady=10)
        Button(right, text="🛠️", font=("Arial", 14), width=6,command=change_price).pack(pady=5)#open price configure setting

        Label(right, text="Current price:", font=("Arial", 12, "bold"), bg="white").pack(pady=5)
        for k, v in prices.items():
            Label(right, text=f"• {k.lower()} cookie (base): ${v:.2f}", font=("Arial", 12), bg="white").pack(anchor="w", padx=30)

        root.mainloop()
    show_manager_screen()



