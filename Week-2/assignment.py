# Function to create a greeting card
def make_card(name="User", age=0, message="Have a good day"):
    # Ask the user for their name and age
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    
    # Return the greeting message
    return f"Hello {name} ({age} Years old)!\n{message}!"

# Call the function and print its return value
card = make_card()
print(card)
