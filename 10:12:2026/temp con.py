temp = float(input("temp:"))
cel = temp - 32 * 5 / 9
far = temp * 9 / 5 + 32
if temp > 100:
    print("high temp")
elif temp > 0:
    print("normal")
else:
    print("low temp")
while True:
    print("what conversion ?")
    print("1 - c to f")
    print("2 - f to c")
    print("3 -exit")
    ch= int(input("ch: "))
    if ch == 1:
        print(far)
        break;
    elif ch == 2:
        print(cel)
        break;
    elif ch == 3:
        break;

    