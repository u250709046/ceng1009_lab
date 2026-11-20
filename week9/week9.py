import math
import string
from operator import index


# 1) Now write the function is_odd(n) that returns True when n is odd and False
# otherwise.

def is_odd(num):
    return num % 2 == 1

# 2) 3 criteria must be taken into account to identify leap years:
# - The year is evenly divisible by 4;
# - If the year can be evenly divided by 100, it is NOT a leap year, unless;
# - The year is also evenly divisible by 400. Then it is a leap year.
# Write a function that takes a year as a parameter and returns True if the year is a
# leap year, False otherwise.

def is_leap_year(year):
    if year % 100 == 0:
        if year % 400 == 0:
            return True
        else:
            return False
    if year % 400==0:
        return True
    elif year % 4==0:
        return True
    else:
        return False

# print(is_leap_year(2040))

# 3)Write a function print_triangular_numbers(n) that prints out the first n triangular
# numbers. A call to print_triangular_numbers(5) would produce the following output:

def print_triangular_numbers(n):
    for i in range(1, n+1):
        print(i,i*(i+1)//2)

# print_triangular_numbers(5)

#4) Write a function, is_prime, that takes a single integer argument and returns True
# when the argument is a prime number and False otherwise.

def is_prime(x):

    for a in range(2,x):
        if x % a == 0:
            print(a)
            return False
        else:
            return True
# print(is_prime(3516874631354))

#5) Write a function that reverses its string argument.
def reverse(text):
    text2 = text[::-1]
    print(text2)

# reverse("Hello World")

# 6) Write a function that removes all occurrences of a string from another string.

def remove_occurenses(text,wantedtext):
    return text.replace(wantedtext,"")



# print(remove_occurenses("Bana bir muz al","muz"))

# Write a function that implements a substitution cipher. In a substitution cipher one
# letter is substituted for another to garble the message. For example A -> Q, B -> T, C
# -> G etc. your function should take two parameters, the message you want to
# encrypt, and a string that represents the mapping of the 26 letters in the alphabet.
# Your function should return a string that is the encrypted version of the message.

def encrypt(text):
    alphabet = string.ascii_lowercase
    reverse_alphabet = string.ascii_lowercase[::-1]
    for char in text:
        if char not in alphabet:
            text = text.replace(char," ")
        else:
            index = alphabet.index(char)
            text = text.replace(char,reverse_alphabet[index])
    return text

print(encrypt("obje asd"))

# 8) Write a function called remove_dups that takes a string and creates a new string by
# only adding those characters that are not already present. In other words, there will
# never be a duplicate letter added to the new string.

def remove_dups(text):

    result = ""
    for char in text:
        if char not in result.lower():
            result += char
    return result


# print(remove_dups("batuhan"))




