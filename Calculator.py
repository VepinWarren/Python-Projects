a = float(input("Enter the first number: "))
c = input("Enter the operator: ")
b = float(input("Enter the second number: "))
if c == "+":
    print("Result :",a+b)
elif c == "-":
    print("Result :",a-b)
elif c == "*":
    print("Result :",a*b)
elif c == "/":
    if b != 0:
        print("Result :",a/b)
    else:
        print("Error! division by zero.")
else:
    print("Error! invalid input.")