from fastapi import  APIRouter

router = APIRouter()

@router.get("/products")
async def products():
    return {"msg" :"Products list retrieved successfully"}

