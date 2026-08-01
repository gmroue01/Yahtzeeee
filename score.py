"""
This script implements the basic score logic

"""
from figure import is_valid_figure


DICE_VALUES = [1, 2, 3, 4, 5, 6]
CHOICES = ["aces", "twos", "threes", "fours", "fives", "sixes", "3 of a kind",
           "4 of a kind", "full house", "small straight", "large straight", "yahtzee", "chance"]


def compute_score(roll_dice: list[int], value_occurence: list[int], choice: str) -> int:
    match choice:
        case "3 of a kind" | "4 of a kind" | "chance":
            return sum(roll_dice)
        case "full house":
            return 25
        case "small straight":
            return 30
        case "large straight":
            return 40
        case "yahtzee":
            return 50
        case "aces":
            return value_occurence[0]
        case "twos":
            return value_occurence[1]*2
        case "threes":
            return value_occurence[2]*3
        case "fours":
            return value_occurence[3]*4
        case "fives":
            return value_occurence[4]*5
        case "sixes":
            return value_occurence[5]*6
        case _:
            return 0


def get_score(roll_dice: list[int], choice: str) -> int:
    choice = choice.strip().lower()
    value_occurrence = [roll_dice.count(v) for v in DICE_VALUES]
    if choice not in CHOICES:
        print("Error : the figure does not exist")
        return 0
    else:
        return compute_score(roll_dice, value_occurrence, choice)


def get_value_occurence(roll_dice: list[str]):
    return [roll_dice.count(v) for v in range(1, 7)]


def update_score(user_score: int, roll_dice: list[int], user_grid: dict):
    choices = input("Which figures do you choose ?")
    if (choices not in CHOICES):
        input("The figure does not exist. Rewrite again")
        
    # check if the user can mark this figure
    elif (user_grid[choices] is not True):
        user_score += get_score(roll_dice, choices)
        user_grid[choices] = True
    else:
        # the figure is already used
        print("Figure already used")

    return user_score, user_grid
