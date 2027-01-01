# Program 1: Arithmetic Operations
a = 20
b = 10

print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)
print("Division =", a / b)

# Program 2: Grade Calculation
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")

# Program 3: Even or Odd
num = 12

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# Program 4: Multiplication Table
num = 5

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# Program 5: Sum of Natural Numbers
n = 5
sum = 0

for i in range(1, n + 1):
    sum = sum + i

print("Sum =", sum)