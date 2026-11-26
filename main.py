from fastapi import FastAPI
from app.routers import notes, users, category
from app.database import engine, Base
from app import models

Base.metadata.create_all(engine)

app = FastAPI()
app.include_router(notes.router)
app.include_router(users.router)
app.include_router(category.router)