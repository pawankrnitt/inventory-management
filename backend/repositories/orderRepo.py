from sqlalchemy.orm import Session
from models.order import Order, OrderItem

def getOrder(db: Session, orderId: int):
    return db.query(Order).filter(Order.id == orderId).first()

def getOrders(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Order).offset(skip).limit(limit).all()

def createOrder(db: Session, orderData: dict, itemsData: list):
    dbOrder = Order(**orderData)
    db.add(dbOrder)
    db.commit()
    db.refresh(dbOrder)

    for item in itemsData:
        dbItem = OrderItem(orderId=dbOrder.id, **item)
        db.add(dbItem)
    db.commit()
    db.refresh(dbOrder)
    return dbOrder

def deleteOrder(db: Session, orderId: int):
    dbOrder = getOrder(db, orderId)
    if dbOrder:
        db.delete(dbOrder)
        db.commit()
    return dbOrder
