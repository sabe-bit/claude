# views/chart.py
# Pie chart of sales by cookie type (units or revenue)

from tkinter import Toplevel, Frame, Label, Button, LEFT
import csv, os
from collections import defaultdict
from config import data_path, cookie_csv_path, MULTIPLIERS

# Matplotlib embedding for Tkinter
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

# --- Helpers ------------------------------------------------

def _read_units_from_stats(stats_path=None):
    """
    Reads stats.csv and returns a dict {cookie_name: total_units_sold}
    """
    # Default to the configured data path if none provided
    if stats_path is None:
        stats_path = data_path("stats.csv")

    totals = defaultdict(int)

    # Return empty if file doesn't exist yet
    if not os.path.exists(stats_path):
        return totals

    with open(stats_path, newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            # Skip malformed rows
            if not row or len(row) < 3:
                continue
            cookie, size, qty = row[0], row[1], row[2]
            try:
                qty = int(qty)
            except:
                continue
            totals[cookie] += qty

    return totals

def _get_price(cookie, size):
    """
    Reads base price from the cookie's CSV and applies size multipliers from config.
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



def _read_revenue_from_stats(stats_path=None):
    """
    Reads stats.csv and returns a dict {cookie_name: total_revenue}
    Revenue = units sold * price per unit
    """
    # Default to the configured data path if none provided
    if stats_path is None:
        stats_path = data_path("stats.csv")

    totals = defaultdict(float)

    # Return empty if file doesn't exist yet
    if not os.path.exists(stats_path):
        return totals

    with open(stats_path, newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            # Skip malformed rows
            if not row or len(row) < 3:
                continue
            cookie, size, qty = row[0], row[1], row[2]
            try:
                qty = int(qty)
            except:
                continue
            # Calculate revenue for this row and add to total
            price = _get_price(cookie, size)
            totals[cookie] += qty * price

    return totals


# --- Main UI Entry -----------------------------------------

def show_sales_pie(master=None, metric="units"):
    """
    Opens a Tkinter window displaying a pie chart of sales by cookie.
    metric: "units" for quantity sold, "revenue" for dollar amount
    """
    # Load the appropriate data based on selected metric
    if metric == "revenue":
        totals = _read_revenue_from_stats()
        title = "Sales Share by Cookie (Revenue)"
        fmt = "%1.1f%%"
    else:
        totals = _read_units_from_stats()
        title = "Sales Share by Cookie (Units)"
        fmt = "%1.1f%%"

    # Filter out cookies with no sales
    labels = [k for k, v in totals.items() if v > 0]
    sizes = [totals[k] for k in labels]

    # Show a message if there's no data to display
    if not labels:
        win = Toplevel(master)
        win.title("Sales Pie Chart")
        Label(win, text="No sales data found in stats.csv").pack(padx=20, pady=20)
        Button(win, text="Close", command=win.destroy).pack(pady=6)
        return

    # Build the window
    win = Toplevel(master)
    win.title("Sales Pie Chart")

    # Create the matplotlib figure
    fig = Figure(figsize=(6, 6), dpi=100)
    ax = fig.add_subplot(111)
    ax.pie(sizes, labels=labels, autopct=fmt, startangle=90)
    ax.set_title(title)
    ax.axis("equal")  # Equal aspect ratio ensures pie is circular

    # Embed the matplotlib figure into the Tkinter window
    frame = Frame(win)
    frame.pack(fill="both", expand=True)
    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)

    # Add control buttons to switch between metrics or close
    controls = Frame(win)
    controls.pack(pady=6)
    Button(controls, text="Show Units", command=lambda: _refresh_pie(win, "units")).pack(side=LEFT, padx=4)
    Button(controls, text="Show Revenue", command=lambda: _refresh_pie(win, "revenue")).pack(side=LEFT, padx=4)
    Button(controls, text="Close", command=win.destroy).pack(side=LEFT, padx=10)


def _refresh_pie(win, metric):
    """
    Destroys and recreates the pie chart window to switch between metrics.
    """
    # Clear existing widgets from the window
    for child in list(win.children.values()):
        child.destroy()

    # Rebuild the chart with the new metric
    show_sales_pie(master=win.master, metric=metric)

    # Close the old window
    try:
        win.destroy()
    except:
        pass