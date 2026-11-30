"""
Filename:       averagePostigo.py
Coded By:       Sebastian Postigo
Date Submitted: 11/30/26
Description:    Averages test scores from user input
"""

# Prompts the user for the number of tests they'll input
# Stored as an integer
numTests = int(input("How many tests? "))

# Creates a total score variable that will store the total of all test scores
totalScore = 0

# Loops once for each test score from numTests
for i in range(0,numTests):
    # Prompts the user for their score as an integer, adds it to total score
    totalScore += int(input("Enter integer score: "))

# Divide total score by number of test scores to give average
average = totalScore/numTests

# Prints average to user, rounding to nearest integer
print("The average is ", round(average))