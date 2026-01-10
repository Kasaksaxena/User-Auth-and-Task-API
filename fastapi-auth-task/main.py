from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import create_db
from schemas.user import UserCreate
from routers import task,auth

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        create_db()
        print("✅ Database connected")
    except Exception as e:
        print("❌ Database connection failed:", e)
        raise e
    yield

    
app = FastAPI(lifespan=lifespan)

@app.get("/health")
def health():
    return {"status" :"ok"}

@app.get("/hello")
def hello(name:str = "Guest"):
    return {"message" :f"Hello {name}!"}

@app.post("/user")
def create_user(user:UserCreate):
    return {"recieved": user}

app.include_router(auth.router)
app.include_router(task.router)