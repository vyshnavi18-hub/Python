import random
word=['apple','cherry','aeroplane']
print("Guess the word....letter by letter")
lives = 6
ans = random.choice(word)
blank = ""
for guess in ans:
    blank += "_"
print(blank)
game_over = False
guessed = []
while not game_over:
    user = input("Letter?\n").lower()
    display = ""
    for n in ans:
       if user == n:
         display += n
         guessed.append(n)
       elif n in guessed:
          display += n         
       else:
        display += "_"
    print(display)
    if n not in guessed:
       lives -= 1
       if lives == 0:
          game_over = True
          print("Game Over !!")
    if "_" not in display:
       game_over = True
       print("You Win !!!!")