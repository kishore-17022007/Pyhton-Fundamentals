num = int(input())
temp = num
r = 0
while temp > 0:
    d = temp % 10
    r = r * 10 + d
    temp = temp // 10
if num == r:
        print("palindrome")
else:
        print("not plaindrome")