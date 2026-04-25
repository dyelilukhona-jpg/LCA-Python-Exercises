#Question 1: Creating and Modifying Lists
fruits = ["apple", "banana", "cherry", "strawberry"]
print(fruits)

fruits.append("mango")
print(fruits)

fruits.insert(0, "kiwi")
print(fruits)

fruits.remove("cherry")
print(fruits)

#Question 2: List Operations
numbers = [1, 2, 3, 4, 5]
print(numbers)

squared_numbers = [num ** 2 for num in numbers]
print(squared_numbers)

total_sum = sum(numbers)
print(total_sum)

average = total_sum / len(numbers)
print(average)

#Question 3: Creating and Modifying Dictionaries
countries = {
              "USA": "Washington, D.C", 
              "France": "Paris", 
              "Japan": "Tokyo", 
              "South Africa": "Pretoria"
            } 
print(countries)

countries["Germany"] = "Berlin"
print(countries)

countries["South Africa"] = "Cape Town"
print(countries)

del countries["USA"]
print(countries)

#Question 4: Dictionary Operations
fruit_colors = {
    "apple": "red",
    "orange": "orange",
    "banana": "yellow",
    "grape": "green",
    "blueberry": "blue"
          } 

for fruit in fruit_colors:
    print(fruit)

for color in fruit_colors.values():
    print(color)

for fruit, color in fruit_colors.items():
    print(f"The {fruit} is {color}")

print(fruit_colors.get("grape"))



