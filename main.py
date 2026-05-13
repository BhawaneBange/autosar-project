from rte import RTE
from swc_sensor import sensor_read
from swc_controller import acc_controller
from swc_actuator import actuator_apply
from vehicle_model import update_vehicle
from plot import live_plot, update_plot

import time

# Initialize RTE
rte = RTE()

# Initial conditions
speed = 20.0        # ego vehicle speed (m/s)
distance = 50.0     # distance to front vehicle (m)
front_speed = 15.0  # front vehicle speed (m/s)

# For live plotting
fig, ax, speed_data, distance_data = live_plot()

print("\n===== AUTOSAR ACC vECU STARTED =====\n")

# Simulation loop
for t in range(100):

    # --- SENSOR SWC ---
    sensor_read(rte, speed, distance)

    # --- CONTROLLER SWC ---
    acc_controller(rte)

    # --- ACTUATOR SWC ---
    acc = actuator_apply(rte)

    # --- VEHICLE UPDATE ---
    speed = update_vehicle(speed, acc)

    # --- DISTANCE UPDATE (REALISTIC PHYSICS) ---
    dt = 0.1
    distance = distance + (front_speed - speed) * dt

    # --- SAFETY CONDITION ---
    if distance > 40:
        mode = "CRUISE"
    elif distance > 10:
        mode = "FOLLOW"
    else:
        mode = "EMERGENCY"

    # --- STORE DATA FOR GRAPH ---
    speed_data.append(speed)
    distance_data.append(distance)

    print("====================================")
    print(f"Mode          : {mode}")
    print(f"Time Step     : {t}")
    print(f"Speed         : {speed:.2f} m/s")
    print(f"Distance      : {distance:.2f} m")
    print(f"Acceleration  : {acc:.2f} m/s²")
    print("====================================")
    # --- LIVE GRAPH UPDATE ---
    update_plot(ax, speed_data, distance_data)

    # --- DELAY (REAL-TIME EFFECT) ---
    time.sleep(0.1)

print("\n===== SIMULATION COMPLETE =====\n")
