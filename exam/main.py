# Для --values используйте type=int, nargs="+".
# Флаг --positions задаётся через action="store_true".
# Для доступа к числу и его позиции используйте values[i] и i.
import sys
import argparse
import arrays

def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()

def main():
    parser = argparse.ArgumentParser(
        prog='exam',
        description='Сортировка массива',
        formatter_class=argparse.RawTextHelpFormatter
    )

    parser.add_argument('-v', '--values', type=int, required=True, nargs='+', help='Введите значения через пробел')

    args = parser.parse_args()

    res = args.values
    ind = []
    for i in range(len(res)):
        ind.append(i)
    res = arrays.merge(res,False, ind)
    print(*res)
    print(*ind)
if __name__ == '__main__':
    main()
