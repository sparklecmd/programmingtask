# #question1 
# n = int(input("Enter a number: "))
# if n <= 100 or n >= 1:
#     print ("The given number is between 1 and 100")
# #question2
# n2 = int(input("Enter a number : "))
# if n2 %2 == 0:
#     print("The number is even")
# else:
#     print("The number is odd")

# #question3
# n3 = int(input("Enter a number : "))
# if n3 == 1:
#     print("January")
# elif n3 == 2:
#     print("February")
# elif n3 == 3:
#     print("March")
# elif n3 == 4:
#     print("April")
# elif n3 == 5:
#     print("May")
# elif n3 == 6:
#     print("June")
# elif n3 == 7:
#     print("July")
# elif n3 == 8:
#     print("August")
# elif n3 == 9:
#     print("September")
# elif n3 == 10:
#     print ("October")
# elif n3 == 11:
#     print ("November")
# elif n3 == 12:
#     print ("December")
# elif n3 < 1 and n3 > 12: 
#     print ("The number is out of range")

# #question4
# marks= int(input("Enter your marks : "))
# if marks > 80:
#     print("A")
# elif marks < 80 and marks > 60:
#     print("B")
# elif marks < 60 and marks > 50:
#     print("C")
# elif marks < 50 and marks > 45:
#     print("D")
# elif marks < 45 and marks > 25:
#     print("E")
# elif marks < 25:
#     print("F")

# #question5
# n4 = int(input("Enter a number : "))
# if n4 % 7 == 0:
#     print("It is divisible ny 7")
# else:
#     print("It is not divisible by 7")

# #question6
#     a = int(input("Enter first number : "))
#     b = int(input("Enter second number : "))
#     op = input("Enter a operator (+, -, *, /): ")
#     if op == '+':
#         print(a + b)
#     elif op == '-':
#         print(a - b)
#     elif op == '*':
#         print(a * b)
#     elif op == '/':
#         print(a/b)
#     else:
#         print("invalid operator")

# #question 7
# salary = int(input("Enter your salary : "))
# credit = int(input("Enter your credit score : "))
# if salary >= 50000 and credit >= 700:
#     print("You are eligible")
# else:
#     print("You are not eligible")


# #question8
# n = int(input("enter a number : "))
# if n % 3 == 0 and n % 5 == 0:
#     print("FizzBuzz")
# elif n % 5 == 0 and n % 3 != 0:
#     print("Buzz")
# elif n % 3 == 0 and n % 5 != 0:
#     print("Fizz")
# elif n % 3 != 0 and n % 5 != 0:
#     print(n)

# #question9
# char = input("Enter your character : ").lower()
# if char in "aeiou":
#     print(f"{char} is a vowel")
# elif char.isalpha():
#     print(f"{char} is a consonant")
# else:
#     print("Invalid Input")

# #question10
# marks= int(input("Enter your marks : "))
# if marks >= 90 and marks <= 100:
#     print("A")
# elif marks >= 80 and marks <= 89:
#     print("B")
# elif marks >= 70 and marks <= 79:
#     print("C")
# elif marks < 70:
#     print("Fail")


# #question11
# age = int(input("Enter your age : "))
# if age < 13:
#     print("Child")
# elif age >= 13:
#     print("Teenager")
# elif age > 19:
#     print("Adult")

# #question 12
# char = input("Enter a character : ")
# if char.isupper():
#     print("It is uppercase")
# elif char.islower():
#     print("It is lowercase")
# elif char.isdigit():
#     print("It is digit")

# #question13
# color = input("Enter a color (red, yellow, green) : ")
# if color == "red":
#     print("Stop")
# elif color == "yellow":
#     print("Get ready")
# elif color == "green":
#     print("Go")

# #question14
# age = int(input("Enter your age:"))
# exp = int(input("Enter your experience : "))
# if age > 18 and exp >= 2:
#     print("Eligible")
# else:
#     print("Not eligible")

# #question15
# temp = int(input("Enter temp : "))
# if temp > 30:
#     print("It's hot, stay hydrated!")
# elif temp >= 15 and temp <= 30:
#     print("Enjoy the weather!")
# elif temp < 15:
#     print("Its cold, wear warm clothes!")

# #question16
# menu_option = input("Enter your prefered menu option (pizza, burger, pasta) : ")
# if menu_option == "pizza":
#     print("$10")
# elif menu_option == "burger":
#     print("$7")
# elif menu_option == "pasta":
#     print("$8")

# #question17
# height = int(input("Enter your height : "))
# if height == "6":
#     print("Selected")
# elif height != "6":
#     print("Not selected")

# #question18
# age = int(input("Enter your age : "))
# if age >= 18:
#     print("Allowed")
# elif  age < 18:
#     print("Not allowed")

# #question19 
# correct_username = "admin"
# correct_password = "password123"
# username = input("Enter username : ")
# password = input("Enter passowrd : ")
# if username == correct_password and correct_password == password:
#     print("Access Granted")
# else:
#     print("Access Denied")

# #question20 
# month = int(input("Enter month number (1-12) : "))
# winter = [12, 1, 2]
# spring = [3, 4, 5]
# summer = [6, 7, 8]
# autumn = [9, 10, 11]

# if month in winter:
#     print("Winter")
# elif month in spring:
#     print("Spring")
# elif month in summer:
#     print("Summer")
# elif month in autumn: 
#     print("Autumn")
