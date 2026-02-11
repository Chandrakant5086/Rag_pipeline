from fastapi import FastAPI

app=FastAPI()

fake_item=[{'item_name':'foo'},{'item_name':'Bar'},{'item':'baz'}]

@app.get('/items/')
def read_item(skip:int=0,limit:int=10):
    return fake_item[skip:skip +limit]
