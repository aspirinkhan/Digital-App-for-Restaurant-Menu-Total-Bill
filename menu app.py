menu = {
    "Pizza": 40,
    "Burger":50,
    "Drink":60,
    "Fries":50,
    "Pasta":50,
}

print("Welcome to our restruant")
print("Pizza : 40\nBurger : 50\nDrink : 60\nFries : 50\nPasta : 50")

order_total = 0

item_1 = input("Enter your order you want us to serve you: ")
if item_1 in menu:
    order_total += menu[item_1]
    print("Your order has been added to your cart")
else:
    print("Order{item_1} is currently unavailable")

another_item =input ("Anything else you want to order: (Yes/No) ")
if another_item == "Yes":
    item_2 = input("Enter your second item = ")
    if item_2 in menu:
     order_total += menu[item_2]
     print("Your order",{item_2},"has been added to your cart")
else:
    print("Your added item is currently unavailable")

print("Total amount you have to pay is:",order_total)











 


        

