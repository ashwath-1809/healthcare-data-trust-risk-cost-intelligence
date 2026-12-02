import mysql.connector
from getpass import getpass

try:
    password = getpass("Enter your MySQL root password: ")

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password=password,
        database="healthcare_data_trust",
        port=3306
    )

    if connection.is_connected():
        print("MySQL connection established successfully!")

        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE()")

        database_name = cursor.fetchone()

        print("Connected Database:", database_name[0])

        cursor.close()
        connection.close()

        print("Connection closed successfully.")

except mysql.connector.Error as error:
    print("MySQL Connection Error:", error)