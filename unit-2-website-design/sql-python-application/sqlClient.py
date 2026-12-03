"""
Filename:       sqlClient.py
Coded By:       Sebastian Postigo
Date Submitted: 12/3/26
Description:    Client interface for SQL database
"""

import sqlite3, sqlLib
from sqlite3 import Error # Allows errors to be thrown

def OIresult(rows):
    # Prints formatted table headings for OrderItems data
    print("{0:^14} {1:^14} {2:^15} {3:^13}".format
          ("Product ID", "Quantity", "Item Price ($)", "Tax Price ($)"))

    print("{0:^14} {1:^14} {2:^15} {3:^13}".format("-"*14, "-"*14, "-"*14, "-"*13))

    # Prints the OrderItems returned data in a formatted table
    for row in rows:
        prodId = row[0]
        quant = int(row[1])
        itemPrice = float(row[2])
        taxPrice = float(row[3])

        print("{0:^14} {1:^14} {2:^15.2f} {3:^13.2f}".format
              (prodId, quant, itemPrice, taxPrice))

def prodResult(rows):
    # Prints formatted table headings for OrderItems data
    print("{0:^14} {1:^14} {2:^15} {3:^13}".format
          ("Product ID", "Quantity", "Item Price ($)", "Tax Price ($)"))

    print("{0:^14} {1:^14} {2:^15} {3:^13}".format("-"*14, "-"*14, "-"*14, "-"*13))

    # Prints the OrderItems returned data in a formatted table
    for row in rows:
        prodId = row[0]
        quant = int(row[1])
        itemPrice = float(row[2])
        taxPrice = float(row[3])

        print("{0:^14} {1:^14} {2:^15.2f} {3:^13.2f}".format
              (prodId, quant, itemPrice, taxPrice))

def prodInsertInputs():
    """ Gather product input data
        Args:
            None
        Returns:
            List of the corresponding product data (pid, vendor, name, price,
            desc)
    """

    p = []      # List to store product info

    print("Please enter the following information")
    
    pid = input("Enter the product id: ")
    p.append(pid)

    vendor = input(("Enter the vendor id (BRS01, BRS02, OLL01, FRB01, JTS01): "))
    p.append(vendor)

    name = input("Enter the product name (255 chars max): ")
    p.append(name)

    price =  flaot(input("Enter the product price: $"))
    p.append(price)

    desc = input("Enter the product description: ")
    p.append(desc)

    return p

def main():
#----------- Database Connection --------
    database = "tysql_copy.sqlite" # SQLite database file name

    conn = sqlLib.create_connection(database) # Creates database connection

#----------- Test SELECT on OrderItems -----
    # result = sqlLib.select_orderItems(conn) # Query OrderItems and store rows
    # OIresult(result)

#---------- Test INSERT Product --------------
    product = prodInsertInputs()
    rowID = sqlLib.insert_product(conn, product)

    print(rowID)


# Helps with importing client into other script
if __name__ == '__main__':
    main()