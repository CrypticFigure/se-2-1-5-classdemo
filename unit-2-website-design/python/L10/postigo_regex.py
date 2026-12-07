"""
Filename:       postigo_regex.py
Coded By:       Sebastian Postigo
Date Submitted: 12/7/26
Objective:      Extract the number from lines of the form "New Revision: *****"
"""

import re

def findLine():
    f = open("L10_mbox-short.txt", 'r')
    string = f.read()
    matchList = re.findall(r"^New Revision:\s+\d{4}", string, re.MULTILINE)

    values = []
    for string in matchList:
        values.append(float(num) for num in string)

    print(values)

findLine()