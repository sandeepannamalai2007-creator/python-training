# Q3 - Largest Repeated Digit
n = input()
count = [0] * 10

for digit in n:
    count[int(digit)] += 1

answer = -1
for i in range(9, -1, -1):
    if count[i] > 1:
        answer = i
        break

print(answer)
