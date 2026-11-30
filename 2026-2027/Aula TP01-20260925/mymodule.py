
#função recursiva
def myFactorial (n):
    if n == 0:
        return 1
    else:
        return n * myFactorial(n-1)
    