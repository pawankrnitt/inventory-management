from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import getDb
from schemas.customer import CustomerCreate, CustomerResponse
from schemas.common import PaginatedResponse
from controllers import customer_controller
from src.api_handler import apiHandler, paginatedApiHandler

router = APIRouter(
    prefix="/customers",
    tags=["customers"],
    responses={404: {"description": "Not found"}},
)

@router.post("", response_model=CustomerResponse, status_code=201)
@apiHandler()
async def createCustomer(customer: CustomerCreate, db: Session = Depends(getDb)) -> CustomerResponse:
    return await customer_controller.createCustomer(db=db, customer=customer)

@router.get("", response_model=PaginatedResponse[CustomerResponse])
@paginatedApiHandler()
async def readCustomers(skip: int = 0, limit: int = 100, db: Session = Depends(getDb)) -> tuple[list[CustomerResponse], int]:
    return await customer_controller.getCustomers(db, skip=skip, limit=limit)

@router.get("/{customerId}", response_model=CustomerResponse)
@apiHandler()
async def readCustomer(customerId: int, db: Session = Depends(getDb)) -> CustomerResponse:
    return await customer_controller.getCustomer(db, customerId=customerId)

@router.delete("/{customerId}", response_model=CustomerResponse)
@apiHandler()
async def deleteCustomer(customerId: int, db: Session = Depends(getDb)) -> CustomerResponse:
    return await customer_controller.deleteCustomer(db, customerId=customerId)
