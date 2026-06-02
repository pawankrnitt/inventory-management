from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import getDb
from schemas.order import OrderCreate, OrderResponse
from schemas.common import PaginatedResponse
from controllers import order_controller
from src.api_handler import apiHandler, paginatedApiHandler

router = APIRouter(
    prefix="/orders",
    tags=["orders"],
    responses={404: {"description": "Not found"}},
)

@router.post("", response_model=OrderResponse, status_code=201)
@apiHandler()
async def createOrder(order: OrderCreate, db: Session = Depends(getDb)) -> OrderResponse:
    return await order_controller.createOrder(db=db, order=order)

@router.get("", response_model=PaginatedResponse[OrderResponse])
@paginatedApiHandler()
async def readOrders(skip: int = 0, limit: int = 100, db: Session = Depends(getDb)) -> tuple[list[OrderResponse], int]:
    return await order_controller.getOrders(db, skip=skip, limit=limit)

@router.get("/{orderId}", response_model=OrderResponse)
@apiHandler()
async def readOrder(orderId: int, db: Session = Depends(getDb)) -> OrderResponse:
    return await order_controller.getOrder(db, orderId=orderId)

@router.delete("/{orderId}", response_model=OrderResponse)
@apiHandler()
async def deleteOrder(orderId: int, db: Session = Depends(getDb)) -> OrderResponse:
    return await order_controller.deleteOrder(db, orderId=orderId)
