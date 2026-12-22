############################################
# try / except
############################################
try:
    number1 = int(input("Enter number 1: "))
    number2 = int(input("Enter number 2: "))

    result = number1 / number2

    print(result)

except:
    print("Something went wrong")



# print("after the result")
# print("after the result")
# print("after the result")
# print("after the result")


# try:
#     for i in range(100000000):
#         print(i)
# except:
#     print("Something went wrong")


# for i in range(1000000000):
#     print("after exception")


############################################
# multiple excepts
############################################


try:
    num1 = float(input("Enter number 1: "))
    num2 = float(input("Enter number 2: "))
    # open('file.txt')
    result = num1 / num2
    print(result)

except ZeroDivisionError:
    print("You can't divide by zero")
except ValueError:
    print("Please enter a number")
except Exception as e:
    print(e)


print("after the result")


try: 
    num = int(input("Enter a number: "))
    if num == 0:
        raise ValueError("You can't enter zero")

except ValueError as e:
    print(e)



############################################
# try, except, else, finally
############################################


try:
    num1 = int(input("Enter number 1: "))
    num2 = int(input("Enter number 2: "))

    result = num1 / num2
    print(result)
except Exception as e:
    print(e)
else:
    print("Everything is fine")
finally:
    print("The code is done")