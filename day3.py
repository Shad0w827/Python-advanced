# def factorial(n):
#     if n == 0:
#         return 1
#     return n*factorial(n-1)
# print(factorial(5))

# #Lamda function
# square = lamda x:x***
# print(square(4))

# numbers = [1,2,3,4]
# squares = list(map(lambda x : x**2,number))
# print(squares)

#fibonnaci series

def fibonnaci(n):
    if n <=1:
        return n
    return fibonnaci(n-1)+fibonnaci(n-2)
print(fibonnaci(3))