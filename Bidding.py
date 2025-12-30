print("Welcome to online Bidding !")
def highest_bidder(biding_):
    winner=""
    high = 0
    for bidder in biding_:
        bid_amount = biding_[bidder]
        if bid_amount > high:
            high = bid_amount
            winner = bidder
    print(f"The winner = {winner} \n with a bid of Rs {high}....")
continue_ = True
dict = {}
while continue_:

    name = input("What's the Bidder's name? -> ")
    Bid = int(input("How much do you wanna Bid? Rs -> "))   
    dict[name] = Bid
    print("Is there anyone else participating in the Bid?\n Yes or No")
    ans = input().lower()
    if ans == "no":
        print("\n" * 100)
        continue_ = False
        highest_bidder(dict)
    elif ans == "yes":
        print("\n" * 100)

