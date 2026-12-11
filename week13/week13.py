import string
from typing import List

# 1. Write a program that allows the user to enter a string. It then prints a table of the letters of the alphabet in
# alphabetical order which occur in the string together with the number of times each letter occurs. The case should
# be ignored. A sample run of the program might look this:


# def check_letter():
#     text = input("Please enter a sentence: ")
#
#     found= ""
#     list = []
#     text_list = ""
#     for char in text:
#         list.append(char)
#     list.sort()
#     for i in range (len(list)):
#         text_list += list[i]
#     text_list = text_list.lower()
#     print(text_list)
#
#     for char in text_list:
#         if char not in found:
#             if char in string.ascii_letters:
#                 found+= char
#                 print(char, text_list.count(char))
#             else: continue

# check_letter()


# 2. Write a function add_fruit(inventory, fruit, quantity=0) that updates an inventory dictionary with
# fruits and their quantities.
# If the fruit already exists, increase its quantity.
# If the fruit does not exist, add it with the given quantity.
# Run the following code to check if your function works correctly:

# new_inventory = {}
# def add_fruit(inventory,fruit,quantity=0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     if fruit not in inventory:
#         inventory[fruit] = quantity
#
#
#
# add_fruit(new_inventory,"apple",40)
# print(new_inventory["apple"])
# add_fruit(new_inventory,"apple",40)
# print(new_inventory["apple"])
# add_fruit(new_inventory,"banana")
# print(new_inventory)

# Write a function named translator that takes a parameter containing a sentence in English (no punctuation
# and all words in lowercase) and returns that sentence translated to Pirate.
# For example, the sentence “hello there students” should be translated to "avast there swabbies".

def translator(text:str):

    dictionary = {
            "English": ["sir","hotel","student","boy","madam","professor","hello","students"],
            "Pirate": ["matey","fleabag inn","swabbie","matey","proud beauty","foul blaggart","avast","swabbies"]
                  }

    text = text.split(" ")
    text_translated = ""
    # Iterates the split text.
    for word in text:
        #Checks for if the word is in English keys.
        if word in dictionary["English"]:
            #Getting indexes and using index to get from pirate.
            index_of_english = dictionary["English"].index(word)
            text_translated += dictionary["Pirate"][index_of_english]+" "
        else: text_translated += word+" "

    print(text_translated)


# translator("sir you need to get your boy out of the professor room and say hello to our students")


grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
          "Zeynep": [90, 88, 95], "Can": [70, 65, 80]
          }


def average(scores):
    sum =0
    for score in scores:
        sum+=score
    return sum/len(scores)

def getGrades(grade):
    if grade < 60:
        return "F"
    elif grade < 70:
        return "D"
    elif grade < 80:
        return "C"
    elif grade < 90:
        return "B"
    elif grade < 100:
        return "A"
    else:
        return

def report_grades(grades):
    for name in grades:
        avg = average(grades[name])
        print(name, round(avg,1),getGrades(avg))

def topStudent(scores):
    best = None
    for name in scores:
        if best is None or average(scores[name]) >average(scores[best]):
            best = name
    return best

report_grades(grades)
print("En yüksek Ortalama: ",topStudent(grades))