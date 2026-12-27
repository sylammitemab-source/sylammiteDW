"""Vérifie l'accès à MinIO et la présence des trois buckets du LAB-01."""
import os
import sys

import boto3
from botocore.client import Config
from dotenv import load_dotenv

load_dotenv()

REQUIRED = {"upl-bronze", "upl-silver", "upl-gold"}

s3 = boto3.client(
    "s3",
    endpoint_url=os.getenv("MINIO_ENDPOINT", "http://localhost:9000"),
    aws_access_key_id=os.getenv("MINIO_ACCESS_KEY"),
    aws_secret_access_key=os.getenv("MINIO_SECRET_KEY"),
    config=Config(signature_version="s3v4"),
    region_name="us-east-1",
)

found = {bucket["Name"] for bucket in s3.list_buckets()["Buckets"]}
for name in sorted(found):
    print(name)

missing = REQUIRED - found
if missing:
    sys.exit(f"Buckets manquants : {', '.join(sorted(missing))}")
