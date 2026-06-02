from sqlalchemy.orm import Session
from fastapi import HTTPException
from repositories import productRepo
from schemas.product import ProductCreate, ProductUpdate

async def createProduct(db: Session, product: ProductCreate):
    dbProduct = productRepo.getProductBySku(db, sku=product.sku)
    if dbProduct:
        raise HTTPException(status_code=400, detail="SKU already registered")
    return productRepo.createProduct(db=db, product=product)

async def getProducts(db: Session, skip: int = 0, limit: int = 100):
    items = productRepo.getProducts(db, skip=skip, limit=limit)
    from models.product import Product
    totalCount = db.query(Product).count()
    return items, totalCount

async def getProduct(db: Session, productId: int):
    dbProduct = productRepo.getProduct(db, productId=productId)
    if dbProduct is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return dbProduct

async def updateProduct(db: Session, productId: int, product: ProductUpdate):
    dbProduct = productRepo.getProduct(db, productId=productId)
    if dbProduct is None:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if product.sku and product.sku != dbProduct.sku:
        existing = productRepo.getProductBySku(db, sku=product.sku)
        if existing:
            raise HTTPException(status_code=400, detail="SKU already registered")
            
    return productRepo.updateProduct(db, productId, product)

async def deleteProduct(db: Session, productId: int):
    dbProduct = productRepo.getProduct(db, productId=productId)
    if dbProduct is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return productRepo.deleteProduct(db, productId=productId)
