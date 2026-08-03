import random


def get_roll_dice(roll_dice: list[int], kept_dice: list[int]):
    """
    This function return user's roll dice.

    Args : 

        roll_dice (list[int]) : a list that contains the value of each die rolled.
        kept_dice  (list[int]) : a one-hot list that tells which dice will be kept in the next roll.

    Returns:
        list[int] : the new roll dice. 
    """

    return [dice if kept else random.randint(1, 6) for dice, kept in zip(roll_dice, kept_dice)]
