# for i in range(10,41,1):
#     # print("How are you")
#     print(i)

# for i in range(-10,21,1):
#     print(i)



# for i in range(34,4,-1):
#     print(i)


# for i in range(5,51,5):
#     print(i)

# n = int(input("Tell the number you want table of :-"))

# for i in range(n,(n*10)+1,n):
#     print(i)


# Practice Questions

# Question 1 

# n = int(input("Enter a number : "))

# for i in range(n):
#     print(f"{i+1} Hello World")

# Question 2

# n = int(input("Enter a number : "))

# for i in range(1,n+1):
#     print(i)

# Question 3

# n = int(input("Enter a number : "))

# for i in range(n,0,-1):
#     print(i)

# Question 4

# n = int(input("Enter a number : "))

# s = 0

# for i in range(1,n+1):
#     s = s + i
# print(f"your sum is {s}")

# M 2

# n = int(input())

# sum = n * (n + 1) // 2
# print(sum)


# Question 5

# n = int(input("Enter a number : "))

# fact = 1

# for i in range(1,n+1):
#     fact = fact * i

# print(f"your factorial is {fact}")


# Question 6

# n = int(input("Enter a number : "))

# even_sum = 0
# odd_sum = 0

# for i in range(1,n+1):
#     if i%2 == 0:
#         even_sum += i
#     else:
#         odd_sum += i
# print(f"Hello your even sum is {even_sum} and odd sum is {odd_sum}")


# Question 7

# n = int(input("Enter a number :- "))

# for i in range(1,n+1):
#     if n % i == 0:
#         print(i)


# Queston 8

a = int(input("tell your value :- "))
b = int(input("tell your exponent :- "))


power = a
for i in range(b-1):
    power = power * a

print(f"After power your answer is {power}")

# n = int(input("give your number (prime check):- "))
# count = 0 

# for i in range(1,n+1):
#     if n % i == 0:
#         count = count + 1

# if count == 1:
#     print("your number is a unity number")
# elif count == 2:
#     print("your number is prime")
# else:
#     print("your number is composite")


# n = int(input("give your number (prime check):- "))


# for i in range(2,n):
#     if n % i == 0:
#         print("sorry your number is composite")
#         break

# else:
#     print("your number is prime")