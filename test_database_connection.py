from database.connection import get_connection

connection = get_connection()

if connection:

    print("MySQL connection successful!")
    print("connected database:", connection.database)

    connection.close()

    print("connection closed successfully.")
else:

    print("Database connection failed.")