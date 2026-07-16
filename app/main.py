from fastapi import FastAPI
from app.database import Base, engine
from app import models
from app.routers import auth_router
from app.routers import employee_router



app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Employee API"}

app.include_router(auth_router.router)
app.include_router(employee_router.router)

