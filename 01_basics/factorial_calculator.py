# Factorial Calculator
#a>0

def number(a):
    if a == 0:
        return 1
    else:
        return a * number(a-1)
