
"""
Name    : Alishba Shafiq 
Roll no : 5904
Day 3: Conditionals 
GitHub source:
https://github.com/Asabeneh/30-Days-Of-Python/blob/master/03_Day_Conditionals/03_exercise

"""
                             
                        #   Exercises: Level 1   

"""
1. Get user input using input("Enter your age: ").
If user is 18 or older, print:
You are old enough to learn to drive.
If below 18, print how many years are left to wait.
"""

age = int(input("Enter your age: "))

if age >= 18:
    print("You are old enough to learn to drive.")
else:
    years = 18 - age
    print("You need", years, "more years to learn to drive.")


"""
2. Compare the values of my_age and your_age using if...else.
Who is older (me or you)?
Use input("Enter your age: ") to get the age as input.
Use 'year' for a 1 year difference and 'years' for bigger differences.
Print a custom text if my_age = your_age.

"""

my_age = 25
your_age = int(input("Enter your age: "))

if your_age > my_age:
    age_difference = your_age - my_age
    if age_difference == 1:
        print("You are", age_difference, "year older than me.")
    else:
        print("You are", age_difference, "years older than me.")
elif my_age > your_age:
    age_difference = my_age - your_age
    if age_difference == 1:
        print("I am", age_difference, "year older than you.")
    else:
        print("I am", age_difference, "years older than you.")
else:
    print("We are the same age.")


"""
3. Get two numbers from the user using input prompt.
If a is greater than b, return a is greater than b.
If a is less than b, return  a is smaller than b.
else a is equal to b.
"""

a = int(input("Enter number one: "))
b = int(input("Enter number two: "))

if a > b:
    print(a, "is greater than", b)
elif a < b:
    print(a, "is smaller than", b)
else:
    print(a, "is equal to", b)


                        #  Exercises: Level 2

"""
1. Write a code which gives grade to students according to their scores:
90-100, A
80-89, B
70-79, C
60-69, D
0-59, F
"""

score = int(input("Enter your score: "))

score = int(input("enter your score: "))

if 90 <= score <= 100:
    print("A")
elif 80 <= score < 90:
    print("B")
elif 70 <= score < 80:
    print("C")
elif 60 <= score < 70:
    print("D")
elif 0 <= score < 60:
    print("F")
else:
    print("enter valid marks")

"""
2. Get the month from user input then check if the season is
Autumn, Winter, Spring or Summer...

"""

month = input("Enter month: ").capitalize()

if month == "September" or month == "October" or month == "November":
    print("Autumn")
elif month == "December" or month == "January" or month == "February":
    print("Winter")
elif month == "March" or month == "April" or month == "May":
    print("Spring")
elif month == "June" or month == "July" or month == "August":
    print("Summer")
else:
    print("Invalid month")


"""
3. The following list contains some fruits.
If a fruit doesn't exist in the list, add the fruit to the list
and print the modified list.
If the fruit exists, print:
That fruit already exist in the list
"""

fruits = ["banana", "orange", "mango", "lemon"]

fruit = input("Enter a fruit: ")

if fruit in fruits:
    print("That fruit already exist in the list")
else:
    fruits.append(fruit)
    print(fruits)


                #    Exercises: Level 3

"""
1. Here we have a person dictionary.
(a) :Check if the person dictionary has skills key. 
If so, print out the middle skill in the skills list.
"""

person = {
    "first_name": "Asabeneh",
    "last_name": "Yetayeh",
    "age": 250,
    "country": "Finland",
    "is_married": True,
    "skills": ["JavaScript", "React", "Node", "MongoDB", "Python"],
    "address": {
        "street": "Space street",
        "zipcode": "02210"
    }
}

if "skills" in person:
    middle_skill = len(person["skills"]) // 2
    print(person["skills"][middle_skill])


"""
(b). Check if the person dictionary has skills key.
If so, check if the person has 'Python' skill and print the result.
"""

if "skills" in person:
    if "Python" in person["skills"]:
        print("The person has Python skill.")
    else:
        print("The person does not have Python skill.")


"""
(c). If a person skills has only JavaScript and React,
print 'He is a front end developer'.
If the person skills has Node, Python, MongoDB,
print 'He is a backend developer'.
If the person skills has React, Node and MongoDB,
print 'He is a fullstack developer'.
Else print 'unknown title'.
"""

if person["skills"] == ["JavaScript", "React"]:
    print("He is a front end developer")
elif "Node" in person["skills"] and "Python" in person["skills"] and "MongoDB" in person["skills"]:
    print("He is a backend developer")
elif "React" in person["skills"] and "Node" in person["skills"] and "MongoDB" in person["skills"]:
    print("He is a fullstack developer")
else:
    print("unknown title")


"""
(d). If the person is married and if he lives in Finland,
print the information in the following format:
Asabeneh Yetayeh lives in Finland. He is married.
"""

if person["is_married"] == True and person["country"] == "Finland":
    print(person["first_name"], person["last_name"], "lives in", person["country"] + ". He is married.")
