num1 = float(input("enter first number:"))
op = str(input("enter operator:"))
num2 = float(input("enter second number:"))
op2 = str(input("2nd operator:"))
num3 = float(input("enter third number:"))

if op == "+" and op2 == "+":
    print(num1 +num2 + num3)
elif op ==  "-" and op2 == "-":
    print(num1 - num2 - num3)
elif op == "*" and op2 == "*":
    print(num1 * num2 * num3)
elif op == "/" and op2 == "/":
    print(num1/num2/num3)
elif op == "+" and op2 == "-":
    print(num1 + num2 - num3)
elif op == "-" and op2 == "+":
    print(num1 - num2 + num3)
elif op == "*" and op2 == "+":
    print(num1 * num2 + num3)
elif op == "+" and op2 == "*":
    print(num1 + num2 * num3)
elif op == "/" and op2 == "+":
    print(num1 / num2 + num3)
elif op == "+" and op2 == "/":
    print(num1 + num2 / num3)
elif op == "-" and op2 == "*":
    print(num1 - num2 * num3)
elif op == "*" and op2 == "-":
    print(num1 * num2 - num3)
elif op == "/" and op2 == "*":
    print(num1 / num2 * num3)
elif op == "*" and op2 == "/":
    print(num1 * num2 / num3)
else:
    print("invalid operator")
