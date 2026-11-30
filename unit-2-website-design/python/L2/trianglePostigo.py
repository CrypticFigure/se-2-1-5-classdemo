"""
Filename:       trianglePostigo.py
Coded By:       Sebastian Postigo
Date Submitted: 11/30/26
Description:    Calculates triangle area based on user-inputed dimensions
"""

# Prompts user for triangle base and casts string to a float
base = float(input("Triangle Base: "))
# Does the same for triangle height
height = float(input("Triangle Height: "))

# Calculates triangle area based on base and height
area = 0.5 * base * height

# Rounds area value to 3 decimal points, prints to terminal
print(round(area, 3))