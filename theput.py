from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Item(BaseModel):
    name:str
    price:float
    in_stock:bool

items={'item1':{'name':'pen','price':10,'in_stock':True}}

@app.put('/items/{item_id}')
def update_item(item_id:str, item:Item):
    items[item_id]=item.dict()
    return {'message':'item  id  successfuly updated', 'item':item[item_id]}

