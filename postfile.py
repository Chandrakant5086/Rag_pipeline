from fastapi import FastAPI
from pydantic import BaseModel,PydanticUndefinedAnnotation

app=FastAPI()

class Item(BaseModel):
    name:str 
    price:float 
    in_stock:bool 
@app.post('/items/')
def create_item(items:Item):
    return {'message':'item created successfully','item':items}