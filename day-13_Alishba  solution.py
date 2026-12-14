"""
Python Exercises: Day 13

Name: Alishba Shafiq
Roll No: 5904

Exercise reference:
https://github.com/Asabeneh/30-Days-Of-Python/blob/master/13_Day_List_comprehension/13_list_comprehension.md
"""


                      # LEVEL 1


"""
Q1. Filter only negative and zero in the list using list comprehension

numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
"""
# filter negative and zero
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
my_result = [x for x in numbers if x <= 0]
print(my_result)

"""
Q2. Flatten the following list of lists of lists to a one dimensional list:

list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]

output
[1, 2, 3, 4, 5, 6, 7, 8, 9]
"""
# make one list from list of lists
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
my_flat = []
for my_list in list_of_lists:
    for my_num in my_list:
        my_flat.append(my_num)
print(my_flat)

"""
Q3. Using list comprehension create the following list of tuples:

[(0, 1, 0, 0, 0, 0, 0),
(1, 1, 1, 1, 1, 1, 1),
(2, 1, 2, 4, 8, 16, 32),
(3, 1, 3, 9, 27, 81, 243),
(4, 1, 4, 16, 64, 256, 1024),
(5, 1, 5, 25, 125, 625, 3125),
(6, 1, 6, 36, 216, 1296, 7776),
(7, 1, 7, 49, 343, 2401, 16807),
(8, 1, 8, 64, 512, 4096, 32768),
(9, 1, 9, 81, 729, 6561, 59049),
(10, 1, 10, 100, 1000, 10000, 100000)]
"""
# make tuples with list comprehension
my_tuples = [tuple(i ** j for j in range(7)) for i in range(11)]
for my_t in my_tuples:
    print(my_t)

"""
Q4. Flatten the following list to a new list:

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
output:
[['FINLAND','FIN', 'HELSINKI'], ['SWEDEN', 'SWE', 'STOCKHOLM'], ['NORWAY', 'NOR', 'OSLO']]
"""
# make new list from countries
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
my_new = []
for my_item in countries:
    for my_country, my_city in my_item:
        my_new.append([my_country.upper(), my_country[:3].upper(), my_city.upper()])
print(my_new)

"""
Q5. Change the following list to a list of dictionaries:

countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
output:
[{'country': 'FINLAND', 'city': 'HELSINKI'},
{'country': 'SWEDEN', 'city': 'STOCKHOLM'},
{'country': 'NORWAY', 'city': 'OSLO'}]
"""
# make list of dictionaries
my_dicts = []
for my_item in countries:
    for my_country, my_city in my_item:
        my_dicts.append({'country': my_country.upper(), 'city': my_city.upper()})
print(my_dicts)

"""
Q6. Change the following list of lists to a list of concatenated strings:

names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
output
['Asabeneh Yetaeyeh', 'David Smith', 'Donald Trump', 'Bill Gates']
"""
# join first name and last name
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
my_names = []
for my_item in names:
    for my_first, my_last in my_item:
        my_names.append(my_first + ' ' + my_last)
print(my_names)


                      # LEVEL 2


"""
Q1. Write a lambda function which can solve a slope or y-intercept of linear functions.
"""
# lambda for slope and y-intercept
slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)
y_intercept = lambda x1, y1, x2, y2: y1 - slope(x1, y1, x2, y2) * x1

print("Slope:", slope(1, 2, 3, 6))
print("Y-Intercept:", y_intercept(1, 2, 3, 6))