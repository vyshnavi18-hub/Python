print("Welcome to the Treasure Hunut !")
step = input("There's a cross-road. Wanna go Left or Right ? ")
if step == "right" or step == "Right":
    print("Oops You fell into a manhole safe jouney time travelling to Blackhole !\n Game over")
elif step == "left" or step == "Left":
    res = input("There's a River. Wanna swim or wait for the boat ?")
    if res == "Swim" or res == "swim":
        print("Crocodile ate you RIP !")
    elif res == "wait" or res == "Wait":
        door = input("There's 3 Doors infront of you choose wisely ! Red? Blue? or Green? ")
        if door == "red" or door == "Red":
            print("You are deep fried !")
        elif door == "Blue" or door == "blue":
            print("YAY ! Treasure Unlocked !")
        else:
            print("Eww Something's slimy ! That's rotten Green slime ! Game over !")