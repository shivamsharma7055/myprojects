from pydantic import BaseModel

class TaskSchema(BaseModel):
     title:  str
     description: str =  "None"
     is_completed : bool =  False



class TaskResponseSchema(BaseModel):
     task_id: int
     title:  str
     description: str
     is_completed : bool 
     user_id : int | None