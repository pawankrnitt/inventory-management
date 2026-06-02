from sqlalchemy.orm import Session
from models.customer import Customer
from schemas.customer import CustomerCreate

def getCustomer(db: Session, customerId: int):
    return db.query(Customer).filter(Customer.id == customerId).first()

def getCustomerByEmail(db: Session, email: str):
    return db.query(Customer).filter(Customer.email == email).first()

def getCustomers(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Customer).offset(skip).limit(limit).all()

def createCustomer(db: Session, customer: CustomerCreate):
    dbCustomer = Customer(**customer.model_dump())
    db.add(dbCustomer)
    db.commit()
    db.refresh(dbCustomer)
    return dbCustomer

def deleteCustomer(db: Session, customerId: int):
    dbCustomer = getCustomer(db, customerId)
    if dbCustomer:
        db.delete(dbCustomer)
        db.commit()
    return dbCustomer
