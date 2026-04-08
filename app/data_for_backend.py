from enum import Enum

"""Перечисление строк для работы со специальностями в университете"""
class Major(str,Enum):
    informatics='Информатика'
    economincs='Экономика'
    law='Право'
    medicine='Медицина'
    engineering='Инженирия'
    languages='Языки'
    ecology='Экология'
    biology='Биология'
    psihology='Психология'
    history='История'
    math='Математика'


    

