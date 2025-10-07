# Program to perform addition, subtraction, multiplication, and division of two numbers

# Input: Get two numbers from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Addition
sum_result = num1 + num2

# Subtraction
diff_result = num1 - num2

# Multiplication
product_result = num1 * num2

# Division (with zero check)
if num2 != 0:
    division_result = num1 / num2
else:
    division_result = "Undefined (division by zero)"

# Output: Display the results
print("Addition result:", sum_result)
print("Subtraction result:", diff_result)
print("Multiplication result:", product_result)
print("Division result:", division_result)