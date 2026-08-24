from src.users.dtos import UserSchema
from sqlalchemy.orm import Session
from src.users.models import UserModel
from fastapi import HTTPException
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

def UserRegister(body:UserSchema, db:Session):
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

    return new_user



def get_all_users(db:Session):
    user = db.query(UserModel).all()
    return user