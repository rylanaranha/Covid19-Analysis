import pyodbc
server = r"LAPTOP-P70JL9VO\SQLEXPRESS"
database = "Covid19"
driver = "{ODBC Driver 17 for SQL Server}"
connection_string = (
    f"DRIVER={driver};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
)
connection = pyodbc.connect(connection_string)
print("Connected to SQL Server successfully!")
cursor = connection.cursor()
cursor.execute("SELECT DB_NAME()")
result = cursor.fetchone()
print("Connected database:", result[0])
cursor.close()
connection.close()
print("Connection closed.")
