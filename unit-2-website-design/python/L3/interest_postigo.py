"""
Filename:       interest_postigo.py
Coded By:       Sebastian Postigo
Date Submitted: 11/30/26
Description:    Computes compound interest investment report
"""

# Prompts user for initial investment, stored as float
initial = float(input("Enter the investment amount: "))
# Prompts user for number of years to invest as an int
years = int(input("Enter the number of years: "))
# Prompts user for % interest rate, multplied by 0.01
# so it can be used in calculations
rate = int(input("Enter the interest rate as a %: ")) * 0.01

# sets up balance variable that will be added to, starting as initial
balance = initial

# Prints table headings with f strings denoting column length allocation (in chars)
print(f"{'Year':>4}  {'Starting Balance':>16}  {'Interest':>8}  {'Ending Balance':>14}")

# for loop runs once for each year, storing i as the current year
for i in range(1,years + 1):
    interest = balance * rate # Interest is the balance times the rate
    endBalance = balance + interest # Balance after this year is the old balance plus interest

    # Prints table row with f strings, each column of the same width as the headings
    print(f"{i:>4}  {balance:>16.2f}  {interest:>8.2f}  {endBalance:>14.2f}") # '.2f' ensures two decimal places

    # Updates balance to the final balance after this year
    balance = endBalance

# Prints final balance, using f-string to ensure 2 decimal places
print("Ending Balance: $" + f"{balance:.2f}")

# Prints total interest (2 decimal places)
print("Total interest earned: $" + f"{balance-initial:.2f}")