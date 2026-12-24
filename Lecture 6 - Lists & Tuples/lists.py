empty_lst = []
empty_lst = list()
print(empty_lst)
print(type(empty_lst))


numbers = [1, 2, 3, 4, 5, 6]
print(numbers)

names = ["John", "Jane", "Anna", "George"]
print(names)

mixed_lst = [1, 2.5, "John", True, 4, "Anna", False]
print(mixed_lst)


####################################
# List Indexing & Slicing
####################################

lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(lst[0])
print(lst[-1])
print(lst[2])
print(lst[10])

print(lst[0:5])
print(lst[5:])
print(lst[5:-1])
print(lst[:5])
print(lst[::2])
print(lst[::-1])



####################################
# Lists are mutable
####################################

name = "John"
print(id(name))

name = name.lower()
print(id(name))

fruits = ["apple", "banana", "pear"]
print(fruits)
print(id(fruits))

fruits[0] = "kiwi"
print(fruits)
print(id(fruits))




####################################
# Add to list
####################################

nums = [1, 2, 3]
nums.append(True)
print(nums)

nums.insert(0, "Hello")
print(nums)

nums1 = [4, 5, 6]
nums.extend([8, 9])
nums.extend(nums1)
print(nums)
print(nums1)


####################################
# Remove from lists
####################################

fruits = ["Apple", "Banana", "Pear"]
print(fruits)

fruits.remove("Banana")
print(fruits)

removed_item = fruits.pop()
print(removed_item)
print(fruits)

removed_item = fruits.pop(0)
print(removed_item)

fruits.clear()
print(fruits)

del fruits
print(fruits)




####################################
# List Methods and Functions
####################################

nums = [1, 5, 9, 8, 13, -2, 5, 7, 4, 10, 11, 7, 9]

print(len(nums))
print(min(nums))
print(max(nums))
print(sum(nums))
print(nums.count(5))
print(nums.count("Hello"))
print(nums.index(5))

nums.sort()
print(nums)

nums.sort(reverse=True)
print(nums)

nums.reverse()
print(nums)

nums = sorted(nums)
print(nums)

nums = sorted(nums, reverse=True)
print(nums)





####################################
# Shallow Copy
####################################

a = [1, 2, 3]
b = a
print(id(a))
print(id(b))

b.append(4)
print(b)
print(a)



####################################
# Deep Copy
####################################

import copy

a = [1, 2, 3]
b = copy.deepcopy(a)

print(id(a))
print(id(b))

b.append(5)
print(b)
print(a)



####################################
# Loops with Lists
####################################


fruits = ["Apple", "Banana", "Kiwi"]

for fruit in fruits:
    print(fruit)


lst = []

for i in range(1, 11):
    lst.append(i)

print(lst)




####################################
# List Comprehensions
####################################

lst = [num for num in range(1, 11)]
print(lst)

lst = [i ** 2 for i in range(1, 11)]
print(lst)