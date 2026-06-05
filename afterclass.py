import random

def roll_dice():
    roll = random.randint(1, 6)
    if roll == 6:
        print("You have rolled 6, you can start the game")
    else:
        print("You did not get 6, roll again.")
    print("Probability of rolling 6 is :", 1/6)

roll_dice()