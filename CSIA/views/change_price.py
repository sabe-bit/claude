from tkinter import *
from tkinter import messagebox
import csv
import os

COOKIES = ["Chocolate", "Oatmeal", "Sugar"]
SIZES = ["S", "M", "L"]

def _load_cookie_rows(cookie_name):
    """
    Read cookie CSV -> list of dict rows.
    Expected headers: Size, BasePrice, Stock
    """
    filename = f"{cookie_name}.csv"
    if not os.path.exists(filename):
        raise FileNotFoundError(f"{filename} is missing.")
    rows = []
    with open(filename, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows

def _write_cookie_rows(cookie_name, rows):
    filename = f"{cookie_name}.csv"
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["Size", "BasePrice", "Stock"])
        writer.writeheader()
        writer.writerows(rows)

def _get_base_prices(cookie_name):
    """
    Return dict: size -> base_price (float); keeps stock untouched.
    """
    rows = _load_cookie_rows(cookie_name)
    prices = {}
    for r in rows:
        if r.get("Size") in SIZES:
            try:
                prices[r["Size"]] = float(r.get("BasePrice", 0))
            except ValueError:
                prices[r["Size"]] = 0.0
    return prices

def _update_base_prices(cookie_name, new_prices):
    """
    Persist new base prices into CSV, preserving Stock.
    new_prices: dict size->float
    """
    rows = _load_cookie_rows(cookie_name)
    for r in rows:
        sz = r.get("Size")
        if sz in new_prices:
            # Normalize to minimal string; keep stock as is
            r["BasePrice"] = f"{float(new_prices[sz]):.2f}"
    _write_cookie_rows(cookie_name, rows)

def change_price():
    win = Toplevel()
    win.title("Price Configuration")
    win.geometry("700x420")
    win.configure(bg="white")

    Label(win, text="Change Cookie Prices (BasePrice per size)",
          font=("Arial", 16, "bold"), bg="white").pack(pady=12)

    container = Frame(win, bg="white")
    container.pack(fill="both", expand=True, padx=16, pady=8)

    # build grid headers
    hdr = Frame(container, bg="white")
    hdr.grid(row=0, column=0, sticky="w", padx=4, pady=4)
    Label(hdr, text="Cookie", width=14, anchor="w", bg="white", font=("Arial", 11, "bold")).grid(row=0, column=0)
    for j, sz in enumerate(SIZES, start=1):
        Label(hdr, text=f"{sz} (base)", width=12, anchor="center", bg="white", font=("Arial", 11, "bold")).grid(row=0, column=j)

    # entries[(cookie,size)] -> Entry
    entries = {}

    for i, cookie in enumerate(COOKIES, start=1):
        rowf = Frame(container, bg="white")
        rowf.grid(row=i, column=0, sticky="w", padx=4, pady=4)
        Label(rowf, text=cookie, width=14, anchor="w", bg="white", font=("Arial", 11)).grid(row=0, column=0)

        prices = {}
        try:
            prices = _get_base_prices(cookie)
        except Exception as e:
            prices = {sz: 0.0 for sz in SIZES}
            messagebox.showerror("Error", f"Failed to load {cookie}.csv: {e}")

        for j, sz in enumerate(SIZES, start=1):
            var = StringVar(value=f"{prices.get(sz, 0.0):.2f}")
            ent = Entry(rowf, textvariable=var, width=12, justify="center")
            ent.grid(row=0, column=j, padx=3)
            entries[(cookie, sz)] = ent

    def save_all():
        # Validate and collect
        errors = []
        to_save = {cookie: {} for cookie in COOKIES}
        for (cookie, sz), ent in entries.items():
            val = ent.get().strip()
            try:
                num = float(val)
                if num < 0:
                    raise ValueError
                to_save[cookie][sz] = num
            except Exception:
                errors.append(f"{cookie} {sz}: '{val}' is not a valid non-negative number")

        if errors:
            messagebox.showerror("Invalid input", "\n".join(errors))
            return

        # Write per cookie
        try:
            for cookie in COOKIES:
                _update_base_prices(cookie, to_save[cookie])
            messagebox.showinfo("Saved", "Prices updated successfully.")
        except Exception as e:
            messagebox.showerror("Save failed", str(e))

    btns = Frame(win, bg="white")
    btns.pack(pady=10)
    Button(btns, text="Save Prices", command=save_all, bg="#4CAF50", fg="white", width=14, font=("Arial", 11, "bold")).grid(row=0, column=0, padx=6)
    Button(btns, text="Close", command=win.destroy, bg="#f44336", fg="white", width=10, font=("Arial", 11, "bold")).grid(row=0, column=1, padx=6)
