# with open("large_file.csv","r")as file:
#     for line in file:
#         print(line.strip())

# # There are 3 types of modes in file handling

# # -r-> read only, can only see the data in the file
# # -w-> write, repace the data in the file and add new Data
# # -a-> append, add data to the end of the file

# import csv
# with open('large_file.csv','r') as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)


# import csv
# import random
 
# # Sample data
# products = ['Laptop', 'Smartphone', 'Headphones', 'Keyboard', 'Monitor', 'Mouse', 'Tablet', 'Camera']
# users = ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve', 'Frank', 'Grace', 'Heidi']
 
# # Generate a large CSV file with 5000 rows
# with open('large_file.csv', 'w', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow(['User', 'Product'])  # Header
 
#     for _ in range(5000):
#         writer.writerow([random.choice(users), random.choice(products)])
 
# import csv 
# from collections import Counter
# def csvgenerator(filename):
#     with open(filename,'r')as file:
#         reader = csv.reader(file)
#         next(reader)
#         for row in reader:
#             if len(row) >=2:
#                 yield row
# pcounter = Counter()
# for row in csvgenerator("large_file.csv"):
#     product = row[1]
#     pcounter[product] += 1
# print("Most popular items")
# for product,count in pcounter.most_common(3):
#     print(f"{product}:{count}purchases")

# python is dynamic typing language
name = "Paarth"
age = 12
salarypermonth = 10000.00
yearlysalary = 120000
email = "yvyhbjgcdin@gmail.com"
phonenumber = "213-423-1114"

# print("My name is", name, "I am", age, "years old, my salary per month is", salarypermonth, "my yearly salary is", yearlysalary, "my email is", email, "and my phone number is", phonenumber)

profile = "My name is {}, I am {} years old, my salary per month is {}."
# print(profile.format(name, age, salarypermonth))
print(f"My name is {name}, I am {age} years old, my salary per month is {salarypermonth}.")

print(type(salarypermonth))