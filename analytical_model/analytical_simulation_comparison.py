
import csv
from pathlib import Path
from statistics import mean

# ==========================================
# STAGE 6: ANALYTICAL VS SIMULATION
# ==========================================

# Analytical model parameters
BUFFER_SIZE = 15
ARRIVAL_PROBABILITY = 0.4
SERVICE_PROBABILITY = 0.5
SLOT_MS = 0.1

# Input and output files
INPUT_FILE = Path("results/traffic_comparison.csv")
OUTPUT_FILE = Path("results/analytical_simulation_comparison.csv")


# ==========================================
# 1. Analytical queueing model
# ==========================================

def analytical_performance(arrival, service, capacity, slot_ms):

    rho = arrival / service

    weights = [1]

    for _ in range(capacity):
        weights.append(weights[-1] * rho)

    total = sum(weights)

    probabilities = [
        weight / total for weight in weights
    ]

    packet_loss = probabilities[-1]

    mean_packets = sum(
        n * probability
        for n, probability in enumerate(probabilities)
    )

    mean_delay = (
        mean_packets / (arrival * (1 - packet_loss))
    ) * slot_ms

    return packet_loss * 100, mean_delay, mean_packets


# ==========================================
# 2. Read simulation results
# ==========================================

random_loss = []
random_delay = []
random_p999 = []

periodic_loss = []
periodic_delay = []
periodic_p999 = []

with open(INPUT_FILE, "r", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        if row["traffic_type"] == "random":

            random_loss.append(
                float(row["packet_loss_percent"])
            )

            random_delay.append(
                float(row["mean_delay_ms"])
            )

            random_p999.append(
                float(row["p99_9_delay_ms"])
            )

        elif row["traffic_type"] == "periodic":

            periodic_loss.append(
                float(row["packet_loss_percent"])
            )

            periodic_delay.append(
                float(row["mean_delay_ms"])
            )

            periodic_p999.append(
                float(row["p99_9_delay_ms"])
            )


# Check that all five runs are available
if not all(
    len(values) == 5
    for values in [
        random_loss,
        random_delay,
        random_p999,
        periodic_loss,
        periodic_delay,
        periodic_p999
    ]
):
    raise ValueError("Expected five simulation runs per traffic type.")


# ==========================================
# 3. Calculate analytical results
# ==========================================

analytical_loss, analytical_delay, analytical_packets = (
    analytical_performance(
        ARRIVAL_PROBABILITY,
        SERVICE_PROBABILITY,
        BUFFER_SIZE,
        SLOT_MS
    )
)


# ==========================================
# 4. Calculate simulation averages
# ==========================================

random_loss_avg = mean(random_loss)
random_delay_avg = mean(random_delay)
random_p999_avg = mean(random_p999)

periodic_loss_avg = mean(periodic_loss)
periodic_delay_avg = mean(periodic_delay)
periodic_p999_avg = mean(periodic_p999)


# ==========================================
# 5. Display comparison
# ==========================================

print("\n===== STAGE 6: ANALYTICAL VS SIMULATION =====")

print("\nANALYTICAL MODEL")
print(f"Packet loss (%): {analytical_loss:.6f}")
print(f"Mean delay (ms): {analytical_delay:.6f}")
print(f"Mean packets: {analytical_packets:.6f}")

print("\nRANDOM TRAFFIC SIMULATION (5-run averages)")
print(f"Packet loss (%): {random_loss_avg:.6f}")
print(f"Mean delay (ms): {random_delay_avg:.6f}")
print(f"Average per-run P99.9 (ms): {random_p999_avg:.6f}")

print("\nPERIODIC TRAFFIC SIMULATION (5-run averages)")
print(f"Packet loss (%): {periodic_loss_avg:.6f}")
print(f"Mean delay (ms): {periodic_delay_avg:.6f}")
print(f"Average per-run P99.9 (ms): {periodic_p999_avg:.6f}")


# ==========================================
# 6. Save comparison CSV
# ==========================================

comparison_rows = [
    {
        "metric": "Packet loss (%)",
        "analytical_model": f"{analytical_loss:.8f}",
        "random_simulation": f"{random_loss_avg:.8f}",
        "periodic_simulation": f"{periodic_loss_avg:.8f}"
    },
    {
        "metric": "Mean delay (ms)",
        "analytical_model": f"{analytical_delay:.8f}",
        "random_simulation": f"{random_delay_avg:.8f}",
        "periodic_simulation": f"{periodic_delay_avg:.8f}"
    },
    {
        "metric": "Mean packets",
        "analytical_model": f"{analytical_packets:.8f}",
        "random_simulation": "Not directly compared",
        "periodic_simulation": "Not directly compared"
    },
    {
        "metric": "Average per-run P99.9 delay (ms)",
        "analytical_model": "Not calculated",
        "random_simulation": f"{random_p999_avg:.8f}",
        "periodic_simulation": f"{periodic_p999_avg:.8f}"
    }
]

with open(OUTPUT_FILE, "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "metric",
            "analytical_model",
            "random_simulation",
            "periodic_simulation"
        ]
    )

    writer.writeheader()
    writer.writerows(comparison_rows)


print("\n===== STAGE 6 CSV SAVED =====")
print(f"File location: {OUTPUT_FILE}")
print("\nAnalytical and simulation comparison completed.")
