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
    # Prints formatted table headings for Products data
    print("{0:^13} {1:^13} {2:^20} {3:^15} {4:^46}".format
          ("Product ID", "Vendor ID", "Name", "Price ($)", "Description"))

    print("{0:^13} {1:^13} {2:^20} {3:^15} {4:^46}".format
          ("-"*13, "-"*13, "-"*20, "-"*15, "-"*46))

    # Prints the Products returned data in a formatted table
    for row in rows:
        prodId = row[0]
        vendID = row[1]
        name = row[2]
        price = float(row[3])
        desc = row[4]

        print("{0:^13} {1:^13} {2:^20} {3:^16.2f} {4:^40}".format
              (prodId, vendID, name, price, desc))

def vendResult(row):
    # Prints formatted table headings for Vendor data
    print("{0:^25} {1:^30} {2:^15} {3:^15}".format
          ("Vendor Name", "Vendor Address", "Vendor City", "Vendor State"))

    print("{0:^25} {1:^30} {2:^15} {3:^15}".format
          ("-"*25, "-"*30, "-"*15, "-"*15))

    # Prints the Vendor returned row data in a formatted table
    name = row[0][0] # Accessing "first row returned" (only row) first
    addr = row[0][1]
    city = row[0][2]
    state = row[0][3]

    print("{0:^25} {1:^30} {2:^15} {3:^15}".format
            (name, addr, city, state))

def custResult(row):
    # Prints formatted table headings for Customer data
    print("{0:^20} {1:^25}".format
          ("Customer Name", "Customer Email Address"))

    print("{0:^20} {1:^25}".format
          ("-"*20, "-"*15))

    # Prints the Customer returned row data in a formatted table
    name = row[0][0] # Accessing "first row returned" (only row) first
    email = row[0][1]

    print("{0:^20} {1:^25}".format
            (name, email))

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

    # Appends user input product info to product row list
    pid = input("Enter the product id: ")
    p.append(pid)

    vendor = input(("Enter the vendor id (BRS01, BRS02, OLL01, FRB01, JTS01): "))
    p.append(vendor)

    name = input("Enter the product name (255 chars max): ")
    p.append(name)

    price =  float(input("Enter the product price: $"))
    p.append(price)

    desc = input("Enter the product description: ")
    p.append(desc)

    return p

def custUpdateInputs():
    """ Gather vendor update data
        Args:
            None
        Returns:
            List of the corresponding customer data (id, name, email)
    """

    c = []      # List to store customer info

    print("Please enter the following information")

    # Appends user input customer info to list for update
    id = input("Enter the customer ID to update: ")
    name = input("Enter the contact name: ")
    email = input(("Enter the contact email: "))

    c.append(name)
    c.append(email)
    c.append(id)

    return c

def vendInsertInputs():
    """ Gather vendor input data
        Args:
            None
        Returns:
            List of the corresponding product data (vid, name, addr, city, state, zip, cntry)
    """

    v = []      # List to store vendor info

    print("Please enter the following information")

    # Appends user input vendor info to vendor row list
    vid = input("Enter the vendor id: ")
    v.append(vid)

    name = input(("Enter the vendor name: "))
    v.append(name)

    addr = input("Enter the vendor address: ")
    v.append(addr)

    city =  input("Enter the vendor city: ")
    v.append(city)

    state = input("Enter the vendor state: ")
    v.append(state)

    zip = input("Enter the vendor zip code: ")
    v.append(zip)

    cntry = input("Enter the vendor country: ")
    v.append(cntry)

    return v

def main():
#----------- Database Connection --------
    database = "tysql_copy.sqlite" # SQLite database file name

    conn = sqlLib.create_connection(database) # Creates database connection

#----------- Test SELECT on OrderItems -----
    # result = sqlLib.select_orderItems(conn) # Query OrderItems and store rows
    # OIresult(result)

#---------- Test INSERT Product --------------
    # product = prodInsertInputs() # store product info from inputs
    # rowID = sqlLib.insert_product(conn, product) # Insert product into table

    # print(rowID)

#----------- Test SELECT Product ---------------
    # products = sqlLib.select_products(conn)  # Query and store product rows
    # prodResult(products)                     # Print formatted products table

#---------- Test INSERT Vendor --------------
    # vendor = vendInsertInputs() # store vendor info from inputs
    # rowID = sqlLib.insert_vendor(conn, vendor) # Insert vendor into table

    # print(rowID)

#----------- Test SELECT Vendor ---------------
    # vend = sqlLib.select_vendor(conn, 'OMS01')  # Query and store vendor row
    # vendResult(vend)                     # Print formatted vendor table

#---------- Test UPDATE Customer --------------
    # custUpdates = custUpdateInputs() # store product info from inputs
    # # Update customer data with id and new data
    # rowID = sqlLib.update_customer(conn, custUpdates[2], [custUpdates[0], custUpdates[1]])

    # print(rowID)

#----------- Test SELECT Vendor ---------------
    customer = sqlLib.select_customer(conn, '1000000005')  # Query and store customer row
    custResult(customer)                     # Print formatted customer table

# Helps with importing client into other script
if __name__ == '__main__':
    main()