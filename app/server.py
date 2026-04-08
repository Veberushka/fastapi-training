from fastapi import FastAPI, Depends
import sys
from pathlib import Path
from typing import Optional
import requests
import uvicorn
from student_shema import SStudents,Student


parent_dir = Path(__file__).parent.parent

sys.path.append(str(parent_dir))

from database.json_db import json_to_dict_to_list,add_student,dell_student,upd_student

# Получаем путь к JSON
path_to_json = parent_dir / 'students.json'

app = FastAPI()

def run_server():
    uvicorn.run('app.server:app')

'''Дальше идут декодеры, работающие с FastAPI'''

@app.get("/")
def home_page():
    return {"message": "Привет, Никита!"}

@app.get('/students',response_model=list[SStudents])
def get_all_students(filters:Student = Depends()):
    
    students= json_to_dict_to_list()

    for key,value in filters.find_not_None().items():
        if isinstance(value,str):
            students = [s for s in students if s[key].lower()==value.lower()]
        else:
            students = [s for s in students if s[key]==value]

    return students
    

@app.get('/students/{course}',response_model=list[SStudents])
def get_all_students_course(course:int,filters:Student=Depends()):
    all_students_course=[]
    for i in json_to_dict_to_list():
        if i["course"]== course:
            all_students_course.append(i)
  
    for key,values in filters.find_not_None().items():
        if key=='course':
            continue
        if isinstance(values,str):
            all_students_course = [s for s in all_students_course if s[key].lower()==values.lower()]
        else:
            all_students_course = [s for s in all_students_course if s[key]==values]

    return all_students_course

@app.post('/add_student')
def add_student_handler(student:SStudents):
    check=add_student(student)
    if check:
        return {'message':'Студент успешно добавлен'}
    else:
        return {'message':'Ошибка при добавлении студента'}

@app.delete('/delete_student')
def delete_student_handler(student:SStudents):
    check = dell_student(student)
    if check:
        return {'message':'Студент успешно удален'}
    else:
        return {'message':'Ошибка при удалении студента'}
    
@app.put('/update_students')
def update_students_handler(students:Student,updates:Student):
    check=upd_student(students,updates)
    if check:
        return {'message':'Информация успешно обновлена'}
    else:
        return {'message':'Ошибка при обновлении'}
    
if __name__ == '__main__':
    run_server()