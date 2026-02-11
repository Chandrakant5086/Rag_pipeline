from pydantic import BaseModel, EmailStr, field_validator
from typing import Dict

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: list[str]
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']
        domain_name = value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        return value

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()

    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        raise ValueError('Age should be between 0 and 100')

def update_patient_data():
    patient_info = {
        'name': 'nitish',
        'email': 'abc@icici.com',
        'age': 40,
        'weight': 70.5,
        'married': True,
        'allergies': ['pollen', 'dust'],
        'contact_details': {'phone': '235468'}
    }

    patient1=Patient(**patient_info)
    print(patient1.name)
    print(patient1.age)
    print(patient1.allergies)
    print(patient1.married)
    print('updated')

    update_patient_data(patient1)
