from typing import Optional
from sqlmodel import Field,SQLModel
from datetime import datetime,timezone
class Task(SQLModel,table=True):
    id:Optional[int]=Field(default=None,primary_key=True)
    title:str
    description:Optional[str]=None
    completed:bool =False
    created_at :datetime= Field(default_factory= lambda: datetime.now(timezone.utc))
    user_id:int=Field(foreign_key="user.id")