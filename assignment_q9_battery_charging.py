# Q9 - Battery Charging Simulator
n = int(input())
commands = input().split()

battery = 30

for command in commands[:n]:
    if command == "S":
        break
    elif command == "C":
        battery += 10
        if battery > 100:
            battery = 100
    elif command == "U":
        battery -= 15
        if battery < 0:
            battery = 0

    if battery == 100:
        break

print("Final Battery:", str(battery) + "%")
