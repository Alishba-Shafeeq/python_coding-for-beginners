"""
# 30 Days of Python - Day 11: Functions
# GitHub: https://github.com/Asabeneh/30-Days-Of-Python/blob/master/11_Day_Functions/11_functions.md
"""

                        #Exercise : level 1

"""
# Question 1:
# Declare a function add_two_numbers. It takes two parameters and it returns a sum.
"""

def add_two_numbers(a, b):
    return a + b
print(add_two_numbers(5, 3))

"""
# Question 2:
# Area of a circle is calculated as follows: area = pi x r x r.
# Write a function that calculates area_of_circle.
"""
def area_of_circle(radius):
    pi = 3.14
    if radius <= 0:
        raise Exception("radius of circle is always positive")

    area_formula = pi * radius**2
    return area_formula

print(area_of_circle(2))
   
"""
Question 3:
Write a function called add_all_nums which takes arbitrary number of arguments
and sums all the arguments. Check if all the arguments are number types.
If not, give reasonable feedback.
"""

def add_all_nums(*args):
    sum= 0
    for i in args:
        if type(i) == int or type(i) == float:
            sum = sum + i
        else:
            print("Numbers only")
            return
    return sum

print(add_all_nums(10, 20, 30, 40))

"""
Question 4:
Temperature in Celsius can be converted to Fahrenheit using:
F = (C x 9/5) + 32. Write a function to convert Celsius to Fahrenheit.
"""
def convert_celsius_to_fahrenheit(c):

    formula = (c * 9/5) + 32
    return formula

print(convert_celsius_to_fahrenheit(25))

"""
Question 5:
Write a function called check_season. It takes a month parameter
and returns the season: Autumn, Winter, Spring or Summer.
"""
def check_season(month):
    if month == "September" or month == "October" or month == "November":
        return "Autumn"
    elif month == "December" or month == "January" or month == "February":
        return "Winter"
    elif month == "March" or month == "April" or month == "May":
        return "Spring"
    elif month == "June" or month == "July" or month == "August":
        return "Summer"
    else:
        return "Invalid month"

print(check_season("January"))

"""
Question 6:
Write a function called calculate_slope which returns the slope of a linear equation.
"""
def calculate_slope(x1, y1, x2, y2):
    a = y2 - y1
    b = x2 - x1
    formula = a / b
    return formula

print(calculate_slope(1, 2, 3, 6))

"""
Question 7:
Quadratic equation: ax^2 + bx + c = 0.
Write a function that calculates the solution set of a quadratic equation.
"""
import math                               #import math module to use square root
def solve_quadratic_eqn(a, b, c):
    d = b * b - 4 * a * c                 # dic b^2-4ac
    x1 = (-b + math.sqrt(d)) / (2 * a)
    x2 = (-b - math.sqrt(d)) / (2 * a)
    return x1, x2

print(solve_quadratic_eqn(1, -3, 2))

"""
Question 8:
Declare a function named print_list. It takes a list as a parameter
and prints each element of the list.
"""
def print_list(my_list):
    for x in my_list:
        print(x)
numbers = [1, 2, 3, 4, 5]
print_list([1, 2, 3, 4, 5])

"""
Question 9:
Declare a function named reverse_list. It takes an array as a parameter
and returns the reverse of the array (use loops).
"""
def reverse_list(list1):
    n = len(list1)
    reverse = []
    while n >= 1:
        reverse.append(list[n-1])
        n = n - 1
    return reverse

print(reverse_list([1, 2, 3, 4, 5]))
print(reverse_list(["A", "B", "C"]))

"""
Question 10:
Declare a function named capitalize_list_items. It takes a list as a parameter
and returns a capitalized list of items.
"""
def capitalize_list_items(my_list):
    n = len(my_list)
    capital_list = []
    i = 0
    while i < n:
        capital_list[i] = my_list[i].capitalize()    #The capitalize() method capitalizes the first letter of a string.    
        i = i + 1
    return capital_list

print(capitalize_list_items(["apple", "banana", "orange"]))

"""
# Question 11:
# Declare a function named add_item. It takes a list and an item as parameters
# and returns the list with the item added.
"""

def add_item(list, item):
    list.append(item)                    # .append method (Adds a new element to the end of a list)
    return list

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(add_item(food_stuff, 'Meat'))

numbers = [2, 3, 7, 9]
print(add_item(numbers, 5))

"""
Question 12:
Declare a function named remove_item. It takes a list and an item as parameters
and returns the list with the item removed.
"""


def remove_item(list, item):
    list.remove(item)                   #remove(): Removes a specified element from a list. 
    return list

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(remove_item(food_stuff, 'Mango'))

numbers = [2, 3, 7, 9]
print(remove_item(numbers, 3))

"""
# Question 13:
# Declare a function named sum_of_numbers. It takes a number as a parameter
# and returns the sum of all numbers from 0 to that number.
"""
def sum_of_numbers(number):
    sum = 0
    for i in range(number + 1):
        sum = sum + i
    return sum

print(sum_of_numbers(5))
print(sum_of_numbers(10))
print(sum_of_numbers(100))

"""
Question 14:
Declare a function named sum_of_odds. It takes a number as a parameter
and returns the sum of all odd numbers from 0 to that number.
"""
def sum_of_odds(number):
    sum = 0
    for i in range(number + 1):
        if i % 2 != 0:
           sum = sum + i
    return sum

print(sum_of_odds(5))
print(sum_of_odds(10))
print(sum_of_odds(100))

"""
Question 15:
Declare a function named sum_of_even. It takes a number as a parameter
and returns the sum of all even numbers from 0 to that number.
"""
def sum_of_even(number):
    total = 0
    for i in range(number + 1):
        if i % 2 == 0:
            total = total + i
    return total

print(sum_of_even(5))
print(sum_of_even(10))
print(sum_of_even(100))

"""
 Day 11 - Level 2 and Level 3 Functions 
Source: https://30-days-of-python-gray.vercel.app/day/11
"""
"""
Question 1:
Declare a function named evens_and_odds. It takes a positive integer as parameter
and counts the number of evens and odds from 0 to that number.
"""

def evens_and_odds(number):
    evens = 0
    odds = 0
    for i in range(number + 1):
        if i % 2 == 0:
            evens = evens + 1
        else:
            odds = odds + 1
    print("The number of odds are", odds)
    print("The number of evens are", evens)

evens_and_odds(100)



""" Question 1: Call your function factorial, it takes a whole number as a parameter and it return a factorial of the number."""

def factorial(n):
    product = 1

    while n >= 1:
        product = product * n
        n = n - 1

    return product

print(factorial(5))
print(factorial(3))


""" Question 2: Call your function is_empty, it takes a parameter and it checks if it is empty or not."""

def is_empty(value):
    if value == "":
        return True
    else:
        return False

print(is_empty(""))
print(is_empty("Python"))


"""Question 3: Write different functions which take lists. They should calculate_mean, calculate_median, calculate_mode,
 calculate_range, calculate_variance, calculate_std (standard deviation)."""

import math

def calculate_mean(numbers):
    total = 0

    for n in numbers:
        total = total + n
    return total / len(numbers)


def calculate_median(numbers):
    numbers.sort()
    length = len(numbers)

    if length % 2 == 0:
        middle = length // 2
        return (numbers[middle - 1] + numbers[middle]) / 2
    else:
        middle = length // 2
        return numbers[middle]


def calculate_mode(numbers):
    most = numbers[0]

    for n in numbers:
        if numbers.count(n) > numbers.count(most):
            most = n
    return most


def calculate_range(numbers):
    return max(numbers) - min(numbers)


def calculate_variance(numbers):
    mean = calculate_mean(numbers)
    total = 0

    for n in numbers:
        total = total + (n - mean) ** 2
    return total / len(numbers)


def calculate_std(numbers):
    return math.sqrt(calculate_variance(numbers))

numbers = [2, 4, 4, 6, 8]

print("Mean:", calculate_mean(numbers))
print("Median:", calculate_median(numbers))
print("Mode:", calculate_mode(numbers))
print("Range:", calculate_range(numbers))
print("Variance:", calculate_variance(numbers))
print("Standard Deviation:", calculate_std(numbers))


""" Question 4: Write a function called greet which takes a default argument, name. 
If no argument is supplied it should print "Hello, Guest!", otherwise it should greet the person by name."""

def greet(name="Guest"):
    print("Hello, " + name + "!")

greet()
greet("Alice")


""" Question 5: Create a function called show_args to take an arbitrary number of named arguments and print their names and values."""

def show_args(**kwargs):
    for name, value in kwargs.items():
        print(name, ":", value)

show_args(name="Alice", age=30, city="New York")
show_args(name="Bob", pet="Fluffy, the bunny")


""" Question 6: Write a function called is_prime, which checks if a number is prime."""

def is_prime(n):
    if n <= 1:
        return "Not Prime"

    for i in range(2, n):
        if n % i == 0:
            return "Not Prime"

    return "Prime"

print(is_prime(7))
print(is_prime(8))
print(is_prime(2))
print(is_prime(1))


"""Question 7: Write a function which checks if all items are unique in the list."""

def is_unique(numbers):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] == numbers[j]:
                return False
    return True

print(is_unique([1, 2, 3, 4]))
print(is_unique([1, 2, 2, 4]))


""" Question 8: Write a function which checks if all the items of the list are of the same data type."""

def same_type(items):
    for i in range(len(items) - 1):
        if type(items[i]) != type(items[i + 1]):
            return False
    return True

print(same_type([1, 2, 3, 4]))
print(same_type([1, "Hello", 3]))
print(same_type(["apple", "banana", "orange"]))


"""Question 9: Write a function which checks if provided variable is a valid Python variable."""

import keyword

def is_valid_variable(name):
    if name.isidentifier() and not keyword.iskeyword(name):
        return True
    else:
        return False

print(is_valid_variable("name"))
print(is_valid_variable("2name"))
print(is_valid_variable("my_name"))
print(is_valid_variable("for"))


#  """Question 10: Go to the data folder and access the countries-data.py file."""

# import sys
# sys.path.append("data")

# from countries_data import countries_data as c_data

# """
#  Question 11:
#              Create a function called most_spoken_languages in the world. It should return 10 or 20 most spoken languages in the world in descending order.
# """
# def most_spoken_languages(lst):
#     language_count = {}

#     for country in lst:
#         for language in country["languages"]:
#             if language in language_count:
#                 language_count[language] = language_count[language] + 1
#             else:
#                 language_count[language] = 1

#     sorted_languages = sorted(language_count.items(), key=lambda x: x[1], reverse=True)

#     top_languages = []

#     for language in sorted_languages[:20]:
#         top_languages.append(language[0])

#     return top_languages

# print(most_spoken_languages(c_data))

# """
#  Question 12:
# Create a function called most_populated_countries. It should return 10 or 20 most populated countries in descending order.
# """

# def most_populated_countries(lst):
#     population = {}

#     for country in lst:
#         population[country["name"]] = country["population"]

#     sorted_countries = sorted(population.items(), key=lambda x: x[1], reverse=True)

#     top_countries = []

#     for country in sorted_countries[:20]:
#         top_countries.append(country[0])

#     return top_countries

# print(most_populated_countries(c_data))
