from jose import jwt
from datetime import datetime, timedelta 
from auth.models import User

KEY = 'ILIASKEY'
ALGORITHM = 'HS256'

def generate_access_token(user_db: User, expiry: int = 5):
    user_dict = {'sub': user_db.username, 'is_admin': user_db.is_admin}
    user_dict.update({'exp': datetime.utcnow() + timedelta(minutes=expiry)})

  
    access_token = jwt.encode(user_dict, KEY, ALGORITHM)


    return access_token
    