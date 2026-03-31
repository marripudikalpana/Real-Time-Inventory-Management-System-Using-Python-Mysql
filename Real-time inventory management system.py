# INVENTORY MANAGEMENT SYSTEM
# OWNER & USER
# WITH TOTAL REVENUE AND ITEMIZED PROFIT

items = []
prices = []
costs = []

users = []

cart_item = []
cart_qty = []

total_revenue = 0
item_profit = []   # profit per item sold

owner_user = "owner"
owner_pass = "123"

print("===== INVENTORY MANAGEMENT SYSTEM =====")

while True:
    print("\n1. Owner")
    print("2. User")
    print("3. Exit")
    role = input("Select Role: ")

    # ---------------- OWNER SECTION ----------------
    if role == "1":
        u = input("Owner Username: ")
        p = input("Owner Password: ")

        if u == owner_user and p == owner_pass:
            while True:
                print("\n--- OWNER MENU ---")
                print("1. Add Item")
                print("2. Remove Item")
                print("3. Update Item")
                print("4. View Inventory")
                print("5. View Users")
                print("6. Itemized Profit")
                print("7. Total Revenue")
                print("8. Exit")

                ch = input("Enter choice: ")

                if ch == "1":
                    name = input("Item name: ")
                    cp = int(input("Cost price: "))
                    sp = int(input("Selling price: "))
                    items.append(name)
                    costs.append(cp)
                    prices.append(sp)
                    item_profit.append(0)
                    print("Item added")

                elif ch == "2":
                    rm = input("Item to remove: ")
                    if rm in items:
                        i = items.index(rm)
                        items.pop(i)
                        costs.pop(i)
                        prices.pop(i)
                        item_profit.pop(i)
                        print("Item removed")
                    else:
                        print("Item not found")

                elif ch == "3":
                    up = input("Item to update: ")
                    if up in items:
                        i = items.index(up)
                        prices[i] = int(input("New selling price: "))
                        print("Item updated")
                    else:
                        print("Item not found")

                elif ch == "4":
                    print("\n--- INVENTORY ---")
                    for i in range(len(items)):
                        print(items[i], "Price:", prices[i], "Cost:", costs[i])

                elif ch == "5":
                    print("\n--- USERS ---")
                    for u in users:
                        print(u)

                elif ch == "6":
                    print("\n--- ITEMIZED PROFIT ---")
                    for i in range(len(items)):
                        print(items[i], "Profit:", item_profit[i])

                elif ch == "7":
                    print("TOTAL REVENUE =", total_revenue)

                elif ch == "8":
                    break
        else:
            print("Invalid Owner Login")

    # ---------------- USER SECTION ----------------
    elif role == "2":
        uname = input("Enter your name: ")
        users.append(uname)

        cart_item.clear()
        cart_qty.clear()

        while True:
            print("\n--- USER MENU ---")
            print("1. Add Cart")
            print("2. Remove Cart")
            print("3. Modify Cart")
            print("4. View Cart")
            print("5. Billing")
            print("6. Exit")

            ch = input("Enter choice: ")

            if ch == "1":
                item = input("Item name: ")
                qty = int(input("Quantity: "))
                if item in items:
                    cart_item.append(item)
                    cart_qty.append(qty)
                    print("Added to cart")
                else:
                    print("Item not available")

            elif ch == "2":
                item = input("Item to remove: ")
                if item in cart_item:
                    i = cart_item.index(item)
                    cart_item.pop(i)
                    cart_qty.pop(i)
                    print("Removed from cart")
                else:
                    print("Item not found")

            elif ch == "3":
                item = input("Item to modify: ")
                if item in cart_item:
                    i = cart_item.index(item)
                    cart_qty[i] = int(input("New quantity: "))
                    print("Cart updated")
                else:
                    print("Item not found")

            elif ch == "4":
                print("\n--- CART ---")
                for i in range(len(cart_item)):
                    print(cart_item[i], "Qty:", cart_qty[i])

            elif ch == "5":
                bill = 0
                for i in range(len(cart_item)):
                    index = items.index(cart_item[i])
                    bill += prices[index] * cart_qty[i]

                    # calculate profit correctly
                    profit = (prices[index] - costs[index]) * cart_qty[i]
                    item_profit[index] += profit

                total_revenue += bill
                print("TOTAL BILL =", bill)

            elif ch == "6":
                break

    elif role == "3":
        print("Thank you!")
        break
