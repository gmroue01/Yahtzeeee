import random
from score import get_score, get_value_occurence, update_score
from figure import get_valid_figures
from yahtzee_grid import generate_yahtzee_grid


max_round = 3

CHOICES = ["aces", "twos", "threes", "fours", "fives", "sixes", "3 of a kind",
           "4 of a kind", "full house", "small straight", "large straight", "yahtzee", "chance"]


user_grid = {"aces": False, "twoos": False, "threes": False, "fours": False, "fives": False, "sixes": False, "3 of a kind": False,
             "4 of a kind": False, "full house": False, "small straight": False, "large straight": False, "yathzee": False, "chance": False}

user_score = 0


while True:

    # True = used , False = not used, None = cross off

    # Kept_dic : list of kept dice, which means the dices that will not be reroll in the next round. If dice is 0, is not kept.
    kept_dices = [0]*5
    # roll_dices : list with value of the dice roll.
    roll_dices = [0]*5
    print("New Round !!!")
    print(generate_yahtzee_grid(user_grid))
    for round_num in range(1, max_round + 2):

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

        if (round_num < max_round):
            # User action to stop his/her turn before the 3 max round
            CONTINUE = input("Do you want to stop (Y or N)?")
        else:
            CONTINUE = "Y"
            print("This the final round, the final roll baby !!!!")

        if CONTINUE == "Y":
            # No figure avalaible the user must cross off and if it's not the start of the
            if (not True in list(valid_figure_dict.values()) and not False in list(user_grid.values())):
                print("You have to cross off a figure")
                crossed_figure_choice = input(
                    "Which figure you want to cross off ?")

                if crossed_figure_choice not in CHOICES:
                    crossed_figure_choice = input(
                        "Which figure you want to cross off ?")

                user_grid[crossed_figure_choice] = None
            else:
                user_score, user_grid = update_score(
                    user_score, roll_dices, user_grid)
                break
        elif CONTINUE == "N":
            # user chooses the dices that they want to keep by a one-hot encoder.
            kept_dices = list(
                map(int, input("Which dice will you keep ? (one-hot, ex : 1 0 1 0 0)").split()))
            if (len(kept_dices) != 5):
                # user chooses the dices that they want to keep by a one-hot encoder.
                kept_dices = list(
                    map(int, input("Which dice will you keep (rewrite again, we need to have five)? (one-hot, ex : 1 0 1 0 0)").split()))

        else:
            # Known limitation : if it misspel the variable CONTINUE, it will count as a new round.
            print("Error : Don't understand the answer ")


