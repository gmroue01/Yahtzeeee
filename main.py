import random



max_round = 3
current_round= 0

while current_round < max_round:
    
    roll = input(f"Tap any keyboard key to roll a dice {current_round + 1}")

    roll_dices = random.sample(range(1,7),5)
    print(roll_dices)
    current_round += 1
    



