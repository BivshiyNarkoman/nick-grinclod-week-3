sensors = {
    "front": [],
    "left": [],
    "right": []
}

for i in sensors:
    print(f"\nEnter 3 readings for the {i} sensor:")
    for j in range(3):
        reading = float(input(f"  Reading {j + 1}: "))

        sensors[i].append(reading)

print("\nSensor readings:")
for i, j in sensors.items():
    print(f"{i.capitalize()}: {j[0]} ---> {j[-1]}  change {j[-1]-j[0]} increase ")


print("\nAll readings:")
for sensor, readings in sensors.items():
    print(f"{sensor.capitalize()}: {readings}")