from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from auth.schemas import UserRegister, UserResponse, UserLogin
from database import get_db
from auth.services import AuthService
from auth.repositories import UserRepository


router = APIRouter()


@router.post('/register', response_model=UserResponse)
def register(user_data: UserRegister, db: Session = Depends(get_db)):
    respository = UserRepository(db)
    service = AuthService(respository)
    return service.register(user_data)





@router.post('/login')
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    respository = UserRepository(db)
    service = AuthService(respository)
    return service.login(user_data)






@router.get('/profile')
def get_profile():
    pass

