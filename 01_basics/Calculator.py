# Basic Python Calculator

print("PYTHON CALCULATOR")

num1 = float(input("enter first number"))
num2 = float(input("enter second number"))
operator = input("enter operator(+,-,*,/):")

if operator == "+":
  result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Cannot divide by zero"
else:
    result = "Invalid operator"

print("Result:", result)

  
