"""
Filename:       postigo_triangleSides.py
Coded By:       Sebastian Postigo
Date Submitted: 12/1/26
Description:    Determines if sides can form triangle, and if so, identifies it
"""

def main():
    # Asks the user to give 3 triangle side lengths, each casted to a float
    side1 = float(input("First Triangle Side Length: "))
    side2 = float(input("Second Side: "))
    side3 = float(input("Third Side: "))

    # If any two sides are greater than the third, it is a triangle
    if (side1 + side2 > side3 and side2 + side3 > side1 and side1 + side3 > side2):
        if (side1 == side2 == side3):
            # If all sides are equal, print to the user that it is equilateral
            print("The triangle is equilateral")
        elif (side1 == side2 or side2 == side3 or side1 == side3):
            # If not, but any two sides are equal, print it is isosceles
            print("The triangle is isosceles")
        else: # If none are equal, it is scalene
            print("The triangle is scalene")
    else: # If not, it is not a triangle
        print("This cannot be a triangle")

main()