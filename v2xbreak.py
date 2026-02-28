import tkinter as tk
from tkinter import scrolledtext
import random
import threading
import time
import winsound
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# --------------------------
# Random Data Generators
# --------------------------

car_prefixes = ["Falcon", "Thunder", "Shadow", "Viper", "Raptor", "Phantom", "Blaze", "Storm"]
lanes = ["Left", "Middle", "Right"]

def random_car_name():
    return random.choice(car_prefixes) + "-" + str(random.randint(100,999))

# --------------------------
# Main Window
# --------------------------

root = tk.Tk()
root.title("BrakeGuard V2X AI - Predictive Collision Engine")
root.geometry("1000x900")
root.configure(bg="black")

risk_value = tk.IntVar(value=20)
accidents_prevented = tk.IntVar(value=0)
incident_log = []

# --------------------------
# Title Section
# --------------------------

tk.Label(root, text="ACE-001 (Your Vehicle)", fg="cyan", bg="black",
         font=("Arial", 22, "bold")).pack(pady=10)

speed_label = tk.Label(root, text="Speed: 90 km/h | Lane: Right",
                       fg="white", bg="black", font=("Arial", 14))
speed_label.pack()

risk_label = tk.Label(root, text="Collision Risk: 20%",
                      fg="yellow", bg="black", font=("Arial", 18, "bold"))
risk_label.pack(pady=10)

action_label = tk.Label(root, text="System Action: Monitoring",
                        fg="orange", bg="black", font=("Arial", 14))
action_label.pack()

# --------------------------
# Broadcast Network Section
# --------------------------

broadcast_label = tk.Label(root,
    text="Broadcast Network: Idle",
    fg="cyan", bg="black", font=("Arial", 13, "bold"))
broadcast_label.pack(pady=5)

network_status_label = tk.Label(root,
    text="Connected Vehicles: 0 | Signal: Stable",
    fg="white", bg="black", font=("Arial", 11))
network_status_label.pack()

# --------------------------
# Comparison Mode
# --------------------------

comparison_label = tk.Label(root,
    text="WITH SYSTEM: Safe Intervention\nWITHOUT SYSTEM: High Probability Collision",
    fg="white", bg="black", font=("Arial", 12))
comparison_label.pack(pady=10)

# --------------------------
# Accidents Prevented Counter
# --------------------------

counter_label = tk.Label(root,
    text="Accidents Prevented: 0",
    fg="lime", bg="black", font=("Arial", 14, "bold"))
counter_label.pack()

# --------------------------
# Live Risk Graph
# --------------------------

fig, ax = plt.subplots(figsize=(5,3))
ax.set_title("Live Collision Risk")
ax.set_ylim(0,100)
ax.set_xlim(0,50)
line, = ax.plot([], [])

canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack()

risk_history = []

def update_graph():
    if len(risk_history) > 50:
        risk_history.pop(0)
    line.set_xdata(range(len(risk_history)))
    line.set_ydata(risk_history)
    ax.set_xlim(0, max(50, len(risk_history)))
    canvas.draw()

# --------------------------
# Insurance Data Logging Window
# --------------------------

log_window = scrolledtext.ScrolledText(root, width=110, height=8)
log_window.pack(pady=10)

def log_event(message):
    log_window.insert(tk.END, message + "\n")
    log_window.see(tk.END)

# --------------------------
# Black Box Download
# --------------------------

def download_report():
    if not incident_log:
        log_event("No incidents recorded.")
        return

    filename = "BrakeGuard_Incident_Report.txt"
    with open(filename, "w") as f:
        f.write("BrakeGuard V2X AI - Incident Report\n")
        f.write("="*60 + "\n\n")

        for event in incident_log:
            f.write(f"Time: {event['time']}\n")
            f.write(f"Risk Level: {event['risk']}%\n")
            f.write(f"Vehicles Alerted: {event['vehicles']}\n")
            f.write(f"Acknowledged: {event['acknowledged']}\n")
            f.write(f"Lane: {event['lane']}\n")
            f.write(f"System Action: {event['action']}\n")
            f.write(f"Outcome: {event['status']}\n")
            f.write("-"*60 + "\n")

    log_event("Incident Report Downloaded Successfully.")

download_btn = tk.Button(root,
    text="Download Incident Report",
    bg="darkblue", fg="white",
    font=("Arial", 12, "bold"),
    command=download_report)
download_btn.pack(pady=5)

# --------------------------
# Popup From Other Cars Perspective
# --------------------------

def show_other_driver_popup(car_name, lane):
    popup = tk.Toplevel(root)
    popup.title(f"{car_name} Alert")
    popup.geometry("320x180")
    popup.configure(bg="darkred")

    tk.Label(popup,
             text=f"{car_name}\nLane: {lane}\n⚠ EMERGENCY BRAKE ALERT RECEIVED ⚠",
             fg="white", bg="darkred",
             font=("Arial", 12, "bold")).pack(expand=True)

    popup.after(3000, popup.destroy)

# --------------------------
# Simulation Logic
# --------------------------

def simulate_risk():
    while True:
        time.sleep(1)

        new_risk = random.randint(10,100)
        risk_value.set(new_risk)
        risk_label.config(text=f"Collision Risk: {new_risk}%")

        risk_history.append(new_risk)
        update_graph()

        if new_risk > 80:
            action_label.config(text="System Action: AUTO ALERT + BRAKE CONTROL")
            winsound.Beep(1000, 500)

            accidents_prevented.set(accidents_prevented.get() + 1)
            counter_label.config(
                text=f"Accidents Prevented: {accidents_prevented.get()}")

            car_name = random_car_name()
            lane = random.choice(lanes)

            connected_vehicles = random.randint(5,15)
            acknowledged = random.randint(3, connected_vehicles)

            broadcast_label.config(
                text=f"Emergency Broadcast Sent to {connected_vehicles} Nearby Vehicles"
            )

            network_status_label.config(
                text=f"Acknowledged: {acknowledged} | Signal: Strong"
            )

            show_other_driver_popup(car_name, lane)

            event_data = {
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "risk": new_risk,
                "vehicles": connected_vehicles,
                "acknowledged": acknowledged,
                "lane": lane,
                "action": "Auto Alert + Brake Control",
                "status": "Accident Prevented"
            }

            incident_log.append(event_data)

            log_event(f"{car_name} | Lane: {lane} | Risk: {new_risk}% | Broadcast Sent to {connected_vehicles}")

        else:
            action_label.config(text="System Action: Monitoring")
            broadcast_label.config(text="Broadcast Network: Idle")
            network_status_label.config(text="Connected Vehicles: Stable | Signal: Normal")

# --------------------------
# Start Simulation Thread
# --------------------------

thread = threading.Thread(target=simulate_risk, daemon=True)
thread.start()

root.mainloop()