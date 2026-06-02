from sqlalchemy.orm import Session
from fastapi import HTTPException
from repositories import orderRepo, productRepo, customerRepo
from schemas.order import OrderCreate

async def createOrder(db: Session, order: OrderCreate):

    dbCustomer = customerRepo.getCustomer(db, customerId=order.customerId)
    if not dbCustomer:
        raise HTTPException(status_code=404, detail="Customer not found")

    totalAmount = 0.0
    itemsData = []


    for item in order.items:
        dbProduct = productRepo.getProduct(db, productId=item.productId)
        if not dbProduct:
            raise HTTPException(status_code=404, detail=f"Product {item.productId} not found")
        
        if dbProduct.quantityInStock < item.quantity:
            raise HTTPException(
                status_code=400, 
                detail=f"Insufficient inventory for product {dbProduct.name}"
            )
        

        totalAmount += dbProduct.price * item.quantity
        

        itemsData.append({
            "productId": item.productId,
            "quantity": item.quantity,
            "unitPrice": dbProduct.price
        })


    for item in order.items:
        dbProduct = productRepo.getProduct(db, productId=item.productId)
        dbProduct.quantityInStock -= item.quantity
    

    orderData = {
        "customerId": order.customerId,
        "totalAmount": totalAmount
    }
    
    return orderRepo.createOrder(db=db, orderData=orderData, itemsData=itemsData)
    
async def getOrders(db: Session, skip: int = 0, limit: int = 100):
    items = orderRepo.getOrders(db, skip=skip, limit=limit)
    from models.order import Order
    totalCount = db.query(Order).count()
    return items, totalCount

async def getOrder(db: Session, orderId: int):
    dbOrder = orderRepo.getOrder(db, orderId=orderId)
    if dbOrder is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return dbOrder

async def deleteOrder(db: Session, orderId: int):
    dbOrder = orderRepo.getOrder(db, orderId=orderId)
    if dbOrder is None:
        raise HTTPException(status_code=404, detail="Order not found")
        

    for item in dbOrder.items:
        dbProduct = productRepo.getProduct(db, productId=item.productId)
        if dbProduct:
            dbProduct.quantityInStock += item.quantity

    return orderRepo.deleteOrder(db, orderId=orderId)
