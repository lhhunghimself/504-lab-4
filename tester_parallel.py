import vending_machine_parallel as vm
import threading

# SETUP: Start with 500 Sodas
vm.menu["soda"]["stock"] = 500
vm.add_money(1000000) 

print(f"--- CONTROL TEST (1 Customer) ---")
print(f"Initial Stock: {vm.menu['soda']['stock']}")

def buy_soda():
    for i in range(500): # Buy 500 times
        vm.dispense_item("soda")

# Create JUST ONE thread
t = threading.Thread(target=buy_soda)
t.start()
t.join()

print(f"Actual Stock:   {vm.menu['soda']['stock']}")