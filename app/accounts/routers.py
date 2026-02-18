from fastapi import  APIRouter

router = APIRouter()

@router.get("/login")
async def login():
    return {"msg" :"Login successful"}

@router.get("/signup")
async def signup():
    return {"msg" :"Signup successful"}

@router.get("/logout")
async def logout():     
    return {"msg" :"Logout successful"}

@router.get("/change-password")
async def change_password():
    return {"msg" :"Password changed successfully"}
