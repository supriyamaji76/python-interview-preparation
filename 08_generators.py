# What are generators in python?
# Generator in python is a special type of iterator that is defined using a function. Generators are a simple way to create iterators using the yield statement. When a generator function is called, it returns a generator object without executing the function body. The function body is executed when the next() method is called on the generator object.
def even_numbers(n):
    for i in range(n):
        if i % 2 == 0:
            yield i # Yield will return the value of i and pause the function execution

it = even_numbers(10)
even_numbers_list = []
for i in it:
    even_numbers_list.append(i)


print(even_numbers_list)
print("--------------------------------------------------")

# Generators are more memory efficient than lists because they yield one item at a time and do not store the entire list in memory.

# Function overloading is allowed in python. Function overloading is a feature that allows you to define multiple functions with the same name but different parameters. Python does not support function overloading in the traditional sense, but you can achieve similar functionality using default arguments or variable-length arguments.
# Function overloading is a feature that allows you to define multiple functions with the same name but different parameters. Python does not support function overloading in the traditional sense, but you can achieve similar functionality using default arguments or variable-length arguments.

# 1. Using default arguments:
def add(x, y=0):
    return x + y
print(add(10)) # 10
print(add(10, 20)) # 30

# 2. Using variable-length arguments:
def add(*args):
    return sum(args)
print(add(10)) # 10
print(add(10, 20)) # 30
print(add(10, 20, 30)) # 60
print(add(10, 20, 30, 40)) # 100

# 3. Using keyword arguments:
def add(x, y=0, z=0):
    return x + y + z
print(add(10)) # 10
print(add(10, 20)) # 30
print(add(10, 20, 30)) # 60
print("--------------------------------------------------")

# 4. using functools single dispatch
from functools import singledispatch


@singledispatch
def add(x, y):
    raise NotImplementedError("Unsupported type")


@add.register
def _(x: int, y: int):
    return x + y


@add.register
def _(x: str, y: str):
    return x + y


@add.register
def _(x: list, y: list):
    return x + y


print(add(10, 20))  # 30
print(add("Hello", "World"))  # HelloWorld
print(add([1, 2, 3], [4, 5, 6]))  # [1, 2, 3, 4, 5, 6]

print("--------------------------------------------------")

# Difference between sorted and sort
# The sorted() function returns a new sorted list from the elements of any iterable, while the sort() method sorts the list in place and returns None. The sorted() function can be used with any iterable, while the sort() method can only be used with lists.