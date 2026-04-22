#Question 1: Arithmetic and Assignment Operators
x = 10
y = 5
x += 3
y *= 2
result = x / y
print(result)

#Question 2: Comparison and Logical Operators
a = 10
b = 4
c = 15
a > b 
(b % 2 == 0 and c <= a) 
final_condition = (a > b) or (b % 2 == 0 and c <= a) 
print(final_condition)

#Question 3: Conditional Statements
score = int(input("Enter your score (0-100): "))
if score >= 90:
    print("Grade: A")
elif score >= 80: 
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade:D")
else:
    print("Grade: F")

#Question 4: Combining Operators and Conditionals
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
operator = input("Enter the operator (+, -, *, /): ")

result = None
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
      print("Error: Division by zero is not allowed.")
else:
    print("Error: Invalid operator")
print("Result:", result)
