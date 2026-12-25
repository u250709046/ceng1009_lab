# def divide(a, b):
#     try:
#         print("Başlıyor")
#         result = a / b
#         print("Sonuç:", result)
#     except ZeroDivisionError:
#         print("Sıfıra bölünemez!")
#     print("Bitti")
#
# # divide(10,4)
# # divide(5,0)
#
# # 2)Write a function named readposint that uses input to prompt the user for a
# # positive integer. If the user enters something that cannot be converted to an integer
# # (for example "abc" or "3.5"), or an integer that is not positive, the function should print
# # a warning and ask again. When a valid value is entered, the function should return it.
# # Use a try/except statement that catches only ValueError.
#
# def readposint():
#     while True:
#         text = input("Enter a positive integer: ")
#         try:
#             a = int(text)
#             if a >0:
#                 return a
#             else:
#                 print(a, "is not a positive integer")
#         except ValueError:
#             print(text, "is not an integer,Try again.")
#
# # readposint()
#
# # 3) Write a function calculate(text) that takes a string such as "12 + 4" (a number, a
# # space, an operator, a space and a number) and returns the result. The supported
# # operators are +, -, * and /. In the following cases the function should return a
# # message instead of a result:
#
# def calculate(text):
#     parts = text.split()
#     result = 0
#     if len(parts)!=3:
#         return "Hatalı ifade"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             result = a + b
#         elif op == "-":
#             result = a - b
#         elif op == "*":
#             result = a * b
#         elif op == "/":
#             result = a / b
#         else:
#             return "Bilinmeyen işlem"
#
#     except ValueError:
#         return "not a number"
#     except ZeroDivisionError:
#         return "Can not divide by zero"
#     return result
#
# while True:
#     text = input("Enter a positive integer:(q for exit) ")
#     if text == "q":
#         break
#     print("Result:", calculate(text))
#

def process(data, index):
    try:
        value = data[index]
        result = 100 / value
    except IndexError:
        print("Geçersiz indeks")
    except ZeroDivisionError:
        print("Sıfıra bölme")
    else:
        print("Sonuç:", result)
    finally:
        print("İşlem tamam")

nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)

prices = {"elma": 10, "muz": 15, "armut": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}

def totalCost(prices,cart):
    total = 0

    for item in cart:
        try:
            quantity = int(cart[item])
            total += quantity * prices[item]
        except KeyError:
            print("The key is not found")
        except ValueError:
            print("Invalid cart item")

    return total

print(totalCost(prices, cart))
