import csv
import random
 
products = ['Laptop', 'Smartphone', 'Headphones', 'Mouse', 'Monitor']
customers = ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve', 'Frank']

columns = ['Customer', 'Product', 'Quantity']


# [{"customer": "ALice", "Product": "Laptop", "Quantity": random.randint(1, 5) }, {}]
 
# with open('sales_dat a_new.csv', 'w', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow(['Customer', 'Product', 'Quantity'])
 
#     for _ in range(5000):
#         writer.writerow([
#             random.choice(customers),
#             random.choice(products),
#             random.randint(1, 5)
#         ])
