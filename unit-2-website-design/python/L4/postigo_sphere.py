"""
Filename:       postigo_sphere.py
Coded By:       Sebastian Postigo
Date Submitted: 12/1/26
Description:    Outputs sphere inpho based on radius
"""

# Imports math module to use pi
import math

# Main function
def main():
    # Prompts user for sphere radius, casted to float
    radius = float(input("Please enter the radius of the circle: "))

    # Performs sphere calculations based on according formula (with math.pi)
    diam = radius * 2
    circum = 2 * math.pi * radius
    surf_area = 4 * math.pi * pow(radius, 2)
    vol = (4/3) * math.pi * pow(radius, 3)

    # Prints all calculated values, rounded to 2 decimal points
    print("The diameter is: ", round(diam,2))
    print("The circumference is: ", round(circum,2))
    print("The surface area is: ", round(surf_area,2))
    print("The volume is: ", round(vol,2))

main()