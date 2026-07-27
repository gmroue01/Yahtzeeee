import random
from score import get_score

max_round = 3


# Kept_dic : list of kept dice, which means the dices that will not be reroll in the next round. If dice is 0, is not kept.
kept_dices = [0]*5
# roll_dices : list with value of the dice roll.
roll_dices = [0]*5


user_grid = {"aces": None,"twoos": None ,"threes": None,"fours":None,"fives":None,"sixes": None,"3 of a kind": None,"4 of a kind": None , "full house": None, "small straight": None, "large straight": None,"yathzee": None, "chance": None}

for round_num in range(1, max_round + 1):
    input(f"Touch any key to roll the dices (round {round_num})")

    roll_dices = [dice if kept else random.randint(
        1, 6) for dice, kept in zip(roll_dices, kept_dices)]

    for value, kept in zip(roll_dices, kept_dices):
        state = "kept" if kept else "reroll"
        print(f"{value} ({state})", end=" ")
    print()

    CONTINUE = input("Do you want to stop (Y or N)?")

    if CONTINUE == "Y":
        choices = input("Which figures do you choose ?")
        print(get_score(roll_dices, choices))
        break
    elif CONTINUE == "N":
        kept_dices = list(
            map(int, input("Which dice will you keep ? (one-hot, ex : 1 0 1 0 0)").split()))
    else:
        # Known limitation : if it misspel the variable CONTINUE, it will count as a new round.
        print("Error : Don't understand the answer ")
