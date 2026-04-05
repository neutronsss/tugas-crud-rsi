from fastapi import FastAPI
from app.controllers import event_controller

app = FastAPI(title="Event RSI API")

app.include_router(event_controller.router)

@app.get("/")
def read_root():
    return {"message": "API siap digunakan"}