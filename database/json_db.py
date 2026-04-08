from pathlib import Path
import sys

parent_dir= Path(__file__).parent.parent
sys.path.append(str(parent_dir))

from json_db_lite import JSONDatabase
from app.student_shema import SStudents,Student
from datetime import date



""""Работа с файлом students.json, как с nosql Базой данных, для увеличения функциальности"""

json_bd=JSONDatabase(file_path=str(parent_dir/'students.json'))

def json_to_dict_to_list():
    return json_bd.get_all_records()

def add_student(student:SStudents):
    student_dict=student.model_dump()
    if student_dict.get('date_of_birth'):
        student_dict['date_of_birth']=student_dict['date_of_birth'].isoformat()
    json_bd.add_records(student_dict)
    return True

def upd_student(find_data:Student,new_data:Student):

    json_bd.update_record_by_key(find_data.find_not_None(),new_data.find_not_None())
    return True

def dell_student(student:SStudents):
    json_bd.delete_record_by_key(key='student_id',value=student.student_id)
    return True