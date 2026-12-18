def notinp(line):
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


def write_numbers(path, values): 
    with open(path, 'w', encoding='utf-8') as f: 
        f.write('\n'.join(map(str, values)))


def reading(inp):
    with open(inp, 'r') as file:
        cont = [int(l) for l in file.read().strip().splitlines()]
    return cont


def earlier(a, b, descending):
    if descending:
        return a > b
    return a < b


def merge(values, ord, ind):
    if len(values) > 1:
        _merge_sort(values, 0, len(values) - 1, ord, ind)
    return values, ind


def _merge_sort(values, left, right, descending, ind):
    if left >= right:
        return 0
    mid = (left + right) // 2 
    _merge_sort(values, left, mid, descending, ind)
    _merge_sort(values, mid + 1, right, descending, ind)
    _merge(values, left, mid, right, descending, ind)


def _merge(values, left, mid, right, descending, ind):
    result = []
    i, j = left, mid + 1

    while i <= mid and j <= right:
        if earlier(values[j], values[i], descending):
            result.append(values[j])
            ind[j] = values[j]
            j += 1
        else:
            result.append(values[i])
            ind[i] = values[i]
            i += 1

    while i <= mid:        
        result.append(values[i])
        ind[i] = values[i]
        i += 1

    while j <= right:     
        result.append(values[j])
        j += 1
    for k in range(len(result)):
        values[left:right + 1] = result
    return