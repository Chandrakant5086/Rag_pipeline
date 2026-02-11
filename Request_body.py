from fastapi import FastAPI
from my_first import BaseModel

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

app = FastAPI()

@app.post("/items/")
def read_item(item: Item):
    return item


    