import random

def sensor_read(rte, speed, distance):
    # Add small noise to simulate real sensors
    noisy_distance = distance + random.uniform(-0.5, 0.5)

    rte.write("speed", speed)
    rte.write("distance", noisy_distance)