###############################
# String Indexing
###############################

word = "Python"
print(word[0])
print(word[1])
print(word[-1])
# print(word[10])
print(word[-1])


###############################
# String Slicing
###############################

text = "Python Programming"
print(text[0:6])
print(text[0:8])
print(text[-11:-1])
print(text[-11:])
print(text[7:])
print(text[::2])
print(text[::3])
print(text[::-1])

text2 = text[:]
print(text2)

word = "Python"
print(id(word))
print(word)

word += " Programming"
print(id(word))
print(word)


###############################
# String Methods
###############################

txt = "     Python is a programming language     "
txt = txt.upper()
print(txt)

print(txt.lower())

print(txt.title())
print(txt.capitalize())

print(txt)
print(txt.strip())
print(txt.lstrip())
print(txt.rstrip())

print(txt.strip().title())

text = "I love Java"
text = text.replace("Java", "Python")
print(text)

txt = "Python is a programming Python language"
print(txt.find('Python'))
print(txt.find('is'))
print(txt.find('Java'))

print(txt.split())

print(txt.index('P'))
print(txt.index('o'))

print(txt.count('P'))

print(txt.index('?'))

print('Hello', 'World')

text = "Python is a programming 'Java' language"
text1 = 'Python is a programming "Java" language'


###############################
# F-String 
###############################

name = input("What's your name? ")
age = int(input("How old are you? "))
# print("Hello", name, "You are", age, "years old")
print(f'Hello, {name}. You are {age} years old')

num1 = 10
num2 = 20

print(f"{num1} + {num2} = {num1 + num2}")

name = "Alice"
age = 20

msg = "Name: {}, Age: {}".format(name, age)
print(msg)

print(f'{12.34367890:.3f}')
print(f'{0.85:.1%}')


# import re

# text = "My contact is 555-123-4567."
# pattern = r"\d{3}-\d{3}-\d{4}"

# 0 
# 1
# 0000000
# 1111111

# 00000000 00000000 00000000 00000000