#Question 1: Using a for loop with a list
fruits = ["banana", "kiwi", "apple", "grape", "dragonfruit"]

for fruit in fruits:
  print(fruit)

#Question 2: Using a while loop for a countdown
countdown = 5
while countdown > 0:
  print(countdown)
  countdown -= 1

#Question 3: Using a for loop with range()
for square in range(1, 11):
  print(square ** 2)

#Question 4: Using a Random Module
import random

colors = ["violet", "red", "pink", "orange", "green"]
for i in range(3):
    print(random.choice(colors))

#Question 5: Creating and Using a Custom Module
import math_operations as math_op

while True:
    print("\n--- Simple Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")
    
    choice = input("Select an operation (1-5): ")

    if choice == '5':
        print("Closing Calculator. Goodbye!")
        break 
    
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print(f"Result: {math_op.add(num1, num2)}")
    elif choice == '2':
        print(f"Result: {math_op.subtract(num1, num2)}")
    elif choice == '3':
        print(f"Result: {math_op.multiply(num1, num2)}")
    elif choice == '4':
        print(f"Result: {math_op.divide(num1, num2)}")
    else:
        print("Invalid choice, please try again.")


