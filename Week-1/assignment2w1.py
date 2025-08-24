#Assignment-2 Week-1

# Ask user for details
name = input("Enter your full name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in feet: "))
country = input("Enter your country: ")
nickname = input("Enter your nickname: ")

# Process the inputs
name = name.upper()         # Name in UPPERCASE
nickname = nickname.upper() # Nickname in UPPERCASE
country = country.capitalize()  # Country with first letter Capital
height = round(height, 2)   # Height rounded to 2 decimal places

# Print results
print(f"Hello {name}")
print(f"You are  {age} years old")
print(f"Your height is  {height} feet")
print(f"You are from {country}")
print(f"Your nickname is {nickname}")