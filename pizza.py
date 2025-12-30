print("Order your Pizza !")
size =input("Enter the size of your pizza? S,M,or L? ")
if size == "Y":
    bill = 100
elif size == "M":
    bill = 200
elif size == "L":
    bill = 300
else:
    print("Please enter the size correctly !")
toppings = input("Wanna Add Extra Toppings? Y or N ? ")
if toppings == "Y":
    if size == "S":
        bill += 20
    elif size == "M":
        bill += 50
    else:
        bill += 70
cheese = input("Wanna Add Extra Cheese? Y or N ? ")
if cheese == "Y":
    if size == "S":
        bill += 10
    elif size == "M":
        bill += 20
    else:
        bill += 30
print(f"Total Bill = Rs {bill}")
