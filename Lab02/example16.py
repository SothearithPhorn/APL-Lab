amount = float(input("Enter top-up amount: "))

while amount <= 0:
    print("Invalid amount. Please enter a positive number.")
    amount = float(input("Enter top-up amount: "))

print("Top-up successful!")
print("Amount:", amount, "KHR")