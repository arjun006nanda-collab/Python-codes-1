#hello world
print("Hello world")

#swap two
a=10
b=15
print("Before swapping",a,b)
temp=a
a=b
b=temp
print("After swapping",a,b)

#datatype
name = "Doom"
age= 42
salary= 10.5

print(name)
print(type(name))

print(age)
print(type(age))

print(salary)
print(type(salary))

#decimal to binary
num=int(input("enter decimal number:"))
binary=bin(num)
print("binary:",binary)

#binary to hexa
num=int(input("enter decimal number:"))
binary=bin(num)
print("binary:",binary)

#bitwise
a = 10
b = 4
print("AND:", a & b)
print("OR:", a | b)
print("XOR:", a ^ b)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)

#calculator using operator
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
# Arithmetic Operators
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
# Relational Operators
print("Greater than:", a > b)
print("Less than:", a < b)
print("Equal:", a == b)
print("Not equal:", a != b)
# Logical Operators
print("AND:", a > 0 and b > 0)
print("OR:", a > 0 or b > 0)
print("NOT:", not(a > 0))
# Assignment Operator
c = a
c += b
print("Assignment:", c)
# Bitwise Operators
print("Bitwise AND:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)
