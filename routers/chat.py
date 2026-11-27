from fastapi import APIRouter

router = APIRouter(
    prefix="chat",
    tags=['chat']
)

@router.post("/session")
async def new_session():
    pass

@router.get("/session")
async def sessions():
    pass

@router.get("/message")
async def message():
    pass

@router.get("/message")
async def messages():
    pass