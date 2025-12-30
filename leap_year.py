def is_leap_year(year):
    if year % 400 == 0 or year % 4==0 and year % 100 != 0:
        print("True")
    else:
        print("False")
print("Enter a Year.\nTrue = Leap year.\nFalse = Not a leap Year.")
is_leap_year(int(input()))