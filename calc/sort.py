from calc import arrays
import time


def bubble(inp, ord):
    for i in range(len(inp)-1):
        swapped = False
        for j in range(len(inp)-1-i):
            if ord == False:
                if inp[j]>inp[j+1]:
                    inp[j], inp[j+1] = inp[j+1], inp[j]
                    swapped = True
            else:
                if inp[j]<inp[j+1]:
                    inp[j], inp[j+1] = inp[j+1], inp[j]
                    swapped = True
        if not swapped:
            break
    return inp


def selection(inp, ord):
    n = len(inp)
    for i in range(n-1):
        minmaxInd = i
        for j in range(i+1, n):
            if ord:
                if inp[j] > inp[minmaxInd]:
                    minmaxInd = j
            else:
                if inp[j] < inp[minmaxInd]:
                    minmaxInd = j
        if minmaxInd != i:
            inp[i], inp[minmaxInd] = inp[minmaxInd], inp[i]
    return inp


def insertion(inp, ord):
        n = len(inp)
        for i in range(n):
            key = inp[i]
            j = i-1
            if ord == False:
                while j >= 0 and inp[j] > key:
                    inp[j+1] = inp[j]
                    j -= 1
            else:
                while j >= 0 and inp[j] < key:
                    inp[j+1] = inp[j]
                    j -= 1
            inp[j+1] = key
        return inp      


def counting(inp, ord):

    pas = 0

    minV = min(inp)
    maxV = max(inp)
    rang = maxV - minV + 1

    count = [0] * rang
    for i in inp:
        count[i-minV] += 1
        pas += 1

    if ord == False:
        for j in range(1, rang):
            count[j] += count[j-1]
    else:
            for j in range(rang-2, -1, -1):
                count[j] += count[j + 1]

    outp = [0] * len(inp)

    for i in reversed(inp):
        index = i - minV
        outp[count[index]-1] = i
        count[index] -= 1
        pas += 1

    return outp
        

def earlier(a, b, descending):
    if descending:
        return a > b
    return a < b


def quick(values, descending=False):    
    if len(values) < 2:
        return
    _quick(values, 0, len(values) - 1, descending)


def _quick(values, left, right, descending):
    while left < right:
        pivot = values[(left + right) // 2]  
        i, j = left, right
        while i <= j:
            while i <= right and earlier(values[i], pivot, descending):
                i += 1
            while j >= left and earlier(pivot, values[j], descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1 
        if (j - left) <= (right - i):
            _quick(values, left, j, descending)
            left = i
        else:
            _quick(values, i, right, descending)
            right = j


def merge(values, ord):
    if len(values) > 1:
        swaps = _merge_sort(values, 0, len(values) - 1, ord)
        return swaps
    return 0


def _merge_sort(values, left, right, descending):
    if left >= right:
        return 0
    mid = (left + right) // 2 
    swapsL = _merge_sort(values, left, mid, descending)
    swapsR = _merge_sort(values, mid + 1, right, descending)
    swapsM = _merge(values, left, mid, right, descending)
    return swapsL+swapsM+swapsR


def _merge(values, left, mid, right, descending):
    result = []
    i, j = left, mid + 1
    swaps = 0

    while i <= mid and j <= right:
        if earlier(values[j], values[i], descending):
            result.append(values[j])
            j += 1
        else:
            result.append(values[i])
            i += 1
        swaps += 1

    while i <= mid:        
        result.append(values[i])
        i += 1
        swaps += 1

    while j <= right:     
        result.append(values[j])
        j += 1
        swaps += 1
    for k in range(len(result)):
        values[left:right + 1] = result
        swaps += 1
    return swaps


def heap(values, descending=False):
    n = len(values)
    for i in range(n // 2 - 1, -1, -1):   
        _sift(values, i, n, descending)
    for end in range(n - 1, 0, -1):     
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
# Quick: 0.001861 сек.
# Merge: 0.002540 сек.
# Heap: 0.003998 сек. 