# Для --values используйте type=int, nargs="+".
# Флаг --positions задаётся через action="store_true".
# Для доступа к числу и его позиции используйте values[i] и i.
import sys
import argparse
import arrays

def main():
    inp = sys.argv
    inp.remove('main_copy.py')
    inp.remove('--values')
    for i in range(len(inp)):
        inp[i] = int(inp[i])
    print(inp)

if __name__ == '__main__':
    main()
    

def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()