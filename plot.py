import matplotlib.pyplot as plt

def live_plot():
    plt.ion()
    fig, ax = plt.subplots()

    ego_speed_data = []
    front_speed_data = []

    return fig, ax, ego_speed_data, front_speed_data


def update_plot(ax, ego_speed, front_speed):
    ax.clear()

    # 🔵 Ego vehicle
    ax.plot(ego_speed, label="Ego Vehicle Speed (m/s)")

    # 🟠 Front vehicle
    ax.plot(front_speed, label="Front Vehicle distance (m/s)")

    ax.set_title("AUTOSAR ACC vECU Simulation")
    ax.set_xlabel("Time Step")
    ax.set_ylabel("Speed (m/s)")
    ax.legend()

    plt.pause(0.01)