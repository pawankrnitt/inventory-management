from sqlalchemy.orm import Session
from fastapi import HTTPException
from repositories import customerRepo
from schemas.customer import CustomerCreate

async def createCustomer(db: Session, customer: CustomerCreate):
    dbCustomer = customerRepo.getCustomerByEmail(db, email=customer.email)
    if dbCustomer:
        raise HTTPException(status_code=400, detail="Email already registered")
    return customerRepo.createCustomer(db=db, customer=customer)

async def getCustomers(db: Session, skip: int = 0, limit: int = 100):
    items = customerRepo.getCustomers(db, skip=skip, limit=limit)
    from models.customer import Customer
    totalCount = db.query(Customer).count()
    return items, totalCount

async def getCustomer(db: Session, customerId: int):
    dbCustomer = customerRepo.getCustomer(db, customerId=customerId)
    if dbCustomer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return dbCustomer

async def deleteCustomer(db: Session, customerId: int):
    dbCustomer = customerRepo.getCustomer(db, customerId=customerId)
    if dbCustomer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customerRepo.deleteCustomer(db, customerId=customerId)
