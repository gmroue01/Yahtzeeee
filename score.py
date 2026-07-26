"""
This script implements the basic score logic

"""
def is_large_straight(dice):
    large_straight = [{1,2,3,4,5},{2,3,4,5,6}] 
    dice_set = set(dice)
    for s in large_straight:
        if s.issubset(dice_set):
            return True,list(s)
    return False,[]

def is_small_straight(dice):
    small_straights = [{1,2,3,4},{2,3,4,5},{3,4,5,6}]
    dice_set = set(dice)
    for s in small_straights:
        if s.issubset(dice_set):
            return True, list(s)
    return False,[]

DICE_VALUES = [1,2,3,4,5,6] 
CHOICES = ["aces","twos","threes","fours","fives","sixes","3 of a kind","4 of a kind","full house","small straight","large straight","yahtzee","chance"]

def figure_correctness(roll_dice : list[int],choice : str = None):


    if choice not in CHOICES:
        return "Error : the figure does not exist"
    else:

        score = 0
        value_occurrence = []


        for v in DICE_VALUES:
            value_occurrence.append(roll_dice.count(v))

        if choice.strip().lower() == "3 of a kind":
            return 3 in value_occurrence
        elif choice.strip().lower() == "4 of a kind":
            return 4 in value_occurrence
        elif choice.strip().lower() == "full house":
            return 3 in value_occurrence and 2 in value_occurrence
        elif choice.strip().lower() == "small straight":
            is_small_straight_bool, small_straight_list = is_small_straight(roll_dice)
            return is_small_straight_bool
        elif choice.strip().lower() == "large straight":
            is_large_straight_bool,large_straight_list = is_large_straight(roll_dice) 
            return is_large_straight_bool
        elif choice.strip().lower() == "yahtzee":
            return 5 in value_occurrence
        elif choice.strip().lower() == "chance":
            return True
        elif choice.strip().lower() == "aces":
            return value_occurrence[0] > 0
        elif choice.strip().lower() == "twos":
            return value_occurrence[1] > 0
        elif choice.strip().lower() == "threes":
            return value_occurrence[2] > 0 
        elif choice.strip().lower() == "fours":
            return value_occurrence[3] > 0
        elif choice.strip().lower() == "fives":
            return value_occurrence[4] > 0
        elif choice.strip().lower() == "sixes":
            return value_occurrence[5] > 0
        else:
            return False

if __name__=="__main__":

    roll_dice = [2,4,3,3,6]

    print(figure_correctness(roll_dice,choice="large straight"))

