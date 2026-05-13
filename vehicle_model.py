def update_vehicle(speed, acc):
    dt = 0.1  # time step

    speed = speed + acc * dt

    if speed < 0:
        speed = 0

    return speed