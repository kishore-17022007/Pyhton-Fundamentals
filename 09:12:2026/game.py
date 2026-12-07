for a in range(1, 50):
    if a % 3 == 0:
        print("fizz")
    elif a % 5 == 0:
        print("buzz")
    elif a  % 3 and a % 5 == 0:
        print("fizzbuzz")
    else:
        print(a)
