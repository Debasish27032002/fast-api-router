from fastapi import FastAPI
from app.accounts.routers import router as accounts_router
from app.products.routers import router as products_router

app = FastAPI()

@app.get("/")
async def home():
    return {"message": "Hello World"}

app.include_router(accounts_router, prefix="/accounts", tags=["accounts"])
app.include_router(products_router, prefix="/products", tags=["products"])