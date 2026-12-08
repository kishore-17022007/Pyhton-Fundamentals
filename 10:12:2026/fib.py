n = int(input("num: "))
a = int(input("a: "))
b = int(input("b: "))
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b