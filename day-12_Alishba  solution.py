"""
Python day 12 Exercises: Level 1, Level 2 and Level 3

Name: Alishba Shafiq
Roll No: 5904

Exercise reference:
https://github.com/Asabeneh/30-Days-Of-Python/blob/master/12_Day_Modules/12_modules.md
"""

                          # LEVEL 1
                          
import random
import string


"""
Q1. Write a function which generates a six digit/character random_user_id.
  print(random_user_id()) 
  '1ee33d'
"""
# make 6 character id
def random_user_id():
    my_chars = string.ascii_letters + string.digits
    my_id = ''
    for i in range(6):
        my_id = my_id + random.choice(my_chars)
    return my_id

print(random_user_id())

"""
Q2. Modify the previous task. Declare a function named user_id_gen_by_user. 
It doesn’t take any parameters but it takes two inputs using input(). 
One of the inputs is the number of characters and the second input is the 
number of IDs which are supposed to be generated.
print(user_id_gen_by_user()) # user input: 5 5
#output:
#kcsy2
#SMFYb
#bWmeq
#ZXOYh
#2Rgxf
   
print(user_id_gen_by_user()) # 16 5
#1GCSgPLMaBAVQZ26
#YD7eFwNQKNs7qXaT
#ycArC5yrRupyG00S
#UbGxOFI7UXSWAyKN
#dIV0SSUTgAdKwStr
"""
# take input and make ids
def user_id_gen_by_user():
    all_chars = string.ascii_letters + string.digits
    length = int(input("Number of characters: "))
    total = int(input("Number of IDs: "))
    for x in range(total):
        my_id = ''
        for y in range(length):
            my_id = my_id + random.choice(all_chars)
        print(my_id)

user_id_gen_by_user()

"""
Q3. Write a function named rgb_color_gen. It will generate rgb colors 
(3 values ranging from 0 to 255 each).
print(rgb_color_gen())
# rgb(125,244,255) - the output should be in this form
"""
# make rgb color
def rgb_color_gen():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    color = 'rgb(' + str(r) + ',' + str(g) + ',' + str(b) + ')'
    return color

print(rgb_color_gen())


                         # LEVEL 2


"""
Q1. Write a function list_of_hexa_colors which returns any number of 
hexadecimal colors in an array (six hexadecimal numbers written after #. 
Hexadecimal numeral system is made out of 16 symbols, 0-9 and first 6 
letters of the alphabet, a-f. Check the task 6 for output examples).
"""
# make hexa colors list
def list_of_hexa_colors(n):
    my_list = []
    hex_chars = '0123456789abcdef'
    for i in range(n):
        hexa = '#'
        for j in range(6):
            hexa = hexa + random.choice(hex_chars)
        my_list.append(hexa)
    return my_list

print(list_of_hexa_colors(3))

"""
Q2. Write a function list_of_rgb_colors which returns any number of 
RGB colors in an array.
"""
# make rgb colors list
def list_of_rgb_colors(n):
    my_list = []
    for i in range(n):
        my_list.append(rgb_color_gen())
    return my_list

print(list_of_rgb_colors(3))

"""
Q3. Write a function generate_colors which can generate any number of 
hexa or rgb colors.
   generate_colors('hexa', 3) # ['#a3e12f','#03ed55','#eb3d2b'] 
   generate_colors('hexa', 1) # ['#b334ef']
   generate_colors('rgb', 3)  # ['rgb(5, 55, 175','rgb(50, 105, 100','rgb(15, 26, 80'] 
   generate_colors('rgb', 1)  # ['rgb(33,79, 176)']
"""
# if hexa then hexa else rgb
def generate_colors(color_type, n):
    if color_type == 'hexa':
        return list_of_hexa_colors(n)
    elif color_type == 'rgb':
        return list_of_rgb_colors(n)

print(generate_colors('hexa', 3))
print(generate_colors('rgb', 3))

                          # LEVEL 3
"""
Q1. Call your function shuffle_list, it takes a list as a parameter 
and it returns a shuffled list
"""
# shuffle the list
def shuffle_list(lst):
    new_lst = []
    temp = lst.copy()
    for i in range(len(temp)):
        index = random.randint(0, len(temp)-1)
        new_lst.append(temp[index])
        temp.pop(index)
    return new_lst

print(shuffle_list([1,2,3,4,5]))

"""
Q2. Write a function which returns an array of seven random numbers 
in a range of 0-9. All the numbers must be unique.
"""
# make 7 different numbers
def seven_random_numbers():
    nums = []
    while len(nums) < 7:
        n = random.randint(0,9)
        if n not in nums:
            nums.append(n)
    return nums

print(seven_random_numbers()) 