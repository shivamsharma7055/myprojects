from src.tasks.dtos import TaskSchema
from src.tasks.models import TaskModel
from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.users.models import UserModel

def create_task(body:TaskSchema, db:Session, user:UserModel):
    data =  body.model_dump()
    new_task  =  TaskModel(title = data["title"], description = data["description"],
                           is_completed = data["is_completed"], user_id = user.id)

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


def get_tasks(db:Session, user:UserModel):
    task =  db.query(TaskModel).filter(TaskModel.user_id == user.id).all()
    return task

def get_task_by_id(task_id:int, db):
    one_task =  db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail = "Incorrect task id")
    return one_task


def update_task(body:TaskSchema, task_id:int, db:Session):
    updated_task =  db.query(TaskModel).get(task_id)
    if not updated_task:
       raise HTTPException(404, detail = "Incorrect id")

    ##This code required all key along with values 
    # updated_task.title = body.title
    # updated_task.description = body.description
    # updated_task.is_completed = body.is_completed

    ##if you want to only update one key's value use this

    data =  body.model_dump()
    for keys, values in data.items():
          setattr(updated_task, keys, values) ##update_task.keys = values 
       
    db.add(updated_task)
    db.commit()
    db.refresh(updated_task)

    return updated_task



def delete_task(task_id:int, db:Session):
    deleted_task =  db.query(TaskModel).get(task_id)
    if not deleted_task:
        raise HTTPException(404, detail = "Incorrect id")

    db.delete(deleted_task)
    db.commit()

    return None
    
