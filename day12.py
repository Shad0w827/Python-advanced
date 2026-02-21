#Debugging
#-> finding out the errors in code and solving them

#types of errors
#1. Syntax Error(ex. missing a bracket, missing a comma)
#2. Logical error(ex. incorrect caluclations)
#3. Runtime error(ex. divison by 0)

#Debugging techniques
#1. Reading the error message
#2. Using print statements to track variables
#3. Commenting out the parts of code to isolate errors

# #pbd module

# import pdb
# def divide(a,b):
#     pdb.set_trace() #Debuger starts here
# #     return a/b
# # x = 10
# y = 0
# print(divide(x,y))

# #pbd commands

# #1 -> list source code
# #n -> execute next line
# #q -> quit the debugger



# #Logging module
# #-> Record events and errors for debugging purposes 

# import logging  
# logging.basicConfic(level=logging.DEBUG, format='%(levelname)s-%(asctime)s-%(message)s')
# def divide(a,b):
#     if b == 0:
#         logging.error("Attempt to drive by zero")
#         return None
#     return a/b
# x = 10
# y = 0
# logging.info("Starting the divison")
# result = divide(x,y)
# logging.debug(f"Result:{result}")

# Classwork


# def calculate_average(numbers):
#     total = 0
#     for num in numbers:
#         total += num
#     average = total / len(numbers)   # Bug if numbers is empty
#     return average
 
# # Example 1: Normal list
# data = [10, 20, 30, 40, 50]
# print("Average:", calculate_average(data))
 
# # Example 2: Intentional bug (empty list)
# data2 = []
# print("Average of empty list:", calculate_average(data2))

import pdb
def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num 
    pdb.set_trace()
    average = total / len(numbers)  #Bug if numbers is empty
    return average

 # Example 1: Normal list
data = [10, 20, 30, 40, 50]
print("Average:", calculate_average(data))
 
# Example 2: Intentional bug (empty list)
data2 = [] 
print("Average of empty list:", calculate_average(data2))
