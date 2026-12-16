"""
Name:           Sebastian Postigo
Progam:         postigo_nested.py
Date Submitted: 12/15/26
Purpose:        Print keys used in inner dictionaries
"""

#The nested dictionaries below store information for three famous scientists

authors = {'jgoodall'  : {'surname'  : 'Goodall',
                          'forename' : 'Jane',
                          'born'     : 1934,
                          'died'     : None,
                          'notes'    : 'primate researcher',
                          'author'   : ['In the Shadow of Man',
                                      'The Chimpanzees of Gombe']},
           
           'rfranklin' : {'surname'  : 'Franklin',
                          'forename' : 'Rosalind',
                          'born'     : 1920,
                          'died'     : 1957,
                          'notes'    : 'contributed to discovery of DNA'},
           
           'rcarson'   : {'surname'  : 'Carson',
                          'forename' : 'Rachel',
                          'born'     : 1907,
                          'died'     : 1964,
                          'notes'    : 'raised awareness of effects of DDT',
                          'author'   : ['Silent Spring']}
           }

# Creates an empty set to add keys with no duplicates
key_set = set()

# Iterates through each key in authors
for key in authors:
    # Iterates through each key in the current nested dictionary
    for nested_key in authors[key]:
        # Add that key to the set
        key_set.add(nested_key)

# Print to console
print(key_set)