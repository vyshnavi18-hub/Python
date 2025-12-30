import random
print("Fli[p a Coin ?")
ans = input("Y or N ?")
if ans == "Y" or ans == "y":
    res = random.randint(0, 1)
    if res == 0:
        print("Heads !")
    else:
        print("Tails")
elif ans =="N" or ans == "N":
    print("Okay ! BYE_BYE !")
else:
    print("Enter either Y or N to proceed with the game !")