# lambda expression

# def addition(a,b):
#     return a+b

# print(addition(12,12))

# square = lambda a : a**2

# print(square(12))

# add = lambda x,y : x+y

# print(add(12,15))


# map

# Purpose apply function to every item of an iterable and return a new iterable

# syntax = map(function, iterable)

# a = [1,2,3,4]

# l = []

# for i in a:
#     l.append(i**2)

# print(l)

# def square(x):
#     returnx**2

# a = [1,2,3,4]
# l = map(square,a)
# print(list(l))

# Filter
# purpose - Filter items form an iterable based on condition

# syntax - filter(function,iterable)

# a = [1,2,3,4,5,6]

# l = []

# for i in a:
#     if i%2 == 0:
#         l.append(i)

# print(l)

# zip
# purpose : Combine multiple iterables into pairs of elements.

# syntax = zip(iterable1, iterable2, ....)

name = ["Aditya","Rahlu","Rohit"]
age = [20,21,22]

comb = zip(name, age)

print(dict(list(comb)))

# List comprensions

# a = [1,2,3,4,5,6,7,8,9]

# # l = [i for i in a if i % 2 == 0]
# l = {i:i**2 for i in a if i % 2 == 0}

# print(l)


# Genrator

# def my_genrator():
#     for i in range(5):
#         yield i

# gen = my_genrator()
# print(next(gen))


# sequence = (x*x for x in range(5))

# print(next(sequence))
# print(next(sequence))
# print(next(sequence))


print(list(map(str,[1,2,3])))