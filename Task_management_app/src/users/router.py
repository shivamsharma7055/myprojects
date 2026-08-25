from fastapi import APIRouter,  Depends, status
from sqlalchemy.orm import Session
from src.users.dtos import UserSchema, UserResponseSchema, LoginUser
from src.utils.db import get_db
from src.users import controller
from typing import List

user_routes =  APIRouter(prefix = "/users")

@user_routes.post("/register", response_model = UserResponseSchema,  status_code = status.HTTP_201_CREATED)
def UserRegister(body:UserSchema, db:Session = Depends(get_db)):
    return controller.UserRegister(body, db)


@user_routes.get("/all_users", response_model = List[UserResponseSchema], status_code  = status.HTTP_200_OK)
def get_all_users(db:Session = Depends(get_db)):
    return controller.get_all_users(db)

@user_routes.post("/login")
def login(body:LoginUser, db:Session = Depends(get_db)):
    return controller.Login(body, db)