


import csv
from collections import Counter

# Generator to read rows
def read_sales_data(filename):
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        for row in reader:
            if len(row) >= 3:
                yield row

# Count total quantity per product
product_totals = Counter()

for row in read_sales_data('sales_data.csv'):
    product = row[1]
    try:
        quantity = int(row[2])
        product_totals[product] += quantity
    except ValueError:
        continue  # skip invalid quantity

# Top 5 products by quantity
print("Top 5 Best-Selling Products (by quantity):")
for product, total in product_totals.most_common(5):
    print(f"{product}: {total} units sold")
