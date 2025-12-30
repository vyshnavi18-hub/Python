print("Wanna know if u can ride ROLLER-COASTER?")
height = int(input("Enter your height = "))
weight = float(input("Enter your weight = "))
if height > 150:
    if weight > 50:
        print("Go take a ride!!!")
    else:
        print("Gain weight and come to ride this!!")
else:
    print("Too short can't afford ur height in this ride!!")