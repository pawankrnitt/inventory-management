from pydantic import BaseModel, Field
from typing import List

class OrderItemBase(BaseModel):
    productId: int
    quantity: int = Field(gt=0)

class OrderCreate(BaseModel):
    customerId: int
    items: List[OrderItemBase]

class OrderItemResponse(OrderItemBase):
    id: int
    unitPrice: float

    class Config:
        from_attributes = True

class OrderResponse(BaseModel):
    id: int
    customerId: int
    totalAmount: float
    items: List[OrderItemResponse]

    class Config:
        from_attributes = True
