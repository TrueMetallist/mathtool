import random
import os
import sys

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1000000
MAX_SEARCH = 1000

def write_numbers(path, values): 
    with open(path, 'w', encoding='utf-8') as f: 
        f.write('\n'.join(map(str, values)))

def notinp():
    line = input("Введите числа через пробел: ").strip()
    if not line:
        return []
    parts = line.replace(",", " ").split()
    result = []
    for p in parts:
        try:
            result.append(int(p))
        except ValueError:
            print(f"Предупреждение: пропущено некорректное значение «{p}»")
    return result

def reading(inp):
    with open(inp, 'r') as file:
        cont = [int(l) for l in file.read().strip().splitlines()]
    return cont

def filling(c, low, high, seed, out):
    if c <= MAX_COUNT and low >= MIN_VALUE and high <= MAX_VALUE:
        os.truncate(out, 0)
        with open(out, 'a') as file:
            random.seed(seed)
            for i in range (1, c):
                a = random.randint(low, high)
                file.write(str(a) + '\n')
        return 0
    else:
        return 1

def search(inp, target):

    for i in range(len(inp) - 1):
        if inp[i] > inp[i + 1]:
            sys.stderr.write("Массив не отсортирован")
            sys.exit(1)

    left, right = 0, len(inp) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if inp[mid] == target:
            return mid
        elif inp[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return None

def shuffle(values, seed=None):
    # Перемешивание Фишера–Йетса на месте; j выбирается из 0..i включительно.
    rng = random.Random(seed)
    for i in range(len(values) - 1, 0, -1):
        j = rng.randint(0, i)
        values[i], values[j] = values[j], values[i]
    return None

def partition(array, left, right, rng):
    q = rng.randint(left, right)
    array[q], array[right] = array[right], array[q]
    pivot = array[right]
    i = left
    for j in range(left, right):
        if array[j] <= pivot:
            array[i], array[j] = array[j], array[i]
            i += 1
    array[i], array[right] = array[right], array[i]
    return i

def statistic(values, k, seed=None):
    if isinstance(k, bool) or not isinstance(k, int):
        raise ValueError("k должно быть целым числом")
    if len(values) == 0:
        raise ValueError("список пуст")
    if k < 1 or k > len(values):
        raise ValueError("k вне диапазона 1..len(values)")
    rng = random.Random(seed)         
    target = k - 1                    
    left = 0
    right = len(values) - 1
    while left < right:              
        p = partition(values, left, right, rng)
        if target == p:
            return values[p]
        if target < p:
            right = p - 1
        else:
            left = p + 1
    return values[left]

