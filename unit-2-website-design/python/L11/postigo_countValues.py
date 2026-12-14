"""
Filename:       postigo_countValues.py
Coded By:       Sebastian Postigo
Date Submitted: 12/13/26
Objective:      Determine number of unique values in user-inputted dictionary
"""

# Prompts user for number of dictionary entries (int)
entries = int(input("How many entries to add? "))

dictionary = {}

# Loops once for each # of entries
for i in range(0,entries):
    # Prompts user for key string and value int
    key = input("Key: ")
    value = int(input("Value (int): "))

    # Adds key-value pair to dictionary
    dictionary[key] = value

values = []

# Iterates through each key in the dictionary
for key in dictionary:
    # If the value isnt already in the values list
    if dictionary[key] not in values:
        values.append(dictionary[key]) # Add it to the list
    
    # Print the key-value pair with f-strings
    print(f"{key} {dictionary[key]}")

# Print the amount of values in the values table (only unique)
print(f"There are {len(values)} unique values in the dictionary")