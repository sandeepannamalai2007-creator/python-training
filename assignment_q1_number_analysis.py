# Q1 - Number Analysis in a Range
L, R = map(int, input().split())

count3 = 0
count5 = 0
total = 0
numbers = []

for i in range(L, R + 1):
    if i % 3 == 0 and i % 5 == 0:
        numbers.append(str(i))
        total += i
    elif i % 3 == 0:
        count3 += 1
    elif i % 5 == 0:
        count5 += 1

print("Numbers:", " ".join(numbers))
print("Count Divisible by 3 Only:", count3)
print("Count Divisible by 5 Only:", count5)
print("Sum Divisible by Both:", total)
