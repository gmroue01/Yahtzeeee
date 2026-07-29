""""u
This script contains all the boolean function to detect the figure.

All this function has two type of arguments :

- value_occurrence (list[int]) : the list of value dice occurence from the roll dice.
- roll_dice (list[int]) : the list of roll dice value.

"""
CHOICES = ["aces", "twos", "threes", "fours", "fives", "sixes", "3 of a kind",
           "4 of a kind", "full house", "small straight", "large straight", "yahtzee", "chance"]


def is_aces(value_occurrence: list[int]):
    return value_occurrence[0] > 0


def is_twos(value_occurrence: list[int]):
    return value_occurrence[1] > 0


def is_threes(value_occurrence: list[int]):
    return value_occurrence[2] > 0


def is_fours(value_occurrence: list[int]):
    return value_occurrence[3] > 0


def is_fives(value_occurrence: list[int]):
    return value_occurrence[4] > 0


def is_sixes(value_occurrence: list[int]):
    return value_occurrence[5] > 0


def is_3_of_a_kind(value_occurrence: list[int]):
    return 3 in value_occurrence


def is_4_of_a_kind(value_occurrence: list[int]):
    return 4 in value_occurrence


def is_full_house(value_occurrence: list[int]):
    return 3 in value_occurrence and 2 in value_occurrence


def is_yahtzee(value_occurrence: list[int]):
    return 5 in value_occurrence


def is_chance():
    return True


def is_large_straight(dice):
    large_straight = [{1, 2, 3, 4, 5}, {2, 3, 4, 5, 6}]
    dice_set = set(dice)
    for s in large_straight:
        if s.issubset(dice_set):
            return True
    return False


def is_small_straight(dice):
    small_straights = [{1, 2, 3, 4}, {2, 3, 4, 5}, {3, 4, 5, 6}]
    dice_set = set(dice)
    for s in small_straights:
        if s.issubset(dice_set):
            return True
    return False


def is_valid_figure(figure: str, roll_dice: list[int], value_occurence: list[int]):

    if figure not in CHOICES:
        return "Error : this figure does not exist"

    match figure:
        case "aces":
            return is_aces(value_occurence)
        case "twos":
            return is_twos(value_occurence)
        case "threes":
            return is_threes(value_occurence)
        case "fours":
            return is_fours(value_occurence)
        case "fives":
            return is_fives(value_occurence)
        case "sixes":
            return is_sixes(value_occurence)
        case "3 of a kind":
            return is_3_of_a_kind(value_occurence)
        case "4 of a kind":
            return is_4_of_a_kind(value_occurence)
        case "full house":
            return is_full_house(value_occurence)
        case "small straight":
            return is_small_straight(value_occurence)
        case "large straight":
            return is_large_straight(value_occurence)
        case "yahtzee":
            return is_yahtzee(value_occurence)
        case "chance":
            return is_chance()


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
