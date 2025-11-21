
# A decorator in Python is a way to add extra functionality to a function (or a class) without changing its actual code.
# It is a wrapper that modifies the behavior of a function or class without modifying its source code.
# Syntax:
# @decorator_name
# def function_name():
#     pass

# Decorator is a function that takes a function as input and returns a modified function.



# Q1: Add Extra Greeting
# Create a decorator that adds "Have a great day!" after the result of a function.
def add_message(func):
    def wrapper():
        return func() + " Have a great day!"
    return wrapper

@add_message
def greet():
    return "Hello!"


print("Q1 Output:", greet())
print("-" * 50)








# Q2: Logging Function Calls
# Write a decorator that logs (prints) the function name whenever the function is called.
def log_function(func):
    def wrapper(*args, **kwargs):
        print(f"Function '{func.__name__}' is being called...")
        return func(*args, **kwargs)
    return wrapper

@log_function
def say_hello():
    return "Hello there!"

    
print("Q2 Output:", say_hello())
print("-" * 50)







# Q4: Argument Validation
# Decorator that checks if all arguments are positive integers

def check_positive(func):
    def wrapper(*args):
        for num in args:  # check each argument
            if not isinstance(num, int) or num <= 0:
                return "Invalid input"   # stop if not positive integer
        return func(*args)  # if all are valid, call the function
    return wrapper

@check_positive
def add_numbers(a, b):
    return a + b

# Testing
print("Q4 Valid:", add_numbers(5, 7))    # Both positive integers → works
print("Q4 Invalid:", add_numbers(-3, 4)) # One is negative → Invalid
print("Q4 Invalid:", add_numbers(5, 2.5)) # One is not integer → Invalid






# Q5: Apply Multiple Decorators
# One decorator converts result to uppercase, another adds exclamation marks (!!).
def to_uppercase(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper()
    return wrapper

def add_exclamation(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs) + "!!"
    return wrapper

@add_exclamation
@to_uppercase
def welcome():
    return "hello world"

    
print("Q5 Output:", welcome())
print("-" * 50)




# Q6: Authentication Mechanism
# Only allow access if username and password are correct.
def authenticate(func):
    def wrapper(username, password):
        if username == "admin" and password == "1234":
            return func(username, password)
        else:
            return "Authentication Failed!"
    return wrapper

@authenticate
def access_dashboard(username, password):
    return "Welcome to the Dashboard!"


print("Q6 Success:", access_dashboard("admin", "1234"))
print("Q6 Failed:", access_dashboard("user", "wrong"))
print("-" * 50)
