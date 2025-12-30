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
