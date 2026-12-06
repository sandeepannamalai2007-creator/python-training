# Q4 - Exactly K Divisors
N, K = map(int, input().split())

num = N + 1
while True:
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

    if count == K:
        print(num)
        break

    num += 1
