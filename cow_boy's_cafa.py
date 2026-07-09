menu = {'Pizza': 40,
        'pizza': 40,
        'Pasta': 50,
        'pasta': 50,
        'Burger': 60,
        'burger': 60,
        'Salad': 70,
        'salad': 70,
        'Coffee': 80,
        'coffee': 80    
        }

print("Welcome to CowBoy's cafa")

print("Pizza : Rs.40\nPasta : Rs.50\nBurger :60\nSalad : Rs.70\nCoffee :Rs.80")

order_total=0 #80+70=150

item_1=input("enter the name of item you want to order :- ")

if item_1 in menu:
    order_total += menu[item_1]# 0 + 50
    print(f"Your item {item_1} has been added to your order")
    
else:
    print(f"Order item {item_1} is not avaialable yet!")
    
another_order = input ("Do you want to add another item? (Yes/No)  ")

if another_order== "yes":
    item_2 = input("Enter the name or secound item = ")
    
    if item_2 in menu :
        order_total += menu[item_2]
        print(f"Item {item_2} has been added to order")
    
    else:
        print(f"Ordered item {item_2} is not avaialable!")

print(f"The total amount of items to pay is {order_total}")
        
    