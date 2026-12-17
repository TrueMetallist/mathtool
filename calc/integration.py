import math

def integrate(func, a, b, n):
    
    h = (b - a) / n 
    total_sum = 0.0

    for i in range(n):
        x_i = a + i * h
        total_sum += func(x_i)
        
    return total_sum * h

def root( a, b, steps):
    print('F(x) = sqr(x**2+1)')
    result = integrate(f_a, a, b, steps)
    print(result)

def ratio(a, b, steps):
    print('F(x) = x / (x + 1)')
    result = integrate(f_b, a, b, steps)
    print(result)

def f_a(x):
    return math.sqrt(x**2+1)

def f_b(x):
    return x/(x+1)