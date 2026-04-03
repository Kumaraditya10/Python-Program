# Question 1

# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))

# if a>b:
#     print(f"{a} is greater than {b}")
# elif a==b:
#     print(f"{a} and {b} both are equal")
# else:
#     print(f"{b} is greater than {a}")


# Question 2 & 3

# gen = input("Please enter your gender in character :- ")

# if gen == 'm' or gen == 'M':
#     print("Hello sir how are you")
# elif gen == 'f' or gen == 'F':
#     print("Hello ma'am how are you")
# else:
#     print("wrong input only provide m or f")

# Question 4

# num = int(input("Enter a number : "))

# if num % 2 == 0:
#     print(f"{num} is a even number")
# else:
#     print(f"{num} is a odd number")


# Question 5

# name = input("Enter your name : ")
# age = int(input("Enter your age : "))

# if age >= 18:
#     print(f"{name} You are Eligible to vote")
# else:
#     print(f"{name} You are not Eligible to vote {18 - age} years after you are eligible to vote")

# Question 6

# a = int(input("Please tell your day:- "))

# if a == 1:
#     print("Monday it is")
# elif a == 2:
#     print("Tuesday it is")
# elif a == 3:
#     print("Wednesday it is")
# elif a == 4:
#     print("Thursday it is")
# elif a == 5:
#     print("Friday it is")
# elif a == 6:
#     print("Saturday it is")
# elif a == 7:
#     print("Sunday it is")
# else:
#     print("sorry your input is wrong")

# Question 7

# a = int(input("Please tell your numbers : - "))
# b = int(input("Please tell your numbers : - "))
# c = int(input("Please tell your numbers : - "))

# if a==b and b==c:
#     print("All numbers are equal")
# elif a==b or b==c or c==a:
#     print("Any two number are equal")
# elif a > b and a > c:
#     print(f"{a} is the greatest number")
# elif b > a and b> c:
#     print(f"{b} is the greates number")
# else:
#     print(f"{c} is the greatest number")


# Question 8

# year = int(input("please tell your year:- "))

# if year % 100 == 0 and year % 400 == 0:
#     print("its a leap year")
# elif year % 100 != 0 and year % 4 != 0:
#     print("its a leap year")
# else:
#     print("sorry its not a leap year")

# Question 9

# bill = int(input("please tell your total amount : - "))

# if bill >= 1000 and bill <= 4999:
#     print(f"you got a discount of 10% your final amount is {(bill *90)/100}")

# elif bill >= 5000:
#     print(f"you got a discount of 20% your final amount is {(bill *80)/100}")

# else:
#     print("sorry no discount for you")


# Question 10

char = input("please tell your Alphabet :- ")

if char in "aeiouAEIOU":
    print("its a vowel")
else:
    print("its a consonent")