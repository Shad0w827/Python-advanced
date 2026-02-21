def validate_numeric_input(func):
    def wrapper(user_input):
        if user_input.isnumeric():
            return func(user_input)
        else:
            print("Error: Input must be numeric")
    return wrapper

@validate_numeric_input
def process_input(user_input):
    print(f"Valid input recived: {user_input}")
process_input(123)
process_input("hello")
process_input("45.67")