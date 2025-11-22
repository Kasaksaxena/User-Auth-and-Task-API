from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status" :"ok"}

@app.get("/hello")
def hello(name:str = "Guest"):
    return {"message" :f"Hello {name}!"}