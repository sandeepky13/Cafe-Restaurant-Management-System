menu={
    'Pasta':50,
    'Mashala Tea':50,
    'Burger':30,
    'Coffee':50,
    'Pizza':70
}

print("Welcome to My Restaurent ")
print("-----------------------")
print("      Menu Chart")
print("-----------------------")
print(" Pasta:50 Rs\n","Mashala Tea:50 Rs\n","Burger:30 Rs\n","Coffee:50 Rs\n","Pizza:70 Rs")
order_total=0
item_1=input("Enter the name of item you want to order=")
if item_1 in menu:
    order_total+=menu[item_1]
    print(f"Your item {item_1} has been added to your first order")
else:
    print("This is not available in my restaurant")
another_order=input("Do you want to add another item? (Yes/No)=")
if another_order =="Yes":
    item_2=input("Enter the second item=")
    if item_2 in menu:
        order_total+=menu[item_2]
    else:
        print(f"This {item_2} is not available in my restaurant")

print(f"The total amount of item to pay is {order_total} Rs")
