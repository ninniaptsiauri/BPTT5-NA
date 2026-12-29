############################################
# Conditional Constructs - if, else
############################################
temperature = 12

if temperature >= 30:
    print("It's hot today")
else:
    print("It's not hot today")

print("after if")

if temperature >= 30:
    print("It's hot today")
if temperature < 30:
    print("It's not hot today")




############################################
# if, elif, else
############################################

score = 93

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")

if score >= 60:
    print("D")
elif score >= 70:
    print("C")
elif score >= 80:
    print("B")
elif score >= 90:
    print("A")
else:
    print("F")


age = 17
has_id = True

if age >= 18 and has_id:
    print("You can vote")
else:
    print("You cannot vote")

print (True and True)
print(True and False and True)
print(False and False)


print(True or True)
print(True or False and False)
print(False or False)

is_admin = False
is_moderator = True

if is_admin or is_moderator:
    print("You can edit the post")
else:
    print("You cannot edi the post")


print(not True)
print(not False)

is_raining = True

print(not is_raining)

if not is_raining:
    print("You can go outside")
else:
    print("You cannot go outside")



name = input("What is your name? ")

if not name:
    print("Please enter your name")
else:
    print(f"Hello, {name}")


############################################
# Logical Operators Priorities
############################################
# 1. not 
# 2. and
# 3. or


age = 18
country = "GE"
has_ticket = True
       
if age >= 18 and country == "GE" or country == "UK" and has_ticket: # True or False = True 
    print("You can go")
else:
    print("You cannot go")

if age >= 18 and (country == "GE" or country == "UK") and has_ticket:
    print("you can go")
else:
    print("you cannot go")



############################################
# Nested conditions
############################################

age = 20
has_id = True
has_ticket = True

if age >= 18:
    if has_id and has_ticket:
        print("You can enter")
    else:
        print("You cannot enter")
else:
    print("You are underage")


# # bad example
# if age >= 18 and has_id and has_ticket:
#     print("You can enter")




age = 20
has_id = True
has_ticket = True

if age >= 18:
    if has_ticket:
        if has_id:
            print("You can enter")

        else:
            print("You have not an id")

    else:
        print("You have not a ticket")

else:
    print("You are underage")


