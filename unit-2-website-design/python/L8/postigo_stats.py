"""
Filename:       postigo_stats.py
Coded By:       Sebastian Postigo
Date Submitted: 12/1/26
Description:    Calculates mean and StDev from user input
"""

def main():
    # Gets user input, mean, and standard deviation from helper functions
    inputs = getInputs()
    mean = xBar(inputs)
    stdev = stdDev(inputs, mean)

    # Prints mean and standard deviation to terminal, rounded to 3 decimal places
    print("Mean: ", round(mean,3))
    print("Sample Standard Deviation: ", round(stdev,3))

def getInputs():
    # Prompts user for integer saying how many values they'll enter
    size = int(input("How many values (integer)? "))

    # Declares empty values list to add to
    values = []

    # For loop looping once for each value
    for i in range(0,size):
        # Asks the user for a value, casts it to a float and adds it to the end of the list
        values.append(float(input("Enter value: ")))
    return values

def xBar(values):
    # Totals all values in the list
    total = sum(values)

    # Calculates and returns mean by dividing total value by number of values
    mean = total / len(values)
    return mean

def stdDev(values, mean):
    # Declares summation to add to for standard deviation formula
    summation = 0

    # Creates n variable for number of values in the list
    n = len(values)

    # For loop loops once for each value
    for i in range(0, n):
        # Adds (value - mean)^2 for each value, according to the formula
        summation += pow(values[i] - mean, 2)

    # Calculates sample standard deviation by dividing the summation by (n-1)
    # and taking the square root
    stdev = pow(summation/(n - 1), 0.5)

    return stdev

main()