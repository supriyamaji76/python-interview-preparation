"""
What is python decorator?
A decorator is a function that takes another function as an argument and extends its behavior without explicitly modifying it.
Decorators allow you to wrap a function with additional functionality, such as logging, access control, or caching.
Decorators are often used in Python to modify the behavior of functions or methods.
They are a powerful and flexible way to add functionality to existing code without modifying the original code.
"""

def welcome(fx):
    def mfx(*t, **d):
        print("Before Hello function")
        fx(*t, **d) # Call the original function
        print("Thank you for using the Hello function")
    return mfx

# Decorator function without arguments
@welcome
def hello():
    print("Hello")
    
# Decorator function with arguments
@welcome
def add(x, y):
    print(f"Sum of {x} and {y} is {x + y}")
    
hello()
add(10, 20)
print("--------------------------------------------------")

# Class Decorator
class Calculator:
    def __init__(self, func):
        self.func = func

    def __call__(self, *t, **d):
        print("Before calling the function")
        result = self.func(*t, **d)
        print("After calling the function")
        return result**2
    
@Calculator
def multiply(x, y):
    return x * y

# Multiply function is decorated with Calculator class
result = multiply(10, 20)
print(f"Result of multiply function: {result}")

print("--------------------------------------------------")
# Decorator with arguments
def repeat(num_times):
    def decorator_repeat(func):
        def wrapper(*args, **kwargs):
            for _ in range(num_times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator_repeat

@repeat(num_times=5)
def greet(name):
    print(f"Hello, {name}!")
greet("Alice")
print("--------------------------------------------------")

# What are iterators in python?
# An iterator is an object that implements the iterator protocol, which consists of the methods __iter__() and __next__().
# An iterator can interate over lists, tuples, dictionaries, sets, and strings.
# An iterator is an object that allows you to iterate over a collection of items, one at a time.
# An interator is used to access the objects of the iterables one by one from 1st element to last element. An iterator is an object that represents a stream of data. It provides two methods: iter() and next().
l1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
it = iter(l1) # Create an iterator object
while True:
    try:
        print(next(it), end=', ') # Get the next item from the iterator
    except StopIteration:
        break # StopIteration exception is raised when there are no more items to iterate over
