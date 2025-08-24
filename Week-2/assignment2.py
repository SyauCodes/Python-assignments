# Global variable: your wallet balance
wallet = 100  # Starting with $100

def spend_money():
    global wallet  
    print("Current wallet balance: Nrs", wallet)
    
    # Local variable: cost of the item
    item_cost = float(input("Enter the amount you spent: Nrs"))
    print("You bought something costing: Nrs", item_cost)
    
    # Update the wallet balance
    wallet -= item_cost
    print("Wallet balance after spending: Nrs", wallet)
print("Starting wallet balance: Nrs", wallet)
spend_money()

# Show final wallet balance
print("Final wallet balance: Nrs", wallet)
