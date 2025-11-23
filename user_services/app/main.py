from fastapi import FastAPI
from app.routes import user

app = FastAPI(title="Ecom User Service")
app.include_router(user.router)
