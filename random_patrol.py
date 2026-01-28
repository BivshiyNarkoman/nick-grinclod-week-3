sensors_nested = {
    "front": {"readings": []},
    "left":  {"readings": []},
    "right": {"readings": []}
}

sensors_noisy = {
    "front": {"readings": []},
    "left":  {"readings": []},
    "right": {"readings": []}
}

import random
for i in sensors_nested:
    
    for j in range(10):
        
        sensors_nested[i]["readings"].append(random.randint(5, 25))
        


def noisy_reading(base):
    noise = random.uniform(-0.5, 0.5)
    if random.random() < 0.1:  # 10% chance of glitch
        return 0
    return base + noise




for sensor in sensors_nested:
    for reading in sensors_nested[sensor]["readings"]:
        noisy_value = noisy_reading(reading)
        sensors_noisy[sensor]["readings"].append(noisy_value)

#for sensor in sensors_noisy:
    #print(f"{sensor} noisy readings: {[round(r,2) for r in sensors_noisy[sensor]['readings']]}")
num_readings = len(sensors_noisy["front"]["readings"])

def action(sensor_data):
    if sensor_data == 0:
        return "GLITCH"
    elif sensor_data < 10:
        return "STOP"
    elif sensor_data < 15:
        return "SLOW DOWN"
    else:
        return "MOVE FORWARD"

for i in range(num_readings):
    print(f"\nCheckpoint{i}")


    print("slow down")   
    print(
        f"Front: {sensors_noisy['front']['readings'][i]:.2f} | {action(sensors_noisy['front']['readings'][i])}\n"
        f"Left: {sensors_noisy['left']['readings'][i]:.2f} |  {action(sensors_noisy['left']['readings'][i])}\n"
        f"Right: {sensors_noisy['right']['readings'][i]:.2f} |{action(sensors_noisy['right']['readings'][i])}"
    )

