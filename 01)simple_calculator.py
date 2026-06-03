# Simple calculator
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
print("Addition of a & b is: ", a+b)
print("Substracton of a & b is: ", a-b)
print("Multiplication of a & b is: ", a*b)
if (b!=0):
    print("Division of a & b is: ", a/b)
else:
    print("Division by zero is not allowed")