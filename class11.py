# a = [1,2,3,4,12j,"hello",True,print(),str()]
# you can store anything inside list
# hetrogenous nature

# list can store duplicate elements 

# b = [1,1,1,1,2,2,2,2,3,3,3]

# list is muteable that means you can change anything


# l = [10,20,30,40,50,60]

# print(l[0:3:1])


# reference copy
# a = [10,20,30,40]

# b = a
# b[0] = 100

# print(a)
# print(b)
# # shallow copy
# a = [10,20,30,40]

# b = a.copy()
# b[0] = 100

# print(a)
# print(b)

# Deep Copy

# import copy

# a = [10,20,30,40]

# b = copy.deepcopy(a)

# b[0] = 100

# print(a)
# print(b)


# traversing method 1

# a = [10,20,30,40]

# for i in a:
#     print(i)


# traversing method 2(index)

# a = [10,20,30,40]

# for i in range(len(a)):
#     print(a[i])

help(list)