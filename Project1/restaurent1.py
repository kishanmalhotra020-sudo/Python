menu ={'burger' :100 , "pizza": 200 , "roll": 100, "fries": 60, "cold drink": 50}
order_item = {}

print("------------MENU-------------")

for item in menu.items():
    print(f"Item = {item[0]}, Price = {item[1]}")

print("-----------------------------")

def user_side():
    user_order = ""

    while user_order != "done":
        user_order = input("Enter your order here = ").lower()
        if user_order == "done".lower():
            print("-----------------------------")
            break

        elif user_order in menu:
            user_quantity = int(input("How many items = "))

            if user_quantity > 0:
                if user_order not in order_item:
                    order_item[user_order] = user_quantity
                    print(f"Order Item = {user_order}, Order Quantity = {user_quantity}")
                    print("-----------------------------")
                else:
                    order_item[user_order] += user_quantity
            else:
                print("Quantity Should Above Zero")

        else:
            print("Order Item Not Available.")
user_side()


bill = 0
amount =0
price = 0

for item, quantity in order_item.items():
    print(f"Order item = {item} , quantity = {quantity}")
    price = menu[item]
    amount= price * quantity
    print("Amount =",amount)
    bill = bill + amount

print("-----------------------------")

print("Final Bill = ", bill)









    
   
