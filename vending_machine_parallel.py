import time
# Note: We are NOT using locks. The code is unprotected.

def dispense_item(item_name):
    global balance
    item = menu[item_name]
    
    if item["stock"] > 0:
        # SIMULATE A "CONTEXT SWITCH" (Busy Server)
        # This tells Python: "Pause here and let another user run for a microsecond."
        time.sleep(0) 
        
        # The logic
        item["stock"] -= 1
        balance -= item["price"]
    # We removed prints because printing 100,000 lines would crash the console!