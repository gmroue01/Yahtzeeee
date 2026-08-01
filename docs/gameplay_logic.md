This section describes all the game function logic.


## `get_roll_dice()` :

This function implements the roll dice.

**`roll_dice`** is a list of 5 integers, included between 1 and 6.

The function returns is according to the **kept dice** list.

**`kept_dice`** is a one-hot encoder that indicate which dice the user will roll in the next round.

`1` means *the user keeps this dice* and `0` means *the user does not keep the dice*.


