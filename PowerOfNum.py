def power(x, n):
    if n == 0:
        return 1
    return x * power(x, n - 1)

# Input
x, n = map(int, input().split())
print(power(x, n))
