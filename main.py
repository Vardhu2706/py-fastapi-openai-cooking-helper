from fastapi import FastAPI
from app.db.session import engine, Base

def create_app():
    app = FastAPI()

    Base.metadata.create_all(bind=engine)
    
    return app