
from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float 
    height: float 
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @computed_field
    @property 
    def bmi(self) -> float:   # ✅ Added type annotation (important!)
        return round(self.weight / (self.height ** 2), 2)
    
def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('BMI', patient.bmi)

patient_info = {
    'name': 'ram',
    'email': 'abc@icici.com',
    'age': 65,   # ✅ integer now
    'weight': 45,
    'height': 1.45,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {'phone': '5614250', 'emergency': '554545'}
}
    
patient1 = Patient(**patient_info)
update_patient_data(patient1)
