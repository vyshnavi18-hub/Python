import random
print("Rock, Paper & Scissors!")
user = int(input("Choose 0 for Rock, 1 for Paper and 2 for Scissors"))
print("You choose: ")
print(user)
comp = random.randint(0,2)
print("Computer choose: ")
print(comp)
if user > 3 and user < 0:
    print("Invalid Input!")
elif user == comp:
    print("Draw!")
elif user == 0 and comp == 1:
    print("You loose!")
elif user == 0 and comp == 2:
    print("You win!")
elif user == 1 and comp == 0:
    print("You Win!")
elif user ==1 and comp == 2:
    print("You Lose!")
elif user == 2 and comp == 0:
    print("You lose!")
elif user == 2 and comp == 1:
    print("You Win!")
