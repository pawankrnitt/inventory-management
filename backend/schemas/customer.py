from pydantic import BaseModel, EmailStr
from typing import Optional

class CustomerBase(BaseModel):
    fullName: str
    email: EmailStr
    phoneNumber: str

class CustomerCreate(CustomerBase):
    pass

class CustomerResponse(CustomerBase):
    id: int

    class Config:
        from_attributes = True
