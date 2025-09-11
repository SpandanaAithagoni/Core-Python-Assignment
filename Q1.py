def calculate(items):
    if not items:
        print("Your cart is empty.")
        return 0
    
    total= sum(items.values())
    
    if len(items) > 5:
        discount = total * 0.10
        total-= discount
    
    return total

items = {'Laptop': 50000, 'Headphones': 2000, 'Mouse': 500, 'Keyboard': 1500}

total = calculate(items)
print("Total Price:", int(total))
