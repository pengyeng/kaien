# main.py

from calculate import calculate

# Ask for the user's name first
user_name = input("Please enter your name: ")
print(f"Hello, {user_name}! Let's do some calculation.\n")

# Get input numbers from the user
first_num = float(input("Enter first number: "))
second_num = float(input("Enter second number: "))

# Call the function from calculated.py
result = calculate(first_num, second_num)

# Print the personalized result
print(f"\n{user_name}, the sum of {first_num} and {second_num} is: {result}")
