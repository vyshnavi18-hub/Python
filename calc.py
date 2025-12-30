def add(n1,n2):
    return n1 + n2
def sub(n1,n2):
    return n1 - n2
def mul(n1,n2):
    return n1 * n2
def div(n1,n2):
    return n1//n2
def calculator():
    cal = {"+" : add, "-" : sub, "*" : mul, "/" : div}
    n1 = float(input("Enter the 1st num =  "))
    choice = True
    while choice:
        n2 = float(input("Enter the 2nd num =  "))
        op = input("Enter the operation to be performed\n + -> Addition.\n - -> Subtraction.\n * -> Multiplication.\n / -> Division.\n")
        result = (cal[op](n1,n2))
        print(result)
        ask = input("Wanna continue type y for yes and n for no...").lower()
        if ask == "y":
            n1 = result
        else:
            choice = False
            print("\n" * 100)
            calculator()
calculator()