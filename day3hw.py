numbers = [1, 2, 3, 4, 5]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Even numbers:", even_numbers)

def factorial(e):
    result = 1
    for i in range(2, e+1):
        result *= i
    return result

num = int(input("Enter a number to find the factorial: "))
print("Factorial:", factorial(num))

def fibonacci(n):
    fib_series = [0, 1]
    while len(fib_series) < n:
        fib_series (fib_series[-1] + fib series[-2])
    return fib_series[:n]

num = int(input("Enter the number of Fibonacci terms: "))
print("Fibonacci series:", fibonacci(num))