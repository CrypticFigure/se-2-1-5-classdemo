"""
Filename:       postigo_regex.py
Coded By:       Sebastian Postigo
Date Submitted: 12/8/26
Objective:      Extract the number from lines of the form "New Revision: *****"
                and calculate the average
"""

import re # import re for regular expressions

def main():
    # Opens text file to read
    f = open("L10_mbox-short.txt", 'r')

    # Reads all content of text file, stores string
    emailsString = f.read()

    # Returns list of regex matches in full mbox (emailsString):
    # Starts with "New Revision", then whitespace,
    # then has 5 digits 0-9 (in a capture group to store only nums)
    matchList = re.findall(r"^New Revision:\s([0-9]{5})", 
                           emailsString, re.MULTILINE) # re.MULTILINE allows multiline strings
    
    values = []

    # Converts all matches to integer, adds them to values list
    for num in matchList:
        values.append(int(num))

    # Sum of values divided by list length gives average
    average = sum(values) / len(values)

    # Prints average to console, rounded to 3 decimal places
    print("Average: ", round(average, 3))

main()