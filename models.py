from sqlalchemy import Column, Integer, String, DECIMAL, Text, TIMESTAMP
from sqlalchemy.sql import func
from database import Base
from typing import Optional


class Customer(Base):
    __tablename__ = "customers"

    id          = Column(Integer, primary_key=True, index=True)
    name        = Column(String(150), nullable=False)
    email       =  Column(String(100), nullable=False),
    phone       = Column(String(50), nullable=True),
    city        = Column(String(50), nullable=True)


if __name__ == "__main__":
    from database import engine
    Base.metadata.create_all(bind=engine)
    print("successful binding")