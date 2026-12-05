# Requires Python 3.15 or newer
lazy import sys

import math

print("Hello World")

name = "value"
print(name)

name = "John"
print(f"Hi! My name is {name}")

name = input("What's your name? ")
print(f"Hello, {name}")

age = int(input("How old are you? "))
print(f"You are {age} years old")

numbers = [1, 2, 3, 4, 5]
print(numbers)

numbers = [1, 2, 3, 4, 5]
print(numbers[0])  # The first item has index 0
print(numbers[1])  # The second item has index 1
print(numbers[-1])  # Negative indexes count from the end

my_dict = {"name": "Alice", "age": 25, "city": "New York"}
print(my_dict)
print(my_dict["name"])  # Access the value associated with the key "name"
print(my_dict["age"])   # Access the value associated with the key "age"
print(my_dict["city"])  # Access the value associated with the key "city"

a = 5
b = 10
print(a == b)  # Check if a is equal to b
print(a != b)  # Check if a is not equal to b
print(a < b)   # Check if a is less than b
print(a > b)   # Check if a is greater than b
print(a <= b)  # Check if a is less than or equal to b
print(a >= b)  # Check if a is greater than or equal to b

a = 5
b = 10
if a < b:
    print("a is less than b")
elif a > b:
    print("a is greater than b")
else:
    print("a is equal to b")

a = 0
while a < 5:
    print(a)
    a += 1

for i in range(5):
    print(i)

def greet(name):
    print(f"Hello, {name}!")

greet("Alice")
greet("Bob")

class Greeter:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, {self.name}!")

alice = Greeter("Alice")
bob = Greeter("Bob")

alice.greet()
bob.greet()

print(math.sqrt(16))  # Output: 4.0

def use_sys():
    # Sys module is first used here
    print(sys.version)

use_sys()