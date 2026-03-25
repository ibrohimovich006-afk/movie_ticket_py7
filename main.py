from fastapi import FastAPI
from api.v1.exam import router as exam_router

app = FastAPI()
app.include_router(exam_router)