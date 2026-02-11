from typing import Union

from fastapi import FastAPI
from my_first import BaseModel

app = FastAPI()

@app.get('/')
def show():
    return {'massage':'hallo'}

@app.get('/blog/unpublished')
def show ():
    return {'data':'all unpublished data'}

@app.get("/blog/{id}")
def read_item(id):
    return {"data":'201'}










