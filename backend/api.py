import numpy as np
from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel

import backend.db as db

app = FastAPI()

@app.get("/get_sources")
def get_sources():
    return {'sources': db.get_sources()}

class UData(BaseModel):
    filename: str
    H: list
    V: list
@app.post("/upload_data")
def get_sources(req: UData):
    db.upload_data(req.filename, req.H, req.V)

class GData(BaseModel):
    filename: str
@app.post("/get_data")
def get_sources(req: GData):
    data =  db.get_data(req.filename)
    return {'Hour': [i[2] for i in data], 'Trafic': [i[3] for i in data]}