from fastapi import APIRouter
from models.user_model import UserRegister,UserLogin
router = APIRouter(prefix='/api/auth')

@router.post('/register')
def register(user: UserRegister):
    return user


@router.post('/login')
def login(user: UserLogin):
    return user