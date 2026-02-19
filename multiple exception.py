try:
    num1, num2 = eval(input("enter two numbers, separated by a comma : "))
    result = num1 / num2
    print("Result is ", result)

except ZeroDivisionError:
    print("Division by zero is erro ")

except SyntaxError:
    print("comma is missing. Enter number separated by comma like this 1,2")

except:
    print("Wrong input")

else:
    print("no exceptions")
finally:
    print("This will execute no matter what ")