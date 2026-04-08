from pathlib import Path
import requests
from typing import Optional
import threading
from server import run_server


parent_dir = Path(__file__).parent


def get_all_student_with_parametrs(course: Optional[int]=None,id:Optional[int]=None):
    url="http://127.0.0.1:8000/students"
    params={}
    if course is not None:
        params['course']= course 
    if id is not None:
        params['id'] = id
    response= requests.get(url,params=params if params else None)
    return response.json()

if __name__=='__main__':
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    students = get_all_student_with_parametrs(course=2)
    for i in students:
        print(i)







