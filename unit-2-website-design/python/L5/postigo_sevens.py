"""
Filename:       postigo_sevens.py
Coded By:       Sebastian Postigo
Date Submitted: 12/1/26
Description:    Plays a game of lucky sevens until the pot is empty
"""

import random # Importants random module to generate random numbers

def main():
    # Prompts the user for starting money integer
    money = int(input("How many dollars to put in the pot (integer)? "))

    # Variables that will be used to keep track of roll number and max money
    rolls = 0
    max_money = money

    while money > 0: # Repeat until pot is empty
        rolls += 1 # Increments roll count

        # Generates two random dice rolls, 1-6
        roll1 = random.randint(1,6)
        roll2 = random.randint(1,6)

        # If they add to 7, add $4, if not, subtract $1
        if roll1 + roll2 == 7:
            money += 4
        else:
            money -= 1

        # Update max_money if the current pot is greater
        if money > max_money:
            max_money = money

        # Prevent money from going negative
        if money < 0:
            money = 0

    # Prints to the user the amount of rolls and max amount in the pot using f-strings
    print(f"It took {rolls} rolls to empty the pot")
    print(f"There was a max of ${max_money} in the pot")

main()