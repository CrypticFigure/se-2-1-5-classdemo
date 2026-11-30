"""
Filename:       interest_postigo.py
Coded By:       Sebastian Postigo
Date Submitted: 11/30/26
Description:    Computes compound interest investment report
"""

initial = float(input("Initial Investment: "))
years = int(input("How many years? "))
rate = int(input("Interest Rate: ")) * 0.01

balance = initial

print("Year  Starting Balance  Interest  Ending Balance")
for i in range(1,years + 1):
    interest = balance * rate
    endBalance = balance + interest
    print("")