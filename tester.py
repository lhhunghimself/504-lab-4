import vending_machine as vm


print("--- Vending Machine Booting Up ---")


# Test 1: User puts in money
print("\n[Action] Inserting $5.00...")
vm.add_money(5.0)


# Test 2: User buys a Soda


print("\n[Action] Selecting 'Soda'...")
vm.dispense_item("Soda") 


# Test 3: Check change
print(f"\n[Result] Final Change Returned: ${vm.balance}")
