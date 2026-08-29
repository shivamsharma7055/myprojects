from fastapi import APIRouter , Depends, status
from src.tasks import controller
from src.tasks.dtos import TaskSchema, TaskResponseSchema
from src.utils.db import get_db
from sqlalchemy.orm import Session
from typing import List 
from src.users.models import UserModel 
from src.tasks.models import TaskModel
from src.utils.helpers import is_authentication

task_routes =  APIRouter(prefix = "/tasks")

@task_routes.post("/create", response_model =  TaskResponseSchema, status_code = status.HTTP_201_CREATED)
def create_task(body:TaskSchema, db:Session = Depends(get_db), user:UserModel = Depends(is_authentication)):
    return controller.create_task(body, db, user)

@task_routes.get("/all_task", response_model =  List[TaskResponseSchema], status_code = status.HTTP_200_OK)
def get_all_task(db:Session = Depends(get_db), user:UserModel = Depends(is_authentication)):
    return controller.get_tasks(db, user)


@task_routes.get("/one_task/{task_id}", response_model =  TaskResponseSchema, status_code = status.HTTP_200_OK)
def get_one_task(task_id:int,  db:Session = Depends(get_db),  user:UserModel = Depends(is_authentication)):
    return controller.get_task_by_id(task_id, db)


@task_routes.put("/update_task/{task_id}", response_model =  TaskResponseSchema, status_code = status.HTTP_201_CREATED)
def update_the_task(body:TaskSchema, task_id:int, db:Session = Depends(get_db), user:UserModel = Depends(is_authentication)):
    return controller.update_task(body, task_id, db)


@task_routes.delete("/delete_task/{task_id}" ,status_code = status.HTTP_204_NO_CONTENT)
def delete_the_task(task_id:int, db:Session = Depends(get_db), user:UserModel = Depends(is_authentication)):
    return controller.delete_task(task_id, db)
