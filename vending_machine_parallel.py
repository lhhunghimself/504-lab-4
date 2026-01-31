import time
# Note: We are NOT using locks. The code is unprotected.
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
    item = menu[item_name]
    
    if item["stock"] > 0:
        # READ the current stock
        current_stock = item["stock"]
        
        # Simulate some "work like a database query"
        time.sleep(0.0001)
        
        item["stock"] = current_stock - 1
        balance -= item["price"]