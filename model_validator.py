from pydantic import BaseModel,EmailStr,model_validator
from typing import List,Dict,Optional

class Patient(BaseModel):
    name:str
    email:EmailStr
    age:int
    weight:float
    married:Optional[bool]
    allergies:List[str]
    
    contact_details:Dict[str,str]

    @model_validator(mode='after')
    def validate_emergency_contact(cls,model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError ('patients older then 60 must have  an  emergency contact')
        return model 
    
def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')

patient_info={'name':'nitish','email':'abc@icici.com','age':'10','weight':20,'married':True,'allergies':['pollen','dust'],'contact_details':{'phone':'02214354','emergency':'5648795'}}

patient1=Patient(**patient_info)
update_patient_data(patient1)