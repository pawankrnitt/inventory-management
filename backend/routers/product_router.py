from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import getDb
from schemas.product import ProductCreate, ProductUpdate, ProductResponse
from schemas.common import PaginatedResponse
from controllers import product_controller
from src.api_handler import apiHandler, paginatedApiHandler

router = APIRouter(
    prefix="/products",
    tags=["products"],
    responses={404: {"description": "Not found"}},
)

@router.post("", response_model=ProductResponse, status_code=201)
@apiHandler()
async def createProduct(product: ProductCreate, db: Session = Depends(getDb)) -> ProductResponse:
    return await product_controller.createProduct(db=db, product=product)

@router.get("", response_model=PaginatedResponse[ProductResponse])
@paginatedApiHandler()
async def readProducts(skip: int = 0, limit: int = 100, db: Session = Depends(getDb)) -> tuple[list[ProductResponse], int]:
    return await product_controller.getProducts(db, skip=skip, limit=limit)

@router.get("/{productId}", response_model=ProductResponse)
@apiHandler()
async def readProduct(productId: int, db: Session = Depends(getDb)) -> ProductResponse:
    return await product_controller.getProduct(db, productId=productId)

@router.put("/{productId}", response_model=ProductResponse)
@apiHandler()
async def updateProduct(productId: int, product: ProductUpdate, db: Session = Depends(getDb)) -> ProductResponse:
    return await product_controller.updateProduct(db, productId=productId, product=product)

@router.delete("/{productId}", response_model=ProductResponse)
@apiHandler()
async def deleteProduct(productId: int, db: Session = Depends(getDb)) -> ProductResponse:
    return await product_controller.deleteProduct(db, productId=productId)
