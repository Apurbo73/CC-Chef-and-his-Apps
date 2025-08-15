import math
n = int (input())
for _ in range (n):
    a,b,c,d = map(int,input().split())
    e=a-(b+c)
    if e>=d:
        print (0)
    elif e+b>=d or e+c>=d:
        print(1)
    else:
        print (2)