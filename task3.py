'''Задача 3. Планирование задач
Напишите функцию, которая принимает количество дней от текущей даты и
возвращает дату, которая наступит через указанное количество дней. 
Дополнительно, выведите эту дату в формате YYYY-MM-DD.

'''
from datetime import datetime, timedelta

def future_date(days_from_now):
    """
    Вычисляет дату через указанное количество дней от текущей даты.
    
    :param days_from_now: количество дней от текущей даты
    :return: дата в формате YYYY-MM-DD
    """
    
    current_date = datetime.now()
    
    time_delta = timedelta(days=days_from_now)
    
    result_date = current_date + time_delta
    
    formatted_date = result_date.strftime('%Y-%m-%d')
    
    return formatted_date

if __name__ == '__main__':
    days = 30
    future = future_date(days)
    print(f'Дата через {days} дней: {future}')
    
    print(f'Сегодня: {future_date(0)}')
    print(f'Вчера: {future_date(-1)}')
    print(f'Через неделю: {future_date(7)}')