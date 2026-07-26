"""
This script implements the basic score logic

"""
def is_large_straight(dice):
    large_straight = [{1,2,3,4,5},{2,3,4,5,6}] 
    dice_set = set(dice)
    for s in large_straight:
        if s.issubset(dice_set):
            return True
    return False

def is_small_straight(dice):
    small_straights = [{1,2,3,4},{2,3,4,5},{3,4,5,6}]
    dice_set = set(dice)
    for s in small_straights:
        if s.issubset(dice_set):
            return True
    return False

DICE_VALUES = [1,2,3,4,5,6] 
CHOICES = ["aces","twos","threes","fours","fives","sixes","3 of a kind","4 of a kind","full house","small straight","large straight","yahtzee","chance"]

def is_valid_figure(roll_dice : list[int],value_occurrence : list[int],choice : str = None):
        

        match choice:
            case"3 of a kind": 
                return 3 in value_occurrence
            case"4 of a kind":
                return 4 in value_occurrence
            case"full house":
                return 3 in value_occurrence and 2 in value_occurrence
            case"small straight":
                is_small_straight_bool= is_small_straight(roll_dice)
                return is_small_straight_bool
            case"large straight":
                is_large_straight_bool = is_large_straight(roll_dice) 
                return is_large_straight_bool
            case"yahtzee":
                return 5 in value_occurrence
            case"chance":
                return True
            case"aces":
                return value_occurrence[0] > 0
            case"twos":
                return value_occurrence[1] > 0
            case"threes":
                return value_occurrence[2] > 0 
            case"fours":
                return value_occurrence[3] > 0
            case"fives":
                return value_occurrence[4] > 0
            case"sixes":
                return value_occurrence[5] > 0
            case _:
                return False


def compute_score(roll_dice : list[int], value_occurence : list[int] ,choice : str) -> int:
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
        case _ :
            return 0


def get_score(roll_dice : list[int], choice: str) -> int:
    choice = choice.strip().lower()
    value_occurrence = [roll_dice.count(v) for v in DICE_VALUES]
    if choice not in CHOICES:
        print("Error : the figure does not exist")
        return 0
    if not is_valid_figure(roll_dice,value_occurrence,choice):
        print("Error : the choice does not match the intended figure in your dice roll")
        return 0
    return compute_score(roll_dice,value_occurrence,choice)


if __name__=="__main__":

    roll_dice = [2,4,3,3,6]

    print(get_score(roll_dice,choice="threes"))

