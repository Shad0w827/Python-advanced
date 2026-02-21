# Error handling
#->Handling the run time error
#->  Ensures progreams can recover from unexpected errors

#try and expect: Catch the errors
#else: Code executes if no error occurs
#finally: Code executes regardless of errors

#example code:

# try:
#     num = int(input("Enter a number"))
#     print(f"Square: {num**2}")
# except ValueError:
#     print("Invalid input! Please enter a valid number!!!")
# else:
#     print("Success")
# finally:
#     print("This runs every time.")

#Example 2 
# try:
#     items =["apple","banana","mango"]
#     index = int(input("Enter an index 0-2:"))
#     print(f"selected fruit is: {items[index]}")
# except IndexError:
#     print("Error index value !!!")
# else:
#     print("Item added to cart")
# finally:
#     print("Code completed")

#Custom exceptions

class NegativeNumberError(Exception):
    pass

try:
    num = int(input("Enter a positive number"))
    if num < 0:
        raise NegativeNumberError("Negative Number Entered!!")
    print(f"Number is {num}")
except NegativeNumberError as e:
    print(e)

except ValueError:
    print("Invalid Input")

else:
    print("Success")
finally:
    print("Code finished")