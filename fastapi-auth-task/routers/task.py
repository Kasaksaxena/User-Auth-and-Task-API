from fastapi import APIRouter,Depends,HTTPException
from sqlmodel import Session,select
from database import engine
from models.task import Task
from schemas.task import TaskCreate,TaskUpdate
from utils.auth import get_current_user
from fastapi import Query
from sqlalchemy import asc,desc
from typing import Optional

router=APIRouter(prefix="/task", tags=["Tasks"])

@router.post("/create")
def create_task( task : TaskCreate, user_id: int =Depends(get_current_user)):
    with Session(engine) as session:
        new_task=Task(
            title=task.title,
            description=task.description,
            user_id=user_id
        )
        session.add(new_task)
        session.commit()
        session.refresh(new_task)
        return new_task
    
@router.get("/get")
def get_task(
    user_id:int =Depends(get_current_user),
    skip:int = Query(0,ge=0),       
    limit:int =Query(10, le=100),
    search: Optional[str]=None,
    completed:Optional[bool]=None,
    sort: str ="created_at",
    order: str= "desc"
    ):
    with Session(engine) as session:
        query= session.exec(
            select(Task).where (Task.user_id==user_id)
        )
        if search:
            query=query.where(Task.title.ilike(f"{search}%"))
        
        if completed is not None:
            query= query.where(Task.completed == completed)
            
        if sort == "created_at":
            query= query.order_by(
                desc(Task.created_at) if order =="desc" else asc(Task.created_at)
            )
        
        query= query.offset(skip).limit(limit)
        
        return session.exec(query).all()
    
@router.put("/update/{task_id}")
def update_task(task_id:int,task_data :TaskCreate, user_id=Depends(get_current_user)):
    with Session(engine) as session:
        task = session.exec(
            select(Task).where(Task.id==task_id, Task.user_id== user_id)
        ).first()
        if not task:
            raise HTTPException(status_code=404, detail="Task Not Found")
        
        for key, value in task_data.model_dump(exclude_unset=True).items():
            setattr(task, key, value)

        session.add(task)
        session.commit()
        session.refresh(task)
        return task

        
        
@router.delete("/delete/{task_id}")
def delete_task(task_id :int ,user_id : int = Depends(get_current_user)):
    with Session(engine) as session:
        task= session.exec(
            select(Task).where( Task.id== task_id,Task.user_id==user_id)
        ).first()
        
        if not task:
            raise HTTPException(status_code=404 , detail= "Task not found")
        
        session.delete(task)
        session.commit()
        return {"message" : "Task deleted "}