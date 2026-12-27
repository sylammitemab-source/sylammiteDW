"""Test consolidé : MinIO, PostgreSQL et SQL Server."""
import os

import boto3
import psycopg2
import pyodbc
from botocore.client import Config
from dotenv import load_dotenv

load_dotenv()

print("\n========== INFRASTRUCTURE TEST ==========\n")

# 1. MINIO
try:
    s3 = boto3.client(
        "s3",
        endpoint_url=os.getenv("MINIO_ENDPOINT"),
        aws_access_key_id=os.getenv("MINIO_ACCESS_KEY"),
        aws_secret_access_key=os.getenv("MINIO_SECRET_KEY"),
        config=Config(signature_version="s3v4"),
        region_name="us-east-1",
    )
    buckets = s3.list_buckets()["Buckets"]
    print("[SUCCESS] MinIO")
    print([b["Name"] for b in buckets])
except Exception as e:
    print("[FAILED] MinIO:", e)

# 2. POSTGRESQL
try:
    conn = psycopg2.connect(
        host=os.getenv("PG_HOST", "localhost"),
        port=os.getenv("PG_PORT", "5432"),
        database=os.getenv("PG_DATABASE"),
        user=os.getenv("PG_USER"),
        password=os.getenv("PG_PASSWORD"),
    )
    cur = conn.cursor()
    cur.execute("SELECT current_database()")
    print("[SUCCESS] PostgreSQL:", cur.fetchone()[0])
    cur.close()
    conn.close()
except Exception as e:
    print("[FAILED] PostgreSQL:", e)

# 3. SQL SERVER
try:
    connection_string = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={os.getenv('SQL_SERVER_HOST')},"
        f"{os.getenv('SQL_SERVER_PORT', '1433')};"
        f"DATABASE={os.getenv('SQL_SERVER_DATABASE')};"
        f"UID={os.getenv('SQL_SERVER_USERNAME')};"
        f"PWD={os.getenv('SQL_SERVER_PASSWORD')};"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;"
        "Connection Timeout=30;"
    )
    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()
    cursor.execute("SELECT @@VERSION")
    print("[SUCCESS] SQL Server")
    print(cursor.fetchone()[0][:100])
    cursor.close()
    conn.close()
except Exception as e:
    print("[FAILED] SQL Server:", e)

print("\n========== TEST COMPLETED ==========\n")
