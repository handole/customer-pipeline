import time

from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from database import engine, SessionLocal, Base
from models.customer import Customer
from services.ingestion import ingest_data

app = FastAPI()


def wait_for_db(max_attempts: int = 20, delay_seconds: int = 2) -> None:
    for attempt in range(1, max_attempts + 1):
        try:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
            return
        except Exception:
            if attempt == max_attempts:
                raise
            time.sleep(delay_seconds)


wait_for_db()
Base.metadata.create_all(bind=engine)


@app.post("/api/ingest")
def ingest():

    count = ingest_data()

    return {
        "status": "success",
        "records_processed": count
    }


@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10):

    db: Session = SessionLocal()

    start = (page - 1) * limit

    customers = db.query(Customer).offset(start).limit(limit).all()

    total = db.query(Customer).count()

    return {
        "data": customers,
        "total": total,
        "page": page,
        "limit": limit
    }


@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str):

    db: Session = SessionLocal()

    customer = db.get(Customer, customer_id)

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    return customer