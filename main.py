import random
from score import get_score, get_value_occurence
from figure import get_valid_figures

max_round = 3

CHOICES = ["aces", "twos", "threes", "fours", "fives", "sixes", "3 of a kind",
           "4 of a kind", "full house", "small straight", "large straight", "yahtzee", "chance"]
# Kept_dic : list of kept dice, which means the dices that will not be reroll in the next round. If dice is 0, is not kept.
kept_dices = [0]*5
# roll_dices : list with value of the dice roll.
roll_dices = [0]*5

# True = used , False = not used, None = cross off
user_grid = {"aces": False, "twoos": False, "threes": False, "fours": False, "fives": False, "sixes": False, "3 of a kind": False,
             "4 of a kind": False, "full house": False, "small straight": False, "large straight": False, "yathzee": False, "chance": False}

for round_num in range(1, max_round + 1):

    # User take the action to roll the dice
    input(f"Touch any key to roll the dices (round {round_num})")

    # Roll dice results
    roll_dices = [dice if kept else random.randint(
        1, 6) for dice, kept in zip(roll_dices, kept_dices)]

    # Mark which dice has been kept and dices could be reroll
    for value, kept in zip(roll_dices, kept_dices):
        state = "kept" if kept else "reroll"
        print(f"{value} ({state})", end=" ")
    print()

    value_occurence = get_value_occurence(roll_dices)

    valid_figure_dict = get_valid_figures(roll_dices, value_occurence)

    # User action to stop his/her turn before the 3 max round
    CONTINUE = input("Do you want to stop (Y or N)?")

    if CONTINUE == "Y":

        # No figure avalaible the user must cross off and if it's not the start of the
        if (not True in list(valid_figure_dict.values()) and not False in list(user_grid.values())):
            print("You have to cross off a figure")
            print(user_grid)
            crossed_figure_choice = input(
                "Which figure you want to cross off ?")
            user_grid[crossed_figure_choice] = None
        else:
            # choice the figure that user wants to mark
            choices = input("Which figures do you choose ?")
            if (choices not in CHOICES):
                print("The figure does not exist.")
            # check if the user can mark this figure
            elif (user_grid[choices] is not True):
                print(get_score(roll_dices, choices))
                break
            else:
                # the figure is already used
                print("Figure already used")
    elif CONTINUE == "N":
        # user chooses the dices that they want to keep by a one-hot encoder.
        kept_dices = list(
            map(int, input("Which dice will you keep ? (one-hot, ex : 1 0 1 0 0)").split()))
    else:
        # Known limitation : if it misspel the variable CONTINUE, it will count as a new round.
        print("Error : Don't understand the answer ")
