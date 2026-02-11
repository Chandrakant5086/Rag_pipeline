from pydantic import BaseModel, EmailStr, AnyUrl, Field,validate_email
from typing import List, Dict, Optional, Annotated 

class Patient(BaseModel):
    name:Annotated[str,Field(max_length=50,title='name of  the  patient',description='Give the name of the patient which has the less char 50', example=['Amit','sumit'])]
    email:EmailStr
    linkedin:AnyUrl
    age:int=Field(gt=0,lt=120)
    weight:Annotated[float,Field(gt=0,strict=True)]
    married: Annotated[Optional[str], Field(description='is the married or not')] = None
    allergies:Annotated[Optional[list[str]],Field( max_length=5)]
    contact_details:Dict[str,str]

def update_patient_data(patient:Patient):
    print (patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')
patient_info = {
    'name': 'Nitish',
    'email': 'abc@normal.com',  # Updated to a valid email address
    'linkedin': 'http://linkedin.com/1322',  # Renamed key to match the model
    'age': '30',
    'weight': 75.2,
    'contact_details': {'phone': '2323535'}
}

patient1=Patient(**patient_info)

update_patient_data(patient1)
