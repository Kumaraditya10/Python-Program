# a = [10,20,30,40,50]
# sum = 0

# for i in a:
#     sum = sum + i
# print(f"Sum of your list number is {sum}")
# print(f"Avg of your list number is {sum/len(a)}")


# a = [1,45,23,89,45,90,12,36,82]

# max = a[0]
# index = 0

# for i in range(len(a)):
#     if a[i] > max:
#         max = a[i]
#         index = i

# print(f"Your max element is {max} at index {index}")



# a = [1,45,23,89,45,90,12,36,82]

# max = a[0]
# max2 = a[0]
# index = 0
# index2 = 0

# for i in range(len(a)):
#     if a[i] > max:
#         max2 = max
#         max = a[i]
#         index2 = index
#         index = i
#     elif a[i] > max2:
#         max2 = a[i]
#         index2 = i

# print(f"max {max} at {index} and max2 {max2} at {index2}")

# Checking given list is sorted or not

# a = [12,13,14,15,16,17,23,24,25,36,78,90]

# for i in range(len(a)-1):
#     if a[i] < a[i+1]:
#         continue
#     else:
#         print("Your list is not sorted")
# else:
#     print("Your list is sorted")

# a = [10,20,30,40,50]

# for i in range(len(a)-1):
#     a[i],a[i+1] = a[i+1],a[i]

# print(a)

# k = int(input("How many times you want to rotate\n"))
# a = [10,20,30,40,50]

# for i in range(k):
#     for i in range(len(a)-1):
#         a[i],a[i+1] = a[i+1],a[i]

# print(a)

# with extra space

# a = [10,20,30,40,50]
# b = []

# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# print(b)

# without using extra space

a = [10,20,30,40,50]
b = len(a) - 1

for i in range(len(a)//2):
    a[i],a[b] = a[b],a[i]
    b = b - 1
print(a)