# Class and Object
# Class: A blueprint for creating objects. 
# Object: An instance of a class.
# Class is a template for creating objects.

class Car:
    # Class variable
    wheels = 4

    # Constructor
    def __init__(self, make, model):
        self.make = make  # Instance variable
        self.model = model  # Instance variable

    # Instance method
    def display_info(self):
        print(f"Car Make: {self.make}, Model: {self.model}, Wheels: {Car.wheels}")
        
# Creating an object of the Car class
car1 = Car("Toyota", "Corolla")
car2 = Car("Honda", "Civic")
car3 = Car("Ford", "Mustang")

# Accessing instance variables
print(car1.make)  # Output: Toyota
print(car2.model)  # Output: Civic
print(car3.wheels)  # Output: 4
# Accessing class variable
print(Car.wheels)  # Output: 4
# Calling instance method
car1.display_info()  # Output: Car Make: Toyota, Model: Corolla, Wheels: 4
car2.display_info()  # Output: Car Make: Honda, Model: Civic, Wheels: 4
car3.display_info()  # Output: Car Make: Ford, Model: Mustang, Wheels: 4
print("--------------------------------------------------")

# What is the init method in python?
# The __init__ method is a special method in Python that is called when an object is created. It is used to initialize the object's attributes. The __init__ method is also known as the constructor.
class test():
    def __init__(self):
        self.a = 10
        self.b = 20
    def add(self):
        return self.a + self.b
    
t = test()
print(t.a)  # Output: 10
print(t.b)  # Output: 20
print(t.add())  # Output: 30