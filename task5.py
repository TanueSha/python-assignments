'''Задача 5. Запуск из командной строки
Напишите код, который запускается из командной строки и получает на вход путь
до директории на ПК. 
Соберите информацию о содержимом в виде объектов namedtuple. 
Каждый объект хранит: имя файла без расширения или название каталога, расширение, если это файл, флаг каталога, название родительского
каталога. В процессе сбора сохраните данные в текстовый файл используя
логирование.

'''
import os
import logging
from collections import namedtuple
from argparse import ArgumentParser

FileInfo = namedtuple('FileInfo', ['name', 'extension', 'is_directory', 'parent_directory'])

def setup_logging():
    """Настройка логирования в файл"""
    logging.basicConfig(
        filename='directory_contents.log',
        level=logging.INFO,
        format='%(asctime)s - %(message)s',
        encoding='utf-8'
    )

def analyze_directory(directory_path):
    """
    Анализирует содержимое директории и собирает информацию в виде объектов namedtuple
    """
    if not os.path.exists(directory_path):
        raise ValueError(f"Путь '{directory_path}' не существует")
    
    if not os.path.isdir(directory_path):
        raise ValueError(f"Путь '{directory_path}' не является директорией")
    
    parent_dir = os.path.basename(os.path.abspath(directory_path))
    
    logging.info(f"=== Начало анализа директории: {directory_path} ===")
    
    try:
        items = os.listdir(directory_path)
    except PermissionError:
        raise ValueError(f"Нет доступа к директории '{directory_path}'")
    
    for item in sorted(items):
        item_path = os.path.join(directory_path, item)
        
        is_dir = os.path.isdir(item_path)
        
        if is_dir:
            file_info = FileInfo(
                name=item,
                extension=None,
                is_directory=True,
                parent_directory=parent_dir
            )
        else:
            name, extension = os.path.splitext(item)
            file_info = FileInfo(
                name=name,
                extension=extension.lstrip('.') if extension else '',
                is_directory=False,
                parent_directory=parent_dir
            )
        
        extension_display = file_info.extension if file_info.extension else 'N/A'
        type_display = "Directory" if file_info.is_directory else "File"
        
        log_message = f"{file_info.name} | {extension_display} | {type_display} | {file_info.parent_directory}"
        
        logging.info(log_message)
    
    logging.info(f"=== Анализ завершен. Обработано элементов: {len(items)} ===\n")

def main():
    """Основная функция для работы из командной строки"""
    parser = ArgumentParser(description="Сбор информации о содержимом директории")
    parser.add_argument('directory', type=str, help="Путь к анализируемой директории")
    
    args = parser.parse_args()
    
    setup_logging()
    
    try:
        analyze_directory(args.directory)
        print(f"✅ Информация о директории '{args.directory}' успешно записана в файл 'directory_contents.log'")
    except Exception as e:
        print(f"❌ Ошибка: {e}")

if __name__ == '__main__':
    main()