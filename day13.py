#Assertations and testing

#assertation:
#-> Assertations are sanity checks to ensure certain conditions are met during program
#execution
# syntax: assert conditon, "Error Message"
#The error message appears of the condition after asert gives false output

#example


# a = 10
# b= 0
# assert b!=0, "Denominator cannot be 0"
# print(a/b)

# #Write a program that ask user to enter age and if age is  negative assert "Age cannot be negative" else print the age

# age = int(input("Enter how old you are"))
# assert age>=0, "Age cannot be a negative"
# print(age)

#Unit Testing
#-> Unit Testing involves testing indivisual components to ensure they work as expected

# import unittest
# def add(a,b):
#     return a+b

# class TestMathOperations(unittest.TestCase):
#     def test_add(self):
#         self.assertEqual(add(2,3),5)
#         self.assertNotEqual(add(2,3),6)

# if __name__ == "__main__":
#     unittest.main()