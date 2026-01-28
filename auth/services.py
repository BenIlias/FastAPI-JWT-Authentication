from fastapi import HTTPException, status
from auth.schemas import UserRegister, UserLogin
from auth.repositories import UserRepository
from passlib.context import CryptContext
from auth.utilities import generate_access_token

pwd_context = CryptContext(schemes=["bcrypt"])


class AuthService():
       def __init__(self, user_repository: UserRepository):
              self.user_repository = user_repository
   
       def register(self, user_data: UserRegister):
              
              if self.user_repository.get_by_username(user_data.username):
                     raise HTTPException(status.HTTP_400_BAD_REQUEST, 
                                         detail="This user is already exists")
              
              if self.user_repository.get_by_email(user_data.email):
                     raise HTTPException(status.HTTP_400_BAD_REQUEST, 
                                         detail="his user is already exists")
              

              hashed_password = pwd_context.hash(user_data.password)
              user_dict = user_data.model_dump()      
              del user_dict['password']
              user_dict['hashed_password'] = hashed_password
              
              return self.user_repository.save_to_db(user_dict)
            

       def login(self, user_data: UserLogin):
              user = self.user_repository.get_by_email(user_data.email)

              if not user:
                     raise HTTPException(status.HTTP_400_BAD_REQUEST, 
                                         detail="Email or Password is not correct.",
                                         headers={"WWW-Authenticate": "Bearer"})

              

              if not pwd_context.verify(user_data.password, user.hashed_password):
                     raise HTTPException(status.HTTP_400_BAD_REQUEST, 
                                         detail="Email or Password is not correct.",
                                         headers={"WWW-Authenticate": "Bearer"})

              
              access_token = generate_access_token(user)

              return {'access_token': access_token, 'token_type': 'Bearer'}
                


