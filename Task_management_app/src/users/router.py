from fastapi import APIRouter,  Depends, status, Request
from sqlalchemy.orm import Session
from src.users.dtos import UserSchema, UserResponseSchema, LoginUser
from src.utils.db import get_db
from src.users import controller
from typing import List


user_routes =  APIRouter(prefix = "/users")

@user_routes.post("/register", response_model = UserResponseSchema,  status_code = status.HTTP_201_CREATED)
async def UserRegister(body:UserSchema, db:Session = Depends(get_db)):
    return await controller.UserRegister(body, db)


@user_routes.get("/allusers", response_model = List[UserResponseSchema], status_code  = status.HTTP_200_OK)
def get_all_users(db:Session = Depends(get_db)):
    return controller.get_all_users(db)

@user_routes.post("/login")
def login(body:LoginUser, db:Session = Depends(get_db)):
    return controller.Login(body, db)

@user_routes.get("/is_auth", status_code  = status.HTTP_200_OK , response_model = UserResponseSchema)
def is_auth(request:Request, db:Session = Depends(get_db)):
    return controller.is_authentication(request,db)
