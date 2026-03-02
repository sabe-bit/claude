import csv
from config import MULTIPLIERS, cookie_csv_path, data_path

class Cookie:
    def __init__(self, name, size):
        self.name = name
        self.size = size
        self.base_price, self.current_stocks = self._load_from_csv()

    def _load_from_csv(self):
        with open(cookie_csv_path(self.name), newline='') as f:
            for row in csv.DictReader(f):
                if row['Size'] == self.size:
                    return float(row['BasePrice']), int(row['Stock'])
        raise ValueError(f"Size {self.size} not found for {self.name}")

    def price(self):
        return self.base_price * MULTIPLIERS[self.name].get(self.size, 1.0)

    def stock_now(self):
        return self.current_stocks

    def update_csv(self):
        path = cookie_csv_path(self.name)
        rows = []
        with open(path, newline='') as f:
            for row in csv.DictReader(f):
                if row['Size'] == self.size:
                    row['Stock'] = str(self.current_stocks)
                rows.append(row)
        with open(path, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['Size', 'BasePrice', 'Stock'])
            writer.writeheader()
            writer.writerows(rows)

    def make_purchase(self, quantity):
        if quantity > self.current_stocks:
            return None, f"Only {self.current_stocks} units available."
        self.current_stocks -= quantity
        self.update_csv()
        cost = quantity * self.price()
        with open(data_path("stats.csv"), "a", newline='') as f:
            csv.writer(f).writerow([self.name, self.size, quantity])
        return cost, f"You purchased {quantity} {self.name} ({self.size}) for ${cost:.2f}"