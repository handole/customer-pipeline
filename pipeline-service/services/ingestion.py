import requests
from database import SessionLocal
from models.customer import Customer


FLASK_API = "http://mock-server:5000/api/customers"


def ingest_data():

    db = SessionLocal()

    page = 1
    limit = 10
    total_processed = 0

    while True:

        r = requests.get(FLASK_API, params={"page": page, "limit": limit})
        result = r.json()

        customers = result["data"]

        if not customers:
            break

        for c in customers:

            existing = db.get(Customer, c["customer_id"])

            if existing:

                for k, v in c.items():
                    setattr(existing, k, v)

            else:

                new_customer = Customer(**c)
                db.add(new_customer)

            total_processed += 1

        db.commit()
        page += 1

    db.close()

    return total_processed