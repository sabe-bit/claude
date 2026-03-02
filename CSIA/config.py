import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

# Email
ADMIN_EMAIL = "co.sabe2310@gmail.com"
SENDER_EMAIL = "co.sabe2310@gmail.com"
SENDER_PASSWORD = "jrpz stty oycg vpss"

# Cookies
COOKIE_NAMES = ["Chocolate", "Oatmeal", "Sugar"]
SIZES = ["S", "M", "L"]

# Price multipliers
MULTIPLIERS = {
    "Oatmeal":   {"S": 1.0, "M": 1.3, "L": 1.7},
    "Chocolate": {"S": 1.0, "M": 1.2, "L": 1.5},
    "Sugar":     {"S": 1.0, "M": 1.4, "L": 1.6},
}

def cookie_csv_path(cookie_name):
    return os.path.join(DATA_DIR, f"{cookie_name}.csv")

def data_path(filename):
    return os.path.join(DATA_DIR, filename)