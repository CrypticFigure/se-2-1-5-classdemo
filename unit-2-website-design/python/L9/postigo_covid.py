"""
Filename:       postigo_covid.py
Coded By:       Sebastian Postigo
Date Submitted: 12/2/26
Description:    Prints formatted table and covid case average based on text file
"""

def main():
    # Creates empty lists for state and case count values
    states = []
    cases = []

    # Prints table heading with f-strings to define column width
    print(print(f"{'STATE':>5}  {'COVID-19 CASES':>14}"))

    # Opens (and closes at the end) file to read, stored as f
    with open("covid19_txt.txt", 'r') as f:

        next(f, None) # Skips the first line in the file

        for line in f: # Iterates through every line in the file
            
            line_values = line.split(",") # Splits the line into columns at the comma
            states.append(line_values[0]) # Appends the first value in the row to the states list
            cases.append(int(line_values[1])) # Appends the second value to cases, casted to an int

            # Prints values as a row with same column width as heading
            print(f"{line_values[0]:>5}  {line_values[1]:>14}")

        # Sums all values in cases list to get the total
        total_cases = sum(cases)
        average = total_cases/len(cases) # Divides total cases by the size of the list to get the average

        # Prints avg to user, rounded to the nearest integer
        print(f"The average cases number per state is {round(average)}")

main()