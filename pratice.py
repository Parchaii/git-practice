#Hello Welcome TO My First Python Program
#This Is The Most Basic Calculator Program In Python
num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))
UserInput = input("Choose an operation (+, -, *, /): ")

if UserInput == "+":
    print(num1 + num2)
elif UserInput == "-":
    print(num1 - num2)
elif UserInput == "*":
    print(num1 * num2)
elif UserInput == "/":
    print(num1 / num2)
else:
    print("Invalid Input")