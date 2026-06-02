from pydantic import BaseModel, Field
from typing import Optional

class ProductBase(BaseModel):
    name: str
    sku: str
    price: float = Field(ge=0.0)
    quantityInStock: int = Field(ge=0)

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    sku: Optional[str] = None
    price: Optional[float] = Field(None, ge=0.0)
    quantityInStock: Optional[int] = Field(None, ge=0)

class ProductResponse(ProductBase):
    id: int

    class Config:
        from_attributes = True
