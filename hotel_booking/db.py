import mysql.connector

def get_conn():
     conn=mysql.connector.connect(
          host="localhost",
          user="root",
          password="mc@jegan!@#",
          database="hotel_mg"
     )
     return conn