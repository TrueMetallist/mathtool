import time
import random
from calc.sort import *

random.seed(42)
def generate(n):
    res = []
    for i in range(n):
        res.append(random.randint(-100, 100))
    return res
a = generate(2000)

def ti(m):
    b = a.copy()
    t = time.perf_counter()
    m(b, True)
    t = time.perf_counter() - t
    print(t)

ti(bubble)
ti(insertion)
ti(selection)
ti(counting)
ti(quick)
ti(merge)
ti(heap)