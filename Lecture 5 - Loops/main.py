###############################################
# While Loop
###############################################

count = 0

while count < 5: # 0 1 2 3 4
    print(count)
    count += 1  


count = 5

while count > 0:
    print(count)
    count -= 1
    

password = ""
tries = 0

while password != "Python" and tries < 3:
    password = input("Enter the password: ")
    tries += 1

if password != "Python" and tries == 3:
    print("You used all your tries")
else:
    print("You entered the password correctly")


age = -1

while age < 0 or age > 120:
    age = int(input("Enter your age: "))

print(f"Your age is {age}")


count = 0

while count < 5:
    text = input("Enter a text: ")

    if text == "exit":
        print("Exiting...")
        break

    count += 1


i = 0 # 1, 2, 3, 4, 5, 6
total = 0 # 0 + 1 + 2 + 3 + 4 + 5

while i <= 5:
    total += i
    i += 1

print(total)


while True:
    txt = input("Enter a text: ")

    if txt == "exit":
        print("Exiting...")
        break



i = 0

while i < 5:
    i += 1
    if i == 3:
        continue
    print(i)
    


###############################################
# Nested While
###############################################

row = 1

while row <= 4:
    col = 1 
    while col <= 3:
        print("*", end=" ")
        col += 1
    print()
    row += 1

# * * * 
# * * *
# * * *
# * * *




###############################################
# For Loop
###############################################

print("y" in "python")

for character in "Python":
    print(character)


for i in range(5): # 0 1 2 3 4
    print(i)

for i in range(5, 11):
    print(i)

for i in range(5, 11, 2):
    print(i)

for i in range(10, 4, -2):
    print(i)


total = 0

for i in range(1, 6):
    total += i

print(total)


for i in range(1, 6):
    if i == 3:
        break
    print(i)


for i in range(1, 6):
    if i == 3:
        continue
    print(i)



###############################################
# Nested For
###############################################

for row in range(4): # 0 1 2 3
    for col in range(3): # 0 1 2
        print("*", end=" ")
    print()


for i in range(1, 10): # 1 2 3 4 5 6 7 8 9
    for j in range(1, 10): # 1 2 3 4 5 6 7 8 9
        # print(f"i - {i}, j - {j}")
        print(f"{i} * {j} = {i * j}")
    print()