# views/revenue_screen.py
# Displays a sortable table of revenue broken down by cookie type and size

from tkinter import *
from tkinter import ttk, messagebox
import csv, os
from config import data_path, cookie_csv_path, MULTIPLIERS

# --- Price Logic --------------------------------------------

def get_price(cookie: str, size: str) -> float:
    """
    Reads base price from the cookie's CSV and applies size multipliers from config.
    Returns the final price for a given cookie and size.
    """
    try:
        with open(cookie_csv_path(cookie), newline="") as f:
            for row in csv.DictReader(f):
                if row.get("Size") == size:
                    base = float(row.get("BasePrice", 0) or 0)
                    # Use centralised multipliers from config.py
                    return base * MULTIPLIERS[cookie].get(size, 1.0)
    except Exception:
        pass
    return 0.0


# --- Data Loading -------------------------------------------

def _load_rows_from_stats():
    """
    Reads stats.csv and aggregates units sold per (cookie, size).
    Returns a list of (Cookie, Size, Units, Price, Revenue) tuples
    and the grand total revenue.
    """
    if not os.path.exists(data_path("stats.csv")):
        messagebox.showerror("Error", "stats.csv not found.")
        return [], 0.0

    # Aggregate units sold per (cookie, size) combination
    sales = {}
    with open(data_path("stats.csv"), newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue
            cookie, size, qty = row
            qty = int(qty)
            sales[(cookie, size)] = sales.get((cookie, size), 0) + qty

    # Build result rows with price and revenue calculations
    rows = []
    total = 0.0
    for (cookie, size), units in sales.items():
        price = get_price(cookie, size)
        revenue = round(units * price, 2)
        total += revenue
        rows.append((cookie, size, units, round(price, 2), revenue))

    return rows, total


# --- Main UI Entry ------------------------------------------

def show_revenue_window(master=None):
    """
    Opens a Toplevel window with a sortable table of revenue by cookie and size.
    Call this from the Manager screen.
    """
    rows, grand_total = _load_rows_from_stats()

    win = Toplevel(master)
    win.title("Revenue Analysis")
    win.geometry("720x480")
    win.configure(bg="white")

    Label(win, text="Revenue Analysis", font=("Arial", 18, "bold"), bg="white").pack(pady=(12, 4))
    Label(win, text="Sorted table of revenue by cookie and size", bg="white", fg="#444").pack(pady=(0, 8))

    controls = Frame(win, bg="white")
    controls.pack(fill="x", padx=12, pady=6)

    table_frame = Frame(win)
    table_frame.pack(fill="both", expand=True, padx=12, pady=6)

    columns = ("Cookie", "Size", "Units", "Price", "Revenue")
    tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=120)
    tree.pack(fill="both", expand=True)

    sort_state = {"col": "Revenue", "reverse": True}

    def sort_and_refresh(col):
        """
        Sorts the table by the selected column.
        Toggles between ascending and descending on repeated clicks.
        """
        if sort_state["col"] == col:
            sort_state["reverse"] = not sort_state["reverse"]
        else:
            sort_state["col"] = col
            sort_state["reverse"] = col in ("Units", "Price", "Revenue")

        idx = {"Cookie": 0, "Size": 1, "Units": 2, "Price": 3, "Revenue": 4}[col]
        is_num = idx in (2, 3, 4)
        sorted_rows = sorted(
            rows,
            key=lambda r: (float(r[idx]) if is_num else str(r[idx]).lower()),
            reverse=sort_state["reverse"]
        )

        tree.delete(*tree.get_children())
        for r in sorted_rows:
            tree.insert("", "end", values=r)

        order_lbl.config(text=f"Sorted by {col} ({'desc' if sort_state['reverse'] else 'asc'})")

    Button(controls, text="Sort by Cookie",  command=lambda: sort_and_refresh("Cookie")).pack(side=LEFT, padx=4)
    Button(controls, text="Sort by Size",    command=lambda: sort_and_refresh("Size")).pack(side=LEFT, padx=4)
    Button(controls, text="Sort by Units",   command=lambda: sort_and_refresh("Units")).pack(side=LEFT, padx=4)
    Button(controls, text="Sort by Price",   command=lambda: sort_and_refresh("Price")).pack(side=LEFT, padx=4)
    Button(controls, text="Sort by Revenue", command=lambda: sort_and_refresh("Revenue")).pack(side=LEFT, padx=4)

    order_lbl = Label(controls, text="", bg="white", fg="#666")
    order_lbl.pack(side=LEFT, padx=12)

    sort_and_refresh("Revenue")

    footer = Frame(win, bg="white")
    footer.pack(fill="x", padx=12, pady=8)
    Label(footer, text=f"Grand Total Revenue: ${grand_total:.2f}", font=("Arial", 12, "bold"), bg="white").pack(side=LEFT)
    Button(footer, text="Close", command=win.destroy).pack(side=RIGHT)