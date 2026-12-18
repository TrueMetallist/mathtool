
def div(inp, c=0):
    if inp<2:
        return inp, c
    inp = inp/2
    res, cnt = div(inp, c+1)
    return res, cnt

res = div()
print(res)
# Вариант 8