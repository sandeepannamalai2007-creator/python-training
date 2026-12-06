# Q2 - Magic Number
n = int(input())

while n > 9:
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    n = total

if n == 1:
    print("Magic Number")
else:
    print("Not a Magic Number")
