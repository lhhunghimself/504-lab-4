import vending_machine_parallel as vm
import threading

# SETUP: Reset to 500 Sodas
vm.menu["soda"]["stock"] = 500

print(f"\n--- STRESS TEST (5 Parallel Customers) ---")
print(f"Initial Stock: {vm.menu['soda']['stock']}")

def buy_soda():
    for i in range(100): # Each customer buys 100 (Total 500)
        vm.dispense_item("soda")

customers = []
# Create 5 Customers running AT THE SAME TIME
for i in range(5):
    t = threading.Thread(target=buy_soda)
    customers.append(t)
    t.start()

# Wait for them to finish
for t in customers:
    t.join()

print(f"Actual Stock:   {vm.menu['soda']['stock']}")