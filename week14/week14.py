import turtle
# drawer = turtle.Turtle()
# wn = turtle.Screen()

# 1) Using the text file studentdata.txt write a program that calculates the average grade for
# each student, and print out the student’s name along with their average grade.

# infile = open("studentdata.txt","r")

# for line in infile:
#     values = line.split()
#     name = values[0]
#     scores = []
#     for i in range(1,len(values)):
#         scores.append(int(values[i]))
#     average = sum(scores)/len(scores)

    # print(name," Average:",average)
    # print(name+"/ min:",min(scores),"max",max(scores))

mystery = open("mystery.txt","r")
def mysterydrawer(t):
    for line in mystery.readlines():
        line = line.strip()
        if line == "UP":
            t.penup()
        elif line == "DOWN":
            t.pendown()
        else:
            coords= line.split()
            t.goto(int(coords[0]),int(coords[1]))


# wn.exitonclick()

# mysterydrawer(drawer)


def createandwritefile():
    r = open("numbers.txt","a+")
    numbers= []
    for i in range(5):
        numbertowrite= input("Enter a number: ")
        numbers.append(str(numbertowrite))

    r.write(str(numbers))
    sum =0
    for i in numbers:
        sum = sum + int(i)
    print(sum)


# createandwritefile()

def pythoncounter(text,target):
    text = open(text,"r")
    count=0
    for line in text:
        for word in line.split():
            word = word.strip(".,?!;:()^")
            if word == target:
                count+=1
    text.close()
    return count
# result = pythoncounter("python_text.txt","Python")
# print(result)



def alphabetical_order(file):
    r = open(file,"r")
    listed = []

    for line in r:
        line = line.strip()
        listed.append(line)
    listed.sort()
    new_file_to_write = open("sorted.txt","w")
    new_file_to_write.write(str(listed))
# alphabetical_order("students.txt")

def remove_blanks(source,destination):
    r = open(source,"r")
    w = open(destination,"w")

    for line in r.readlines():
        if line.strip() != "":
            w.write(line)
    r.close()
    w.close()

# remove_blanks("messy.txt","edited.txt")
# alphabetical_order("students.txt")


def filter_even(filename):
    file = open(filename,"r")

    for line in file.readlines():
        num = int(line.strip())
        if num%2==0:
            print(line)
        else:
            pass

    file.close()
filter_even("values.txt")
