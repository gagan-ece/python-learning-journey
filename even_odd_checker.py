#Even Odd checker

def number(a):
    if a % 2 == 0:
        print("Even:", a)
    else:
        print("Odd:", a)
      
num = int(input("Enter a number: "))
number(num)
