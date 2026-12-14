"""
Filename:       postigo_intersect.py
Coded By:       Sebastian Postigo
Date Submitted: 12/13/26
Objective:      Printed sorted key-value pairs shared by two dictionaries
"""

# Dictionaries to compare
dict1 = {"red":3, "blue":5, "green":3, "yellow":1, "purple":2, "orange":1}
dict2 = {"yellow":1, "blue":2, "orange":1, "red":1, "green":3, "purple":4}

shared_keys = []

# Iterates through each color key in first dictionary
for color in dict1:
    if color in dict2:                      # If that color is in the second dictionary
        if dict1[color] == dict2[color]:    # And they share the same value
            shared_keys.append(color)       # Add it to the shared keys list

shared_keys.sort() # Sorts shared keys alphabetically

# Prints each shared key and corresponding value to console
for key in shared_keys:
    print(f"{key} {dict1[key]}")