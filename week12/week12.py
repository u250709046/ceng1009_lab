import string


# 1) You are given two lists:
list1 = [1, 2, 3, 4]
list2 = ["Red", "Green", "Black"]
# Write a Python function that combines these two lists into a single list and prints the
# final list.

def combine_both(list1,list2):
    finalList = list1+list2
    print(finalList)
# combine_both(list1,list2)

# 2) Given two lists:
list_a = [1, 2, 3, 4, 5]
list_b = [3, 4, 5, 6, 7]
# Write a Python function that checks each element in list_a and prints the elements
# that also appear in list_b.

def check_for_both(list_a,list_b):
    final_list = []
    for i in range(len(list_a)):
        counter = list_b.count(list_a[i])
        if counter >0:
            final_list.append(list_a[i])
    return final_list

# print(check_for_both(list_a,list_b))

# 3) A list is called a palindrome if it reads the same backward as forward.
# For example: [1, 2, 3, 2, 1]
# Write a Python function that takes a list as input and prints “Palindrome” if the list is
# the same when reversed, otherwise prints “Not Palindrome”

def polyndrom_list_checker(list):
    reverse_list = list[::-1]
    if reverse_list == list:
        print("Polyndrome")
    else: print("Not Polyndrome")
# polyndrom_list_checker([1,2,3,2,1])

# 4) Write a Python function named second_largest(lst) that returns the second largest
# number in a list.
# The function should:
# First find the largest number in the list using max().
# Then loop through the list and find the largest number that is NOT equal to the first maximum.
# Return that number as the second largest.
# Example:
# Input: [10, 3, 8, 10, 2]
# Output: 8
# (because the largest number is 10, and the second largest is 8)

def second_largest(list):
    maximum = max(list)
    second_max = 0
    list1 = list[:]
    for i in range(len(list)):
        if list[i] == maximum:
            list1.remove(maximum)
    print(max(list1))

# second_largest([15, 3, 8, 10, 2,11,15,15])

# 5) Write a Python function named filter_range(lst) that takes a list of numbers and
# returns a new list containing only the numbers that fall between 10 and 50 (inclusive).

def filter_range(lst):
    final_lst = []
    for item in lst:
        if item >=10 and item<=50:
            final_lst.append(item)
    return final_lst
# print(filter_range([15,9,10,50,49,51]))

def conjuction(str1,str2):
    finalstr=""
    for i in range(len(str1)):
        finalstr +=str1[i]
        finalstr += str2[i]
    print(finalstr)


# conjuction("ABC","123")

def factorial(n):
    sum =1
    for i in range(1,n+1):
        sum *= i
    return sum

# print(factorial(5))

def isArmstrong(n):
    sum = 0
    for char in str(n):
        sum += factorial(int(char))
    return sum == n
# print(isArmstrong(145))

total =0
score = 0
counter = 0
passed = 0
failed = 0

score = int(input("Enter your score: "))
while score != -1:
    if score >0:
        total+= score
        counter+= 1
        if score >=60:
            passed+=1
        else:
            failed+=1
        score = int(input("Enter your score: "))
    else:
        score = int(input("Enter your score: "))
        continue
if counter==0:
    print("No numbers entered")
else:
    print("Average: ",(total/counter))
    print("Passed: ",passed)
    print("Failed: ",failed)


