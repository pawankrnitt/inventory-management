from sqlalchemy.orm import Session
from models.product import Product
from schemas.product import ProductCreate, ProductUpdate

def getProduct(db: Session, productId: int):
    return db.query(Product).filter(Product.id == productId).first()

def getProductBySku(db: Session, sku: str):
    return db.query(Product).filter(Product.sku == sku).first()

def getProducts(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Product).offset(skip).limit(limit).all()

def createProduct(db: Session, product: ProductCreate):
    dbProduct = Product(**product.model_dump())
    db.add(dbProduct)
    db.commit()
    db.refresh(dbProduct)
    return dbProduct

def updateProduct(db: Session, productId: int, product: ProductUpdate):
    dbProduct = getProduct(db, productId)
    if dbProduct:
        updateData = product.model_dump(exclude_unset=True)
        for key, value in updateData.items():
            setattr(dbProduct, key, value)
        db.commit()
        db.refresh(dbProduct)
    return dbProduct

def deleteProduct(db: Session, productId: int):
    dbProduct = getProduct(db, productId)
    if dbProduct:
        db.delete(dbProduct)
        db.commit()
    return dbProduct
