#This will print Frizz for the number divisible by 3 , Buzz for the number divisible by 5 and Frizz-Buzz for the number which is divisible by both 3 & 5.
for number in range(1, 101):
    if number % 3 == 0:
        print("Frizz")
        if number % 3 == 0 and number % 5 == 0:
            print("Frizz-Buzz")
    elif number % 5 == 0:
        print("Buzz")
        if number % 3 == 0 and number % 5 == 0:
            print("Frizz-Buzz")
    else:
        print(number)
