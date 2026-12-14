"""
Python Exercises: Level 1, Level 2 and Level 3

Name: Alishba Shafiq
Roll No: 5904

Exercise reference:
https://github.com/Asabeneh/30-Days-Of-Python/blob/master/10_Day_Loops/10_loops.md
"""

#                                  LEVEL 1

"""
Q1. Iterate 0 to 10 using for loop, do the same using while loop.
"""

# Using for loop
for i in range(11):
    print(i)

# Using while loop
i = 0
while i <= 10:
    print(i)
    i = i + 1


"""
Q2. Iterate 10 to 0 using for loop, do the same using while loop.
"""

# Using for loop
for i in range(10, -1, -1):
    print(i)

# Using while loop
i = 10
while i >= 0:
    print(i)
    i = i - 1


"""
Q3. Write a loop that makes seven calls to print(), so we get the
following triangle:
#
##
###
####
#####
######
#######
"""

for i in range(1, 8):
    print("#" * i)


"""
Q4. Use nested loops to create the following pattern:
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
"""

for i in range(8):
    for j in range(8):
        print("#", end=" ")
    print()


"""
Q5. Print the following pattern:
0 x 0 = 0
1 x 1 = 1
...
10 x 10 = 100
"""

for i in range(11):
    print(i, "x", i, "=", i * i)


"""
Q6. Iterate through the list
['Python', 'Numpy', 'Pandas', 'Django', 'Flask']
using a for loop and print out the items.
"""

languages = ['Python', 'Numpy', 'Pandas', 'Django', 'Flask']

for i in languages:
    print(i)


"""
Q7. Use for loop to iterate from 0 to 100 and print only even numbers.
"""

for i in range(101):
    if i % 2 == 0:
        print(i)


"""
Q8. Use for loop to iterate from 0 to 100 and print only odd numbers.
"""

for i in range(101):
    if i % 2 != 0:
        print(i)


# =========================
# LEVEL 2
# =========================

"""
Q1. Use for loop to iterate from 0 to 100 and print the sum of all numbers.
"""

sum = 0

for i in range(101):
    sum = sum + i

print("The sum of all numbers is", sum)


"""
Q2. Use for loop to iterate from 0 to 100 and print the sum of all
evens and the sum of all odds.
"""

even_sum = 0
odd_sum = 0

for i in range(101):
    if i % 2 == 0:
        even_sum = even_sum + i
    else:
        odd_sum = odd_sum + i

print("The sum of all evens is", even_sum)
print("The sum of all odds is", odd_sum)


# LEVEL 3

# """
# Q1. Go to the data folder and use the countries.py file.
# Loop through the countries and extract all the countries
# containing the word 'land'.

# """

# from data.countries_data import countries_data

# for country in countries:
#     if "land" in country:
#         print(country)


"""
Q2. This is a fruit list: ['banana', 'orange', 'mango', 'lemon'].
Reverse the order using loop.
"""

fruits = ['banana', 'orange', 'mango', 'lemon']

for i in range(len(fruits) - 1, -1, -1):
    print(fruits[i])

                       # # Level 3 - Question 3

# from data.countries_data import countries_data

# # (i) Total number of languages
# languages = []

# for country in countries_data:
#     for language in country['languages']:
#         if language not in languages:
#             languages.append(language)

# print("Total number of languages:", len(languages))

# print("---")

# # (ii) Ten most spoken languages
# language_count = {}

# for country in countries_data:
#     for language in country['languages']:
#         if language in language_count:
#             language_count[language] += country['population']
#         else:
#             language_count[language] = country['population']

# sorted_languages = sorted(
#     language_count.items(),
#     key=lambda x: x[1],
#     reverse=True
# )

# for language in sorted_languages[:10]:
#     print(language)

# print("---")

# # (iii) Ten most populated countries
# sorted_countries = sorted(
#     countries_data,
#     key=lambda x: x['population'],
#     reverse=True
# )

# for country in sorted_countries[:10]:
#     print(country['name'], country['population'])