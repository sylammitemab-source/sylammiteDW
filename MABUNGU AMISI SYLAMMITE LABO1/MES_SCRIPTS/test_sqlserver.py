"""Teste la connexion d'Ubuntu à SQL Server avec pyodbc."""
import os

import pyodbc
from dotenv import load_dotenv

load_dotenv()

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={os.getenv('SQL_SERVER_HOST')},"
    f"{os.getenv('SQL_SERVER_PORT')};"
    f"DATABASE={os.getenv('SQL_SERVER_DATABASE')};"
    f"UID={os.getenv('SQL_SERVER_USERNAME')};"
    f"PWD={os.getenv('SQL_SERVER_PASSWORD')};"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
    "Connection Timeout=30;"
)

try:
    with pyodbc.connect(connection_string) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT @@VERSION")
        print("SQL Server connection successful")
        print(cursor.fetchone()[0])
except pyodbc.Error as e:
    print("SQL Server connection failed:")
    print(e)
