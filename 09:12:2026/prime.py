num = int(input("num: "))
for i in range(2, num):
        if num % i == 0:
            print(i,"is prime")
        else:
            print(i, "is non prime")