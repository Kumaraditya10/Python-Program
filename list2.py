# Linear search

# a = [23,67,123,1,54,7,98,45,23,13,6,68]
# search = 6

# for i in range(len(a)):
#     if a[i] == search:
#         print(f"element is found at index {i}")
#         break
# else:
#     print("sorry no such element exist")

# Binary Search

# a = [12,14,16,23,25,34,37,45,48,59,68,70]
# search = 48

# start = 0
# last = len(a)-1
# mid = (start + last) // 2

# while start <= last:
#     if a[mid] == search:
#         print(f"element found at index {mid}")
#         break
#     elif a[mid] < search:
#         start = mid + 1
#         mid = (start + last) // 2
#     elif a[mid] > search:
#         start = md - 1
#         mid = (start + last) // 2
# else:
#     print("sorry no such element exist")


# Bubble Sort

# a = [56,234,23,24,46,6878,9,674,52,3,12,13,368]

# for j in range(len(a)-1):
#     for i in range(len(a)-1):
#         if a[i] > a[i+1]:
#             a[i],a[i+1] = a[i+1],a[i]
# print(a)


# Selection Sort

a = [56,234,23,24,46,6878,9,674,52,3,12,13,368]

for j in range(len(a)-1):
    j = i+1
    min = i
    for k in range(len(a)-1):
        if a[k] < a[min]:
            min = k

    a[i],a[min] = a[min],a[i]
print(a)