# Q10 - Lift Floor and Weight Validation
floors = int(input())
floor = int(input())
passengers = int(input())

weights = list(map(int, input().split()))
total = sum(weights[:passengers])

print("Total Weight:", total, "kg")

if total > 500:
    print("Lift Status: Overloaded")
    print("Lift Movement: Not Allowed")
else:
    print("Lift Status: Approved")
    presses = int(input())
    commands = input().split()
    invalid = ""

    for command in commands[:presses]:
        if command == "U":
            if floor < floors - 1:
                floor += 1
            else:
                invalid = "Maximum Floor Reached"
        elif command == "D":
            if floor > 0:
                floor -= 1
            else:
                invalid = "Ground Floor Reached"

    if invalid:
        print("Invalid Movement:", invalid)
    print("Final Floor:", floor)
