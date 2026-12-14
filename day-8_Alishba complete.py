"""
Name    : Alishba Shafiq 
Roll no : 5904
Day 8: Dictionaries
 GitHub source:
 https://github.com/Asabeneh/30-Days-Of-Python/blob/master/08_Day_Dictionaries/08_dictionaries.md
"""

"""
1. Create an empty dictionary called dog
"""

dog = {}
print(dog)


"""
2. Add name, color, breed, legs, age to the dog dictionary
"""

dog["name"] = "Tommy"
dog["color"] = "Black"
dog["breed"] = "German Shepherd"
dog["legs"] = 4
dog["age"] = 3
print(dog)


"""
3. Create a student dictionary and add first_name, last_name, gender, age,
marital status, skills, country, city and address as keys for the dictionary
"""

student = {
    "first_name": "Ali",
    "last_name": "Khan",
    "gender": "Male",
    "age": 20,
    "marital status": "Single",
    "skills": ["Python", "Math"],
    "country": "Pakistan",
    "city": "Islamabad",
    "address": "G-10"
}
print(student)

"""
# Note: The student dictionary created above will be used
# in the following questions.
"""

"""
4. Get the length of the student dictionary
"""

print(len(student))


"""
5. Get the value of skills and check the data type, it should be a list
"""

print(student["skills"])
print(type(student["skills"]))


"""
6. Modify the skills values by adding one or two skills
"""

student["skills"].append("Java")
student["skills"].append("C++")
print(student["skills"])


"""
7. Get the dictionary keys as a list
"""

print(list(student.keys()))


"""
8. Get the dictionary values as a list
"""

print(list(student.values()))


"""
9. Change the dictionary to a list of tuples using items() method
"""

student_items = list(student.items())
print(student_items)


"""
10. Delete one of the items in the dictionary
"""

del student["age"]
print(student)


"""
11. Delete one of the dictionaries
"""

del dog
