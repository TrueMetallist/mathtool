import argparse
import random
import sys
from calc import equation
from calc import stats
from calc import ser
import time
from calc import arrays
from calc import sort
from calc import integration

# Константа диапазона сохранена из исходного кода
con = range(-10000, 10001)
dip = range(1, 10001)

def main():
    # Основной парсер с описанием и сырой текстовой справкой для сохранения форматирования
    parser = argparse.ArgumentParser(
        prog='mathtool',
        description='Решение уравнений вида A*x^2 + B*x + C = 0 и другие математические утилиты.',
        formatter_class=argparse.RawTextHelpFormatter
    )
    
    # Подкоманды (solve, stats, series, integrate, fill, sort)
    subparsers = parser.add_subparsers(dest='command', required=True, help='Доступные команды')

    # --- Подкоманда solve ---
    solve_parser = subparsers.add_parser('solve', help='Решение квадратного уравнения A*x^2 + B*x + C = 0')
    solve_parser.add_argument('-a', '--a', type=int, required=False, help='Коэффициент A')
    solve_parser.add_argument('-b', '--b', type=int, required=False, help='Коэффициент B')
    solve_parser.add_argument('-c', '--c', type=int, required=False, help='Коэффициент C')

    # --- Подкоманда stats ---
    stats_parser = subparsers.add_parser('stats', help='Статистика по числам из файла или stdin')
    stats_parser.add_argument('--input', type=str, help='Путь к входному файлу')

    # --- Подкоманда series ---
    series_parser = subparsers.add_parser('series', help='Работа с числовыми рядами')
    series_parser.add_argument('--func', type=str, required=True, help='Название функции ряда') 
    group = series_parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--terms', type=int, help='Вычислить сумму N членов')
    group.add_argument('--eps', type=float, help='Вычислить сумму с точностью eps')

    # --- Подкоманда integrate ---
    int_parser = subparsers.add_parser('integrate', help='Численное интегрирование')
    int_parser.add_argument('--func', type=str, required=True, choices=['ratio', 'root'], help='Функция для интегрирования')
    int_parser.add_argument('--from', dest='from_', type=float, required=True, help='Нижний предел интегрирования')
    int_parser.add_argument('--to', type=float, required=True, help='Верхний предел интегрирования')
    int_parser.add_argument('--steps', type=int, required=True, help='Количество шагов разбиения')

    # --- Подкоманда fill ---
    fill_parser = subparsers.add_parser('fill', help='Заполнение массива чисел')
    fill_parser.add_argument('-c', '--count', required=True, type=int, help='Количество чисел от 1 до 1 000 000')
    fill_parser.add_argument('--min', required=False, type = int, default = -100, help='Нижний предел числа')
    fill_parser.add_argument('--max', required=False, type = int, default = 100, help='Верхний предел числа')
    fill_parser.add_argument('--seed', required=False, type=float, help='Семя числа')
    fill_parser.add_argument('-o1', '--output1', required=False, type=str, help='Файл для массива')

    # --- Подкоманда sort ---
    sort_parser = subparsers.add_parser('sort', help='Сортировка массива')
    sort_parser.add_argument('-m', '--method', required=True, choices=['bubble', 'selection', 'insertion', 'counting', 'quick', 'merge', 'heap'], help='Метод сортировки')
    sort_parser.add_argument('--order', required=False, default=True, help='По возрастанию или по убыванию')
    sort_parser.add_argument('-i', '--input_', dest='input_', required=False, type=str, help='Файл с исходным массивом')
    sort_parser.add_argument('-o2', '--output2', required=False, type=str, help='Файл с отсортированным массивом')

    # --- Подкоманда search ---
    search_parser = subparsers.add_parser('search', help='Поиск элемента массива')
    search_parser.add_argument('-i', '--inp', required=False, help='Входной файл для поиска')
    search_parser.add_argument('-v', '--value', required=True, help='Искомый элемент')

# --- Подкоманда select ---
    select_parser = subparsers.add_parser('select', help='Поиск k-й порядковой статистики')
    select_parser.add_argument('-k', '--rank', type=int, required=True, help='Номер статистики от 1 до длины массива')
    select_parser.add_argument('-i', '--input', type=str, required=False, help='Файл с исходным массивом')
    select_parser.add_argument('--seed', type=int, default=None, help='Начальное значение генератора')

    # --- Подкоманда shuffle ---
    shuffle_parser = subparsers.add_parser('shuffle', help='Перемешивание массива (Фишер-Йетс)')
    shuffle_parser.add_argument('-i', '--input', type=str, required=False, help='Файл с исходным массивом')
    shuffle_parser.add_argument('--seed', type=int, default=None, help='Начальное значение генератора')
    shuffle_parser.add_argument('-o3', '--output3', type=str, required=False, help='Файл с перемешанным массивом')

    args = parser.parse_args()

    if args.command == 'solve':
        # Если коэффициенты не переданы через флаги, запрашиваем их интерактивно
        if None in (args.a, args.b, args.c):
            try:
                if args.a is None:
                    args.a = int(input('Введите коэффициент A: '))
                if args.b is None:
                    args.b = int(input('Введите коэффициент B: '))
                if args.c is None:
                    args.c = int(input('Введите коэффициент C: '))
            except ValueError:
                sys.stderr.write('Недопустимый ввод: коэффициенты должны быть целыми числами\n')
                sys.exit(1)
        
        if not (args.a in con and args.b in con and args.c in con):
            sys.stderr.write('Коэффициенты должны быть в диапазоне ', min(con), ' ; ', max(con))
            sys.exit(1)
        
        res = equation.Calc(args.a, args.b, args.c, con)
        if res == None:
            sys.stderr.write('Нет действительных корней')
        elif len(res) == 1:
            print("x =",round(float(res[0]), 2))
        elif len(res) == 2:
            print('x1 =', round(res[0], 2), '; x2 =',round(res[1], 2))

    elif args.command == 'stats':
        if args.input:
            stats.inp(args.input)
        else:
            with open('notinp.txt', 'w') as file:
                print('Вводите числа (пустая строка для завершения):')
            
                while True:
                    line = input('-- ')
                    if not line.strip():
                        break
                    parts = line.split()

                    for part in parts:
                        if part.lstrip('-').isdigit():
                            file.write(f"{part}\n")
                        else:
                            sys.stderr.write(f'Недопустимый символ "{part}", пропущено\n')
            stats.inp('notinp.txt')

    elif args.command == 'series':
        if args.func == 'third' or args.func == 'sqplus': 
            if args.terms is not None:
                if args.terms in dip:
                    ser.terms(args.func, args.terms)
                else:
                    sys.stderr.write('Выход за рамки диапозона от '+str(min(dip))+' до '+str(max(dip)))
                    sys.exit(1)
            elif args.eps is not None:
                if 0 < args.eps < 1:
                    ser.epsil(args.func, args.eps)
                else:
                    sys.stderr.write('Выход за рамки диапозона')
                    sys.exit(1)
        else:
            sys.stderr.write('Неверный ввод')
            sys.exit(1)

    elif args.command == 'integrate':
        if args.steps > 0 and args.from_ <= args.to:
            if args.func == 'ratio':
                if args.from_ > 0:
                    integration.ratio(args.from_, args.to, args.steps)
                else:
                    sys.stderr.write('Недопустимая область')
                    sys.exit(1)
            elif args.func == 'root':
                integration.root(args.from_, args.to, args.steps)
            else:
                sys.stderr.write('Неверный ввод')
                sys.exit(1)
        else:
            sys.stderr.write('Кол-во шагов должно быть целым положительным числом, from должно быть меньше или равно to')
            sys.exit(1)

    elif args.command == 'fill':
        if args.output1 is not None:
            rez = arrays.filling(args.count+1, args.min, args.max, args.seed, args.output1)
            if rez == 0:
                print('Completed Sucsessfully')
            elif rez == 1:
                sys.stderr.write('Выход за пределы значений min и max')
                sys.exit(1)
        else:
            out = []
            random.seed(args.seed)
            for i in range(args.count):
                out.append(random.randint(args.min, args.max))
            for j in range(len(out)):
                print(out[j])
            
    elif args.command == 'sort':
        start_time = time.perf_counter()

        if args.method == 'bubble':
            if args.input_ is None:
                args.input_ = arrays.notinp()
            else:
                args.input_ = arrays.reading(args.input_)
            res = sort.bubble(args.input_, args.order == 'asc')
            if args.output2 is not None:
                arrays.write_numbers(args.output2, res)
            else:
                for i in range(len(res)):
                    print(res[i])
            print('Completed')

        elif args.method == 'selection':
            if args.input_ is None:
                args.input_ = arrays.notinp()
            else:
                args.input_ = arrays.reading(args.input_)
            res = sort.selection(args.input_, args.order == 'asc')
            if args.output2 is not None:
                arrays.write_numbers(args.output2, res)
            else:
                for i in range(len(res)):
                    print(res[i])
            print('Completed')

        elif args.method == 'insertion':
            if args.input_ is None:
                args.input_ = arrays.notinp()
            else:
                args.input_ = arrays.reading(args.input_)
            res = sort.insertion(args.input_, args.order == 'asc')
            if args.output2 is not None:
                arrays.write_numbers(args.output2, res)
            else:
                for i in range(len(res)):
                    print(res[i])
            print('Completed')

        elif args.method == 'counting':
            if args.input_ is None:
                args.input_ = arrays.notinp()
            else:
                args.input_ = arrays.reading(args.input_)
            res = sort.counting(args.input_, args.order == 'asc')
            if args.output2 is not None:
                arrays.write_numbers(args.output2, res)
            else:
                for i in range(len(res)):
                    print(res[i])
            print('Completed')

        elif args.method == 'quick':
            if args.input_ is None:
                args.input_ = arrays.notinp()
            else:
                args.input_ = arrays.reading(args.input_)
            start_time = time.perf_counter()                                                                      
            sort.quick(args.input_, descending=(args.order == 'desc'))                                              
            end_time = time.perf_counter()                                                                          
            if args.output2 is not None:                                                                            
                with open(args.output2, 'w', encoding='utf-8') as f:                                               
                    f.write('\n'.join(str(v) for v in args.input_))                                                 
                print(f"Записано элементов: {len(args.input_)} в файл {args.output2}")                             
            else:                                                                                                   
                print(' '.join(str(v) for v in args.input_))                                                       
            print('Completed')                                                                           
            print(f"Время операции sort (quick): {end_time - start_time:.6f} с", file=sys.stderr)

        elif args.method == 'merge':                                                                                
            if args.input_ is None:                                                                                 
                args.input_ = arrays.notinp()                                                                     
            else:                                                                                                   
                args.input_ = arrays.reading(args.input_)                                                                                                                              
            swaps = sort.merge(args.input_, args.order == 'desc')                                                                                                                       
            if args.output2 is not None:                                                                            
                with open(args.output2, 'w', encoding='utf-8') as f:                                               
                    f.write('\n'.join(str(v) for v in args.input_))                                                
                print(f"Записано элементов: {len(args.input_)} в файл {args.output2}")                             
            else:                                                                                                   
                print('\n'.join(str(v) for v in args.input_))                                                       
            print('Массив отсортирован. Обменов:', swaps)                                                                           

        elif args.method == 'heap':                                                                                 
            if args.input_ is None:                                                                                 
                args.input_ = arrays.notinp()                                                                       
            else:                                                                                                   
                args.input_ = arrays.reading(args.input_)                                                           
            start_time = time.perf_counter()                                                                        
            sort.heap(args.input_, descending=(args.order == 'desc'))                                               
            end_time = time.perf_counter()                                                                          
            if args.output2 is not None:                                                                           
                with open(args.output2, 'w', encoding='utf-8') as f:                                               
                    f.write('\n'.join(str(v) for v in args.input_))                                                 
                print(f"Записано элементов: {len(args.input_)} в файл {args.output2}")                             
            else:                                                                                                   
                print('\n'.join(str(v) for v in args.input_))                                                       
            print('Массив отсортирован.')                                                                           
            print(f"Время операции sort (heap): {end_time - start_time:.6f} с", file=sys.stderr)                                     

    elif args.command == 'search':
        if args.inp is None:
            args.inp = arrays.notinp()
        else:
            args.inp = arrays.reading(args.inp)
        res = arrays.search(args.inp, int(args.value))
        if res != None:
            print('Число найдено, индекс: ', res)
        else:
            print('Элемент не найден')

    elif args.command == 'select':
        try:
            values = arrays.reading(args.input)
        except (OSError, ValueError) as exc:
            sys.stderr.write('Ошибка данных: ' + str(exc) + '\n')
            sys.exit(1)
        try:
            value = arrays.statistic(values, args.rank, seed=args.seed)
        except ValueError as exc:
            sys.stderr.write('Ошибка данных: ' + str(exc) + '\n')
            sys.exit(1)
        print('Значение порядковой статистики: ' + str(value))

    elif args.command == 'shuffle':
        try:
            values = arrays.reading(args.input)
        except (OSError, ValueError) as exc:
            sys.stderr.write('Ошибка данных: ' + str(exc) + '\n')
            sys.exit(1)
        if not values:
            sys.stderr.write('Ошибка данных: пустой ввод\n')
            sys.exit(1)
        arrays.shuffle(values, seed=args.seed)
        if args.output3:
            try:
                arrays.write_numbers(args.output3, values)
            except OSError as exc:
                sys.stderr.write('Ошибка записи: ' + str(exc) + '\n')
                sys.exit(1)
            print(str(len(values)) + ' элементов записано в ' + args.output3)
        else:
            print('\n'.join(map(str, values)))
        print('Массив перемешан.')
      
if __name__ == '__main__':
    main()