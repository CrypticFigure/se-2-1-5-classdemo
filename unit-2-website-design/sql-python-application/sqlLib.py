"""
Filename:       sqlLib.py
Coded By:       Sebastian Postigo
Date Submitted: 12/3/26
Description:    Provides library functions for database interactions
"""

import sqlite3
from sqlite3 import Error

# Creates connection to the database,r eturning the obj if successful
    # Param1: db = database filename
    # Returns: connection object or None on fail
def create_connection(db):
    try:
        conn = sqlite3.connect(db) # Creates and stores db connection
        print("Database connection established")
        return conn # Returns object
    except Error as e: # If there is an error, prints it
        print(e)

    return None # If connection fails

def select_orderItems(conn):
    """ Query: prod_id, quanitty, item_price, calculated tax price from 
    OrderItems
    
    Args:
        param1: conn = the connection object
    Returns:
        the queried data
    """
    cur = conn.cursor() # Creates cursor object to store the query result
                        # Can move forward and back through that result row by row
    cur.execute('''SELECT prod_id, quantity, item_price, quantity * item_price 
                * 1.07 AS 'taxed_price(7%)' FROM OrderItems WHERE order_num = 
                20006;''') # Runs SQL select statement and stores it in cursor

    rows = cur.fetchall() # Fetches all (or remaining) rows of every result
                          # Returns list of tuples

    cur.close() # Close cursor since query is completed

    return (rows)

def insert_product(conn, product):
    """ Add a product to the product table
    Args:
        param1: conn = connection object for SQL database
        param2: product = a list containing the prod. info for
                          insertion into table products
    Returns:
        Return: rowID of last successful insert
    """

    sql = ''' INSERT INTO Products(prod_id, vend_id, prod_name, prod_price,
                prod_desc) VALUES(?,?,?,?,?) '''
    cur = conn.cursor()
    cur.execute(sql, product)   # Executes SQL code with product values replacing '?'
    conn.commit()    # Finalize table updates by comitting
    cur.close()
    return cur.lastrowid

def update_customer(conn, custID, contactInfo):
    """ Update specific customer name and email address
    Args:
        param1: conn = connection object for SQL database
        param2: custID = customer ID for selecting specific row
        param3: contactInfo = list containing new name, then new email
    Returns:
        Return: rowID of customer
    """

    sql = ''' UPDATE Customers SET cust_contact = ?,
                cust_email = ? WHERE cust_id = ? '''
    cur = conn.cursor()
    cur.execute(sql, [contactInfo[0], contactInfo[1], custID]) # Executes SQL code with contact info and 
                                                               # ID values replacing '?'
    conn.commit()    # Finalize table updates by comitting
    cur.close()
    return cur.lastrowid

def insert_vendor(conn, vendor):
    """ Add a vendor to the vendors table
    Args:
        param1: conn = connection object for SQL database
        param2: vendor = a list containing the vendor info for
                          insertion into table vendors
    Returns:
        Return: rowID of last successful insert
    """

    sql = ''' INSERT INTO Vendors(vend_id, vend_name, vend_address, vend_city,
                vend_state, vend_zip, vend_country) VALUES(?,?,?,?,?,?,?) '''
    cur = conn.cursor()
    cur.execute(sql, vendor)   # Executes SQL code with product values replacing '?'
    conn.commit()    # Finalize table updates by comitting
    cur.close()
    return cur.lastrowid

def select_products(conn):
    """ Query: prod_id, vendor, name, price, description FROM Products
    Args:
        param1: conn - the connection object
    Returns:
        the queried data
    """

    cur = conn.cursor()
    cur.execute("SELECT * FROM PRODUCTS;")

    rows = cur.fetchall() # Fetches all rows stored in cur from query
                          # Returns list of tuples
    cur.close()
    return rows

def select_customer(conn, customer):
    """ Query: cust_contact, cust_email 
            param1: conn - the connection object
            param2: customer - customer ID
    Returns:
        the queried data
    """

    cur = conn.cursor()
    cur.execute(""" SELECT cust_contact, cust_email FROM Customers 
                    WHERE cust_id = ? """, [customer])

    rows = cur.fetchall() # Fetches all rows stored in cur from query
                          # Returns list of tuples
    cur.close()
    return rows

def select_vendor(conn, vendorID):
    """ Query: vend_name, vend_address, vend_city, vend_state FROM Vendors
    Args:
        param1: conn - the connection object
        param2: vendorID - the vendor id row of which to print the column values
    Returns:
        the queried data
    """

    cur = conn.cursor()
    cur.execute(""" SELECT vend_name, vend_address, vend_city, vend_state
                    FROM Vendors WHERE vend_id = ? """, [vendorID]) # Selects column values for vendor with ID matching vendorID
                                                                  # Using '?' replace syntax to access variable

    row = cur.fetchall() # Fetches all rows stored in cur from query
                          # Returns list of tuples
    cur.close()
    return row