import math

list = [96,92,3,"hello",True,4,76]

list.append("apple")
list.append(76)
list.insert(3,"cat")
list.insert(0,99)
# print(list.index("hello"))
# print(list.count(76))
list.remove(76)

list.pop(list.index(True))
# print(list)

# 2) Write a function sum_of_squares(xs) that computes the sum of the squares of the
# numbers in the list xs. For example, sum_of_squares([2, 3, 4]) should return 4+9+16
# which is 29:

def sum_of_squares(numbers):
    sum = 0
    for number in numbers:
        sum += pow(number,2)
    print(sum)

# sum_of_squares([1,2,3,4,5])

# 3) Sum up all the even numbers in a list

def sum_even_numbers(numbers):
    sum = 0
    for number in numbers:
        if number % 2 == 0:
            sum += number
        else:
            pass
    print(sum)

# sum_even_numbers([1,2,3,4,5])

# 4) Count how many words in a list have length 5.

def word_counter(sentences):
    counter = 0
    for item in sentences:
        if len(item) == 5:
            counter += 1

    print(counter)
# word_counter(["hello","my","name","is","fred","aasda"])

# 5) Sum all the elements in a list up to but not including the first even number.

def sum_upto_even_numbers(numbers):
    sum = 0
    for number in numbers:
        if number % 2 == 0:
            print(number)
            break
        else : sum+=number

    print(sum)

# sum_upto_even_numbers([1,7,3,4,5])

# 6) Count how many words occur in a list up to and including the first occurrence of the
# word “sam”.

def modified_word_counter(sentences):
    counter = 0
    for item in sentences:
        if item == "sam":
            counter += 1
            break
        else : counter += 1
    print(counter)

# modified_word_counter(["helloooo","sasaasda","sam","asdasdawd","awfgdhfgh",5454,"sam"])

# 7) Write a function replace(s, old, new) that replaces all occurrences of old with new in a
# string s:

def replace(s,old,new):
    new_text = s.split(old)
    return new.join(new_text)

# print(replace("I love spam! Spom is my favorite food. Spom,spom,spom,yum!","om","am"))

def find_max(numbers):
    max = 0
    for number in numbers:
        if number > max:
            max = number
        else:
            pass
    return max

# print(find_max([15,25,36,47,89]))

