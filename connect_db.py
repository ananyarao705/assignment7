import psycopg2

try:
    connection = psycopg2.connect(
        host="localhost",
        database="studentdb",
        user="postgres",
        password="your_password"
    )

    print("Connected to PostgreSQL successfully!")

    connection.close()

except Exception as error:
    print("Error connecting to database:", error)