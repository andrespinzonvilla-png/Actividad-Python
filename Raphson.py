import math

def f(x):
    return x - math.exp(-x)

def df(x):
    return 1 + math.exp(-x)

x = 0.5

for i in range(10):
    x = x - f(x)/df(x)
    print("Iteracion", i+1, ":", x)

print("Solucion aproximada:", x)