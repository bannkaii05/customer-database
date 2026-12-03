from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import SessionLocal
from models import Customer
from schemas import CustomerOut


app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/customers", response_model=List[CustomerOut])
def get_all_customers(db: Session = Depends(get_db)):
    return db.query(Customer).all()

@app.get("/customers/{customer_id}", response_model=CustomerOut)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    query = db.query(Customer).filter(Customer.id == customer_id).first()
    if query is None:
        raise HTTPException(status_code=404, detail=f"Customer {customer_id} not found")
    return query
