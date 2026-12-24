empty_tuple = ()
print(type(empty_tuple))

numbers = (1, 2, 3, 4, 5)
print(numbers)

one_element_tuple = (10,)
print(type(one_element_tuple))


fruits = ("Apple", "Banana", "Kiwi")

print(fruits[0])
print(fruits[2])

for fruit in fruits:
    print(fruit)

# fruits[0] = "pear"   # tuples are immutable 



#########################################
# Tuples Unpacking
#########################################


student = ("John", 20, "Tbilisi")
name, age, city = student
print(name)
print(age)
print(city)

students = (("Jane", 23, "Batumi"), ("Anna", 21, "Tbilisi"), ("John", 22, "Kutaisi"))

for name, age, city in students:
#     print(name)
#     print(age)
#     print(city)
    print(f'Name: {name}, Age: {age}, City: {city}')

# second_tuple = students[1]
# name, age, city = second_tuple
# print(name, age, city)