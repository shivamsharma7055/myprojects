from sqlalchemy import Column, String, Boolean, Integer , ForeignKey
from src.utils.db import Base

class TaskModel(Base):
    __tablename__ = "user_task"

    task_id =  Column(Integer, primary_key = True )
    title = Column(String)
    description = Column(String , default = "None")
    is_completed = Column(Boolean, default = False)
    user_id = Column(Integer, ForeignKey("user_table.id", ondelete = "CASCADE"))


