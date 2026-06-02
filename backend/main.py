from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import product_router, customer_router, order_router


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventory & Order Management API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(product_router.router)
app.include_router(customer_router.router)
app.include_router(order_router.router)

@app.get("/")
def readRoot():
    return {"message": "Welcome to the Inventory & Order Management API"}
