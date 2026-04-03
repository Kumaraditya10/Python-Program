# a = 0

# while a < 10:
#     print(a)
#     a = a + 1

# b = 10

# while b >= 0:
#     print(b)
#     b = b - 1

# for i in range(1,11):
#     break
#     print(i)


# a = 1

# while a <= 10:
#     print(a)
#     a = a + 1


# for i in range(1,11):
#     if i == 6:
#         continue
#     print(i)

# for i in range(1,6):
#     if i == 8:
#         break
#     print(i)
# else:
#     print("no break executed")




# Practice Question

# Question 1

# a = int(input("Please tell your number :- "))

# while a > 0:
#     print(a % 10)
#     a = a // 10

# Question 2

# a = int(input("Please tell your number :- "))
# s = 0

# while a > 0:
#     s = s + a % 10
#     a = a // 10
# print(f"your digit sum is {s}")


# Question 3

# a = int(input("Please tell your number :- "))
# rev = 0

# while a > 0:
#     rev = rev * 10 + a % 10
#     a = a // 10
# print(f"your number is {rev}")


# Question 4

# a = int(input("Please tell your number :- "))
# copy = a
# rev = 0

# while a > 0:
#     rev = rev * 10 + a % 10
#     a = a // 10

# if rev == copy:
#     print("Yes, Your number is palindrome")
# else:
#     print("Sorry, Your number is not palindrome")


# Question 5

a = 5
dup = a

square = a**2

count = 0

while a > 0:
    count = count + 1
    a = a // 10

extract = square % (10**count)

if extract == dup:
    print("Your number is automorphc")
else:
    print("Sorry not an automorphic number")