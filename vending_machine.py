# The internal state of the machine
menu = {
    "chips": {"price": 1.50, "stock": 5},
    "soda": {"price": 2.00, "stock": 2},
    "candy": {"price": 1.00, "stock": 0} 
}


balance = 0.0


def add_money(amount):
    global balance
    balance += amount
    print(f"Balance updated: ${balance}")


def dispense_item(item_name):
    global balance
    
    # Check if item exists in menu
    item = menu[item_name] 
    
    if item["stock"] > 0:
        if balance >= item["price"]:
            print(f"Dispensing {item_name}...")
            item["stock"] -= 1
            print("Enjoy your snack!")
        else:
            print("Error: Insufficient funds.")
    else:
        print("Error: Out of stock.")
        
        