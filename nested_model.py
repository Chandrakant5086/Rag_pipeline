from pydantic import BaseModel
from fastapi import FastAPI


app=FastAPI()
class Address(BaseModel):
    city:str
    state:str
    pin:str

class Patient(BaseModel):
    name:str
    gender:str 
    age:int 
    address:Address 

@app.post('/patient')
def crate_patient(patient:Patient):
    return {'message':f'{patient.name} lives in {patient.address.city}'}

