attendance = {
    "Arun": [1, 1, 0, 1, 1, 1, 0],
    "Bala": [1, 0, 1, 1, 1, 0, 1]
}

for name, days in attendance.items():
    print(name, "Present:", sum(days))