from fastapi import FastAPI
from database import create_table
from auth.routes import router


create_table()


app = FastAPI()


app.include_router(router)



