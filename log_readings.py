import csv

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

with open("sensors.csv", mode="w", newline="") as file:
    writer = csv.writer(file)

    
    writer.writerow(["Sensor", "Reading1", "Reading2", "Reading3"])

   
    

    for sensor, readings in sensors.items():
        writer.writerow([sensor] + readings)

print("data saved to log.csv")

sensors_nested = {}

with open("sensors.csv", mode="r") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        sensor = row[0]
        readings = list(map(float, row[1:]))

        sensors_nested[sensor] = {
            "readings": readings
        }


def avgi(sensor_data):
    readings = sensor_data["readings"]
    return sum(readings) / len(readings)

def mini(sensor_data):
    return min(sensor_data["readings"])

def maxi(sensor_data):
    return max(sensor_data["readings"])

for i in sensors_nested:
    print(
        f"\n{i} - "
        f"Ave: {avgi(sensors_nested[i])} "
        f"Min: {mini(sensors_nested[i])} "
        f"Max: {maxi(sensors_nested[i])}"
    )



