from fastapi import FastAPI
import os
import sys
from typing import Optional
import requests
import uvicorn


# Получаем путь к директории текущего скрипта
script_dir = os.path.dirname(os.path.abspath(__file__))

# Переходим на уровень выше
parent_dir = os.path.dirname(script_dir)

sys.path.append(parent_dir)

from utils import json_to_dict_list

# Получаем путь к JSON
path_to_json = os.path.join(parent_dir, 'students.json')

app = FastAPI()

def run_server():
    uvicorn.run('app.server:app')

'''Дальше идут декодеры, работающие с FastAPI'''

@app.get("/")
def home_page():
    return {"message": "Привет, Никита!"}

@app.get('/students')
def get_all_students(
course : Optional[int] = None, 
major: Optional[str]=None,
enrollment_year : Optional[int]=None,
id:Optional[int]=None):
    
    students= json_to_dict_list(path_to_json)

    if (course is None) and (major is None) and (enrollment_year is None) and (id is None):
        return students
    else:
        if course is not None:
            students = [s for s in students if s["course"] == course]
        if major is not None:
            students = [s for s in students if s["major"].lower()== major.lower()]    
        if enrollment_year is not None:
            students = [s for s in students if s["enrollment_year"]== enrollment_year]
        if id is not None:
            students=[s for s in students if s['student_id']==id]
        return students
    

@app.get('/students/{course}')
def get_all_studetnts_course(
    course:int,
    major: Optional[str] =None,
    enrollment_year: Optional[int]=None):

    all_students_course=[]
    for i in json_to_dict_list(path_to_json):
        if i["course"]== course:
            all_students_course.append(i)
    if major is None and enrollment_year is None:
        return all_students_course
    else:
        if major is not None:
            all_students_course = [s for s in all_students_course if s["major"].lover()==major.lover()]
        if enrollment_year is not None:
            all_students_course = [s for s in all_students_course if s["enrollment_year"]== enrollment_year]
        return all_students_course
    
if __name__ == '__main__':
    run_server()