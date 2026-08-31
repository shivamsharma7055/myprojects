from src.users.dtos import UserSchema, LoginUser
from sqlalchemy.orm import Session
from src.users.models import UserModel
from fastapi import HTTPException , status , Request
from pwdlib import PasswordHash
from src.utils.settings import setting
import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime, timedelta
from src.utils.mail import simple_send

password_hash = PasswordHash.recommended()

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def get_password_hash(password):
    return password_hash.hash(password)

async def UserRegister(body:UserSchema, db:Session):
    data =  body.model_dump()
    is_user = db.query(UserModel).filter(UserModel.username == data["username"]).first()
    if is_user:
        raise HTTPException(400, detail = "Username already exist..")

    is_email = db.query(UserModel).filter(UserModel.email == data["email"]).first()
    if is_email:
       raise HTTPException(400, detail = "email already exist..")

    hash_password = get_password_hash(data["password"])

    new_user  =  UserModel(name =  data["name"], username = data["username"], hash_password = hash_password, email = data["email"] )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    res =  await simple_send([new_user.email])

    return new_user


def get_all_users(db:Session):
    user = db.query(UserModel).all()
    return user




def Login(body:LoginUser, db:Session):
    data = body.model_dump()
    user = db.query(UserModel).filter(UserModel.username == data["username"]).first()
    if not user:
        raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED, detail = "Wrong username entered...")

    password = db.query(UserModel).filter(UserModel.hash_password == get_password_hash(data["password"])).first()
    if not verify_password(data["password"], user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail = "Wrong password entered...")

    time =  datetime.now() + timedelta(minutes=setting.EXP_TIME)
    token =  jwt.encode({"id":user.id , "exp":time.timestamp()},  setting.SECRET_KEY, setting.ALGORITHM)

    return {"Token": token}

def is_authentication(request:Request , db:Session):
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
