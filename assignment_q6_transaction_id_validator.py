# Q6 - Payment Transaction ID Validator
tid = input()

if len(tid) == 6:
    total = 0
    even = 0

    for digit in tid:
        d = int(digit)
        total += d
        if d % 2 == 0:
            even += 1

    if total % 3 == 0 and tid[0] != tid[-1] and even >= 2:
        print("Valid Transaction ID")
    else:
        print("Invalid Transaction ID")
else:
    print("Invalid Transaction ID")
