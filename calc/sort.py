
def bubble(inp, ord, out):
    for i in range(len(inp)-1):
        swapped = False
        for j in range(len(inp)-1-i):
            if ord == 'asc':
                if inp[j]>inp[j+1]:
                    inp[j], inp[j+1] = inp[j+1], inp[j]
                    swapped = True
            elif ord == 'desc':
                if inp[j]<inp[j+1]:
                    inp[j], inp[j+1] = inp[j+1], inp[j]
                    swapped = True
        if not swapped:
            break
    if out is not None:
        with open(out, 'w') as outp:
            for t in range(len(inp)):
                outp.write(str(inp[t]) + '\n')
    else:
        for i in range(len(inp)):
            print(inp[i])

def selection(inp, ord, out):
    n = len(inp)
    for i in range(n-1):
        minmaxInd = i
        for j in range(i+1, n):
            if ord == 'asc':
                if inp[j] < inp[minmaxInd]:
                    minmaxInd = j
            elif ord == 'desc':
                if inp[j] > inp[minmaxInd]:
                    minmaxInd = j
        if minmaxInd != i:
            inp[i], inp[minmaxInd] = inp[minmaxInd], inp[i]
    if out is not None:
        with open(out, 'w') as outp:
            for t in range(len(inp)):
                outp.write(str(inp[t]) + '\n')
    else:
        for i in range(len(inp)):
            print(inp[i])

def insertion(inp, ord, out):
        n = len(inp)
        for i in range(n):
            key = inp[i]
            j = i-1
            if ord == 'asc':
                while j >= 0 and inp[j] > key:
                    inp[j+1] = inp[j]
                    j -= 1
            elif ord == 'desc':
                while j >= 0 and inp[j] < key:
                    inp[j+1] = inp[j]
                    j -= 1
            inp[j+1] = key
        if out is not None:
            with open(out, 'w') as outp:
                    for t in range(len(inp)):
                        outp.write(str(inp[t]) + '\n')
        else:
            for i in range(len(inp)):
                print(inp[i])         

def counting(inp, ord, out):

    minV = min(inp)
    maxV = max(inp)
    rang = maxV - minV + 1

    count = [0] * rang
    for i in inp:
        count[i-minV] += 1
    if ord == 'asc':
        for j in range(1, rang):
            count[j] += count[j-1]
    elif ord == 'desc':
            for j in range(rang-2, -1, -1):
                count[j] += count[j + 1]

    outp = [0] * len(inp)

    for i in reversed(inp):
        index = i - minV
        outp[count[index]-1] = i
        count[index] -= 1

    for i in range(len(inp)):
        inp[i] = outp[i]
    with open(out, 'w') as outp:
        for t in range(len(inp)):
            outp.write(str(inp[t]) + '\n')

# calc/sorting.py

def earlier(a, b, descending):
    """a должно стоять раньше b в результате. Сравнение строгое:
    равные значения не стоят раньше друг друга."""
    if descending:
        return a > b
    return a < b


def quick(values, descending=False):
    if len(values) < 2:
        return
    _quick(values, 0, len(values) - 1, descending)


def _quick(values, left, right, descending):
    # меньшая часть — рекурсивно, большая — смена границ и повтор в цикле:
    # глубина стека O(log n), RecursionError на 100 000 элементов не возникает
    while left < right:
        pivot = values[(left + right) // 2]  # сохранённое значение, не индекс
        i, j = left, right
        while i <= j:
            while i <= right and earlier(values[i], pivot, descending):
                i += 1
            while j >= left and earlier(pivot, values[j], descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1  # после обмена оба индекса сдвигаются и при равных
        if (j - left) <= (right - i):
            _quick(values, left, j, descending)
            left = i
        else:
            _quick(values, i, right, descending)
            right = j


def merge(values, descending=False):
    if len(values) > 1:
        _merge_sort(values, 0, len(values) - 1, descending)


def _merge_sort(values, left, right, descending):
    if left >= right:
        return
    mid = (left + right) // 2
    _merge_sort(values, left, mid, descending)
    _merge_sort(values, mid + 1, right, descending)
    _merge(values, left, mid, right, descending)


def _merge(values, left, mid, right, descending):
    result = []
    i, j = left, mid + 1
    while i <= mid and j <= right:
        # раньше(j, i): при равенстве условие ложно -> первым берётся левая половина
        if earlier(values[j], values[i], descending):
            result.append(values[j])
            j += 1
        else:
            result.append(values[i])
            i += 1
    while i <= mid:        # остаток левой части (может быть пустым)
        result.append(values[i])
        i += 1
    while j <= right:      # остаток правой части
        result.append(values[j])
        j += 1
    values[left:right + 1] = result


def heap(values, descending=False):
    n = len(values)
    for i in range(n // 2 - 1, -1, -1):   # построение кучи; n - размер, не индекс
        _sift(values, i, n, descending)
    for end in range(n - 1, 0, -1):       # конец больше не участвует в куче
        values[0], values[end] = values[end], values[0]
        _sift(values, 0, end, descending)


def _sift(values, i, size, descending):
    while True:
        chosen = i
        for c in (2 * i + 1, 2 * i + 2):
            if c < size and earlier(values[chosen], values[c], descending):
                chosen = c
        if chosen == i:
            return
        values[i], values[chosen] = values[chosen], values[i]
        i = chosen
# Для массива из 2000 элементов:
# Bubble: 0.126531 сек.
# Selection: 0.066974 сек.
# Insertion: 0.050787 сек.
# Counting: 0.001876 сек.