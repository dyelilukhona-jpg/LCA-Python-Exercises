#Question 1: Basic Function and Calling
def greet(): 
     print("Hello, World!")

greet()

#Question 2: Function With Parameters
def personalized_greeting(name):
    print("Hello," , name)

personalized_greeting("Lukhona")

#Question 3: Function With Return Value
def square(number):
    squared_value= number **2
    return squared_value

result = square(5)
print(result)

#Question 4: Function With Multiple Parameters and Return Value
def rectangle_area(length, width):
    area = length * width
    return area

result = rectangle_area(4, 5)
print(result)

#Question 5: Using a Function as an Argument
def apply_operation(function, number):
   return function(number)

def double(number):
    return number * 2

result = apply_operation(double, 7)
print(result)


result = apply_operation(square, 3)
print(result)




