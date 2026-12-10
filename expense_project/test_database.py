from database import DatabaseConnection

db = DatabaseConnection()
connection = db.connect()

print("Successfully connected to MySQL!")

connection.close()