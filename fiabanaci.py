def f7(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    elif n==2:
        return 1
    else:
        return f7(n-1)+f7(n-2)

print(f7(3))