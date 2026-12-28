import os
import random
from datetime import date, timedelta

from faker import Faker
from werkzeug.security import generate_password_hash

from app.database import get_db, init_db


fake = Faker("en_US")
Faker.seed(501)
random.seed(501)

BORROWER_COUNT = 50


def generate_sample_data():
    init_db()
    conn = get_db()

    try:
        existing = conn.execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()[0]

        if existing:
            print("Database already contains users.")
            print("Sample generation skipped.")
            return

        password = os.environ.get("LAB_PASSWORD")

        if not password:
            raise RuntimeError(
                "Set LAB_PASSWORD before generating data."
            )

        password_hash = generate_password_hash(password)

        conn.execute(
            """
            INSERT INTO users
            (username, password_hash, role)
            VALUES (?, ?, ?)
            """,
            ("admin", password_hash, "admin")
        )

        for number in range(1, 3):
            conn.execute(
                """
                INSERT INTO users
                (username, password_hash, role)
                VALUES (?, ?, ?)
                """,
                (
                    f"officer{number}",
                    password_hash,
                    "officer"
                )
            )

        for number in range(1, BORROWER_COUNT + 1):

            user = conn.execute(
                """
                INSERT INTO users
                (username, password_hash, role)
                VALUES (?, ?, ?)
                """,
                (
                    f"borrower{number:03d}",
                    password_hash,
                    "borrower"
                )
            )

            borrower = conn.execute(
                """
                INSERT INTO borrowers (
                    user_id,
                    full_name,
                    identity_reference,
                    email,
                    bank_reference,
                    monthly_income,
                    is_sample
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    user.lastrowid,
                    fake.name(),
                    f"FAKE-ID-{number:05d}",
                    f"borrower{number:03d}@example.test",
                    f"FAKE-BANK-{number:05d}",
                    random.randint(20000, 80000),
                    1
                )
            )

            amount = random.randint(10, 100) * 1000
            payment = amount * 0.10
            balance = amount - (payment * 2)

            loan = conn.execute(
                """
                INSERT INTO loans (
                    borrower_id,
                    amount,
                    outstanding_balance,
                    status
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    borrower.lastrowid,
                    amount,
                    balance,
                    "active"
                )
            )

            for payment_number in range(2):
                payment_date = (
                    date(2026, 12, 27)
                    - timedelta(
                        days=60 - payment_number * 30
                    )
                )

                conn.execute(
                    """
                    INSERT INTO repayments (
                        loan_id,
                        amount,
                        payment_date
                    )
                    VALUES (?, ?, ?)
                    """,
                    (
                        loan.lastrowid,
                        payment,
                        payment_date.isoformat()
                    )
                )

        conn.commit()

        print("=" * 45)
        print("SAMPLE DATA GENERATION COMPLETE")
        print("=" * 45)

        for table in (
            "users",
            "borrowers",
            "loans",
            "repayments"
        ):
            count = conn.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]

            print(f"{table.capitalize()}: {count}")

        print("-" * 45)
        print("All records are fictional sample data.")
        print("No real borrower information is used.")
        print("=" * 45)

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


if __name__ == "__main__":
    generate_sample_data()
