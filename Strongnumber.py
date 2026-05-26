n = int(input("Enter number: "))
temp = n
s = 0
while n > 0:
    r = n % 10
    f = 1
    for i in range(1, r + 1):
        f = f * i
    s = s + f
    n = n // 10
if s == temp:
    print("Strong Number")
else:
    print("Not Strong Number")
    