import json 
"""Оставляю эти функции для истории, и возможности в будущем вспомнить ход мыслей.
   После подключения json_db_lite этот код не имеет смысла, поскольку в функциональностии и в подходе проигрывает
   этой библиотеке.
"""
def dict_list_to_json(dict_list:dict,filename):
    ''' Преобразование списка словарей в json
        Создает json file из списка словарей, ensure_ascii- кодирование вне ASCII не кодируются.
        Полученный json записывается в открытий файл.
    '''
    try:
        json_str=json.dumps(dict_list,ensure_ascii=False)
        with open(filename,'a',encoding='utf-8') as f:
            f.write(json_str)
        return json_str
    except () as e:
        print(f'Ошибка в преобразовании списка словарей к json :{e}')
        return None


def json_to_dict_list(filename):
    ''' Преобразование json в список словарей
        Мы считываем данные из файла, переданного в функцию,
        преобразуем строку в список словарей 
    '''
    try:
        with open(filename,'r',encoding='utf-8') as f:
            json_str=f.read()
            dict_list=json.loads(json_str)
        return dict_list 
    except () as e:
        print(f'Ошибка в преобразовании json в список словарей:{e}')
        return None