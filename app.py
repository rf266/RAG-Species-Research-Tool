
from fastapi import FastAPI
from functions import pipeline
from fastapi.middleware.cors import CORSMiddleware
import functions
from pydantic import BaseModel
app = FastAPI()

class Query(BaseModel):
    query:str


app.add_middleware(
    CORSMiddleware, allow_origins=['http://localhost:5173/'], allow_methods=["POST"]
)

@app.post('/submit')
def get_input( payload:Query):
    return {"answer":str(functions.pipeline(payload.query))};