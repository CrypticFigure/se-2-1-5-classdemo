"""
Filename:       postigo_matingPairs.py
Coded By:       Sebastian Postigo
Date Submitted: 12/13/26
Objective:      Create set of gerbil pairs with one female and one male from male and female sets
"""

# Creates sets
males = {'Dusty', 'Murphy', 'Olaf', 'Dante', 'Gizmo'}
females = {'Ginger', 'Lily', 'Piper', 'Daisy', 'Elsa'}

# Creates new empty set to add pairs to
pairs = set()

while len(males) > 0: # While male set isn't empty
    # Add tuple with one removed male and removed female to pairs set
    pairs.add((males.pop(), females.pop()))

print(pairs) # Print pairs to console