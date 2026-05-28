import pymysql
from pymysql import Error

def connect():
    """ Connect to MySQL database and modify table structure """
    try:
        # Connect to the MySQL database
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='haadrehman123',  #apna password daalo
            db='inventory_system',
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )
        return connection
    except Error as e:
        print("Error while connecting to MySQL:", e)
        return None
connect()

print("Connected")