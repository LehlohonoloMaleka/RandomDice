# Import random
# Define a function to roll the dice
# Create a dictionary that will have the drawings of the dice

import random

def roll_dice():

    dice_drawing = {
        1: (
            " __________",
            "|          |",
            "|     1    |",
            "|          |",
            "|__________|",
            
            ),

        2: (
            " __________",
            "|          |",
            "|     2    |",
            "|          |",
            "|__________|",
            
            ),

        3: (
            " __________",
            "|          |",
            "|     3    |",
            "|          |",
            "|__________|",
            
            ),

        4: (
            " __________",
            "|          |",
            "|     4    |",
            "|          |",
            "|__________|",
            
            ),    

        5: (
            " __________",
            "|          |",
            "|     5    |",
            "|          |",
            "|__________|",
            
            ),

        6: (
            " __________",
            "|          |",
            "|     6    |",
            "|          |",
            "|__________|",
            
            ), 
            
    }

    roll = input("Roll the dice? (Yes/No): ")

    while roll.lower() == "Yes".lower():
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)

        print("dice rolled: {} and {}".format(dice1, dice2))
        print("\n".join(dice_drawing[dice1]))
        print("\n".join(dice_drawing[dice2]))

        roll = input("Roll again? (Yes/No): ")

roll_dice()