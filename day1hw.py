# # 1. Function to greet
# def greet(name):
#     print(f"Hello, {name}!")
# name = input("Enter your name")
# greet(name)


# 2. Function to return square
# def square(num):
#     print(num * num)
# num = int(input("Enter a number"))
# square(num)

# 3. Function to check even number
# def is_even(n):
#     if n%2 == 0:
#       print("even")
#     else:
#       print("odd")
# n = int(input("Give me a number"))
# is_even(n)
# # 4. Print numbers from 1 to 10
# for i in range(1, 11):
#     print(i)

# # 5. Countdown using while loop
# i = 10
# while i >= 1:
#     print(i)
#     i -= 1
# print("Happy New Year")

# # 6. Sum of even numbers between 1 and 20
# sum_even = 0
# for i in range(1, 21):
#     if i % 2 == 0:
#         sum_even += i
# print("Sum of even numbers:", sum_even)

# # 7. List of fruits
# fruits = ["apple", "banana", "orange", "mango", "banana"]
# print("Third fruit:", fruits[2])

# # 8. Dictionary with name, age, and city
# person = {"name": "Paarth", "age": 12, "city": "Boston"}
# print("City:", person["city"])

# # 9. Set containing numbers
# seta = {5,6,7}
# seta.add(9)
# print(seta)

# # 10. Create a tuple
# colors = ("red","blue","green","yellow","orange")
# print(colors[-1])

# # 11. Write a function add_numbers(a,b) that prints sum of 2 numbers
# def add_numbers(a,b):
#     sum = a+b
#     print(sum)
# a = int(input("Enter your first number"))
# b = int(input("Enter your seconds number"))
# add_numbers(a,b)

# # 12. Create a function reverse_string that returns the reversed value of the string
# def reverse_string(s):
#     return s[::-1]
# text = "Paarth"
# r = reverse_string(text)
# print(r)

# 13. Use a for loop to create all the elements in a list
# fruits = ["bananas","apples","grapes","cherrys","mangos"]
# for fruit in fruits: 
#     print(fruit)

# # 14. Use a while loop to keep adding 1 to a variable until it reaches 10, then print the final value.
# n = 0
# while n < 10:
#     n = n+1 
# print(n)

# # 15. Write a loop that prints the multiplication table of 5 
# m = 5
# for i in range(1,11):
#     print(f"{m}X{i}={m*i}")

# 16. Create a list of numbers form 1 - 5
numbers = [1, 2, 3, 4, 5]
for number in numbers:
    print(number)

# 17. Create a dictionary of 3 students and there marks

students = {
    "Tony": 85,
    "Henry": 92,
    "Noah": 78

}
for name, marks in students.items():
    print(f"{name}: {marks}")

# 18. Make a set from the duplicate elements 1,2,2,3,4,4,5, and print the set

numbers_with_duplicates = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = set(numbers_with_duplicates)
print(unique_numbers)

# 19. Create a tuple with the days of the week.

days_of_week = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
first_three_days = days_of_week[3]
print(first_three_days)