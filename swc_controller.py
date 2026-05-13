prev_error = 0
integral = 0

def acc_controller(rte):
    global prev_error, integral

    distance = rte.read("distance")
    speed = rte.read("speed")

    # 🔥 Time headway model (VERY IMPORTANT)
    time_headway = 1.5   # seconds
    min_distance = 5     # minimum safety

    desired_distance = min_distance + speed * time_headway

    error = distance - desired_distance

    # PID tuning (improved)
    kp = 0.3
    ki = 0.01
    kd = 0.08

    integral += error
    derivative = error - prev_error

    acc = kp * error + ki * integral + kd * derivative

    # Limits
    acc = max(min(acc, 2), -4)

    # Emergency braking
    if distance < min_distance:
        acc = -5

    prev_error = error

    rte.write("acceleration", acc)