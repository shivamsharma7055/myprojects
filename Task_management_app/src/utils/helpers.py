from fastapi import Request, HTTPException , status , Depends
import jwt 
from jwt.exceptions import InvalidTokenError
from src.utils.db import get_db
from src.users.models import UserModel
from src.utils.db import setting
from sqlalchemy.orm import Session


def is_authentication(request:Request , db:Session = Depends(get_db)):
    try: 
        token =  request.headers.get("Authorization")
        if not token:
            raise  HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail = "You are unathorized.. ")
        
        # token  =  token.split()[-1]
        data = jwt.decode(token, setting.SECRET_KEY, setting.ALGORITHM)
        user_id  = data.get("id")

        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
          raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail = "You are unathorized.. ")
    
        return user
    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail = "You are unathorized..")
