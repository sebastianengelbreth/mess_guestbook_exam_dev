from faker import Faker
import psycopg
import os

fake = Faker()
Faker.seed(42)

def seed():
    with psycopg.connect() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM entries;")
            for _ in range(5):
                cur.execute(
                    "INSERT INTO entries (name, message) VALUES (%s, %s);",
                    (fake.name(), fake.sentence())
                )
            conn.commit()

if __name__ == "__main__":
    seed()

