#Decoratators
# --> Function that modifys the behavior of another function or method
# --> Syntax: @decorator_name

#Example:

# def simple_decarator(func):
#     def wrapper():
#         print("something before the function runs.")
#         func()
#         print("something after the function runs.")
#     return wrapper
# @simple_decarator

# def say_hello():
#     print("hello")
# say_hello()

#Decorators wrap the original function with additional functionality.

#Write a basic decorator that prints a message before and after a function runs.

#example 2
# def repeat_decorator(func):
#     def wrapper():
#         print("This function will run multiple times")
#         func()
#         func()
#     return wrapper
# @repeat_decorator
# def greet():
#     print("Hi there!")
# greet()



# def my_decorator(func):
#     def wrapper(name):
#         print("This is before the functions runs")
#         func(name)
#         print("This is after the function runs")
#     return wrapper
# @my_decorator
# def greet(name):
#     print(f"Hello, {name}")
# greet("Paarth")

def my_decorator(func):
    def hello(name):
        print("Hello my name is ")
        func(name)
        print("Dhungel")
    return hello
@my_decorator
def greet(name):
    print(f"Hello, {name}")
greet("Paarth")