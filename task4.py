'''Задача 4. Опции и флаги
Напишите скрипт, который принимает два аргумента командной строки: число и
строку. Добавьте следующие опции:

● --verbose, если этот флаг установлен, скрипт должен выводить
дополнительную информацию о процессе.

● --repeat, если этот параметр установлен, он должен указывать,
сколько раз повторить строку в выводе.

'''
import argparse

def main():
    parser = argparse.ArgumentParser(description='Скрипт для обработки числа и строки с дополнительными опциями')
    
    parser.add_argument('number', type=int, help='Число для обработки')
    parser.add_argument('text', type=str, help='Текст для обработки')
    
    parser.add_argument('--verbose', action='store_true', 
                       help='Включить подробный вывод информации')
    parser.add_argument('--repeat', type=int, default=1,
                       help='Количество повторений строки (по умолчанию: 1)')
    
    args = parser.parse_args()
    
    if args.repeat < 1:
        parser.error("Значение --repeat должно быть положительным числом")
    
    if args.verbose:
        print("=== ДЕТАЛЬНАЯ ИНФОРМАЦИЯ ===")
        print(f"Полученное число: {args.number}")
        print(f"Полученный текст: '{args.text}'")
        print(f"Количество повторений: {args.repeat}")
        print("=" * 30)
    
    for i in range(args.repeat):
        print(f"Число: {args.number}, Текст: {args.text}")

if __name__ == '__main__':
    main()