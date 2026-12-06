# Q5 - ATM PIN Security Analyzer
pin = input()

if len(pin) == 4:
    a, b, c, d = map(int, pin)
    even = 0
    odd = 0

    for digit in pin:
        if int(digit) % 2 == 0:
            even += 1
        else:
            odd += 1

    if pin != pin[0] * 4 and a + b != c + d and even > 0 and odd > 0:
        print("Secure PIN")
    else:
        print("Weak PIN")
else:
    print("Weak PIN")
