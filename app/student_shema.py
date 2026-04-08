from pathlib import Path
import sys
from pydantic import BaseModel,EmailStr,Field,field_validator,ValidationError
from datetime import date,datetime
from typing import Optional
import re

parent_dir= Path(__file__).parent.parent
sys.path.append(str(parent_dir))

from app.data_for_backend import Major

class SStudents(BaseModel):
    student_id:int
    phone_number:str=Field(default=...,description='Номер телефона в международном формате, начинающийся с + ')
    first_name:str=Field(default=...,min_length=1,max_length=50,description='Имя студента')
    last_name:str=Field(default=...,min_length=1,max_length=50,description='Фамилия студента')
    date_of_birth:date=Field(default=...,description='День рождения студента в формате ГГГГ-ММ-ДД')
    email:EmailStr=Field(default=...,description='Электроная почта студента')
    address:str=Field(default=...,min_length=10,max_length=200,description='Адрес студента')
    enrollment_year:int=Field(default=...,ge=2002,description='Год поступления студента')
    major:Major=Field(default=...,description='Специальность студента')
    course:int=Field(default=...,ge=1,le=6,description='Курс студента, в Университете существует 6 курсов')
    special_notes:Optional[str]=Field(default=None,max_length=500)

    @field_validator('phone_number')
    @classmethod
    def validator_phone_number(cls,values:str,)->str:
        if not re.match(r'\+\d{1,15}$',values):
            return '+' + ''.join(re.findall(r'\d+',values))
        return values
    
    @field_validator('date_of_birth')
    @classmethod
    def validator_birthday(cls,values:date)->date:
        if  values >= datetime.now().date():
            raise ValueError('Дата рождения должна быть в прошлом')
        return values
    
    @field_validator('enrollment_year')
    @classmethod
    def validator_enrollment_yearr(cls,values: int)->int:
        if values > datetime.now().date().year:
            raise ValueError('Cтудент мог поступить в университет только в прошлом')
        return values
    
class Student (BaseModel):
    student_id:Optional[int]=None
    phone_number:Optional[str]=Field(default=None,description='Номер телефона в международном формате, начинающийся с + ')
    first_name:Optional[str]=Field(default=None,description='Имя студента')
    last_name:Optional[str]=Field(default=None,description='Фамилия студента')
    date_of_birth:Optional[date]=Field(default=None,description='День рождения студента в формате ГГГГ-ММ-ДД')
    email:Optional[EmailStr]=Field(default=None,description='Электроная почта студента')
    address:Optional[str]=Field(default=None,max_length=200,description='Адрес студента')
    enrollment_year:Optional[int]=Field(default=None,description='Год поступления студента')
    major:Optional[Major]=Field(default=None,description='Специальность студента')
    course:Optional[int]=Field(default=None,description='Курс студента, в Университете существует 6 курсов')
    special_notes:Optional[str]=Field(default=None)

    def find_not_None(self):
        student_data= self.model_dump(exclude_none=True)
        return student_data
    

