"""
This script implements the basic score logic

"""
from figure import is_valid_figure


DICE_VALUES = [1, 2, 3, 4, 5, 6]
CHOICES = ["aces", "twos", "threes", "fours", "fives", "sixes", "3 of a kind",
           "4 of a kind", "full house", "small straight", "large straight", "yahtzee", "chance"]


def get_valid_figures(roll_dice: list[int], value_occurrence: list[int]):
    valid_figure_dict = {
        "aces": False,
        "twos": False,
        "threes": False,
        "fours": False,
        "fives": False,
        "sixes": False,
        "3 of a kind": False,
        "4 of a kind": False,
        "full house": False,
        "small straight": False,
        "large straight": False,
        "yahtzee": False,
        "chance": False
    }
    for figure in list(valid_figure_dict.keys()):
        valid_figure_dict[figure] = is_valid_figure(
            figure, roll_dice, value_occurrence)

    return valid_figure_dict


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
    valid_figure_dict = get_valid_figures(roll_dice, value_occurrence)
    print(valid_figure_dict)
    if valid_figure_dict[choice] == False:
        print("Error : your figure choice is not possible")
        return 0
    else:
        return compute_score(roll_dice, value_occurrence, choice)


if __name__ == "__main__":

    roll_dice = [4, 4, 3, 3, 3]
    value_occurrence = [roll_dice.count(v) for v in DICE_VALUES]
    print(get_valid_figures(roll_dice, value_occurrence))
