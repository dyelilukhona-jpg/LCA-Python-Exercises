#Question 1
name = input("What is your name?")
age = input("What is your age?")
print("Hello" , name , "you are" , age , "years old.")

#Question 2
rectangle_length = int(input("What is the length of the rectangle?"))
rectangle_width = int(input("What is the width of the rectangle?"))
area = rectangle_length * rectangle_width
print("The area of the rectangle is" , area)

#Question 3
celsius_temp = float(input("What is the temperature in Celsius?"))
print("The temperature is" , celsius_temp)
farenheit_temp = (celsius_temp * 9/5) + 32
print(round(farenheit_temp, 2) , "degrees Farenheit")

