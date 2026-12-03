import os
import time
import psycopg2
import redis

# Connect to PostgreSQL
database_url = os.getenv("DATABASE_URL")

for attempt in range(10):
    try:
        conn = psycopg2.connect(database_url)
        print("Connected to PostgreSQL!")
        break
    except psycopg2.OperationalError:
        print("Waiting for PostgreSQL...")
        time.sleep(3)
else:
    raise Exception("Could not connect to PostgreSQL")

# Create table and insert data
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS records (
    id SERIAL PRIMARY KEY,
    message VARCHAR(100)
)
""")

cursor.execute(
    "INSERT INTO records (message) VALUES (%s)",
    ("Data processed successfully",)
)

conn.commit()

# Connect to Redis
r = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=6379,
    decode_responses=True
)

for attempt in range(10):
    try:
        r.ping()
        print("Connected to Redis!")
        break
    except redis.ConnectionError:
        print("Waiting for Redis...")
        time.sleep(2)
else:
    raise Exception("Could not connect to Redis")

# Store processed data in Redis
r.set("status", "Processing completed")

print("Redis status:", r.get("status"))

cursor.close()
conn.close()
while True:
    time.sleep(60)
