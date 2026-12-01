
import random
import csv
from pathlib import Path
from collections import deque
from statistics import mean
from math import ceil

# ==========================================
# STEP 1: SIMULATION PARAMETERS
# ==========================================

BUFFER_SIZE = 15
ARRIVAL_PROBABILITY = 0.4
SERVICE_PROBABILITY = 0.5
SLOT_MS = 0.1

TOTAL_SLOTS = 2_000_000
RANDOM_SEEDS = [1, 2, 3, 4, 5]


# ==========================================
# STEP 2: QUEUE SIMULATION
# ==========================================

def simulate_queue(seed, traffic_type):

    service_rng = random.Random(seed)
    arrival_rng = random.Random(seed + 100000)

    queue = deque()

    generated = 0
    delivered = 0
    dropped = 0

    packet_delays = []

    # Used for periodic traffic generation
    phase = 0.0

    for slot in range(TOTAL_SLOTS):

        # 1. Generate service opportunity
        service_success = service_rng.random() < SERVICE_PROBABILITY

        # 2. Service first
        if queue and service_success:
            arrival_slot = queue.popleft()
            delay_slots = slot - arrival_slot
            delay_ms = delay_slots * SLOT_MS
            packet_delays.append(delay_ms)
            delivered += 1

        # 3. Generate a new packet
        if traffic_type == "random":
            arrival = arrival_rng.random() < ARRIVAL_PROBABILITY

        elif traffic_type == "periodic":
            phase += ARRIVAL_PROBABILITY

            if phase >= 1.0:
                arrival = True
                phase -= 1.0
            else:
                arrival = False

        else:
            raise ValueError("Unknown traffic type")

        # 4. Check buffer capacity
        if arrival:
            generated += 1

            if len(queue) < BUFFER_SIZE:
                queue.append(slot)
            else:
                dropped += 1

    # ======================================
    # STEP 3: CALCULATE PERFORMANCE METRICS
    # ======================================

    if packet_delays:

        average_delay = mean(packet_delays)

        sorted_delays = sorted(packet_delays)

        index = ceil(0.999 * len(sorted_delays)) - 1

        percentile_999 = sorted_delays[index]

    else:

        average_delay = 0
        percentile_999 = 0

    packet_loss = (
        dropped / generated * 100
        if generated > 0 else 0
    )

    return {
        "traffic_type": traffic_type,
        "seed": seed,
        "simulation_slots": TOTAL_SLOTS,
        "generated": generated,
        "delivered": delivered,
        "dropped": dropped,
        "queue_remaining": len(queue),
        "packet_loss_percent": packet_loss,
        "mean_delay_ms": average_delay,
        "p99_9_delay_ms": percentile_999
    }


# ==========================================
# STEP 4: RUN BOTH TRAFFIC EXPERIMENTS
# ==========================================

def run_experiments():

    all_results = []

    traffic_types = ["random", "periodic"]

    for traffic_type in traffic_types:

        print("\n================================")
        print("TRAFFIC TYPE:", traffic_type.upper())
        print("================================")

        for seed in RANDOM_SEEDS:

            print("\nRunning simulation with seed:", seed)

            result = simulate_queue(seed, traffic_type)

            all_results.append(result)

            print("Packets generated:", result["generated"])
            print("Packets delivered:", result["delivered"])
            print("Packets dropped:", result["dropped"])
            print("Packets remaining:", result["queue_remaining"])

            print(
                "Packet loss (%):",
                round(result["packet_loss_percent"], 4)
            )

            print(
                "Mean delay (ms):",
                round(result["mean_delay_ms"], 4)
            )

            print(
                "P99.9 delay (ms):",
                round(result["p99_9_delay_ms"], 4)
            )

    return all_results


# ==========================================
# STEP 5: SAVE RESULTS TO CSV
# ==========================================

def save_results(results):

    output_folder = Path("results")
    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / "traffic_comparison.csv"

    fieldnames = [
        "traffic_type",
        "seed",
        "simulation_slots",
        "generated",
        "delivered",
        "dropped",
        "queue_remaining",
        "packet_loss_percent",
        "mean_delay_ms",
        "p99_9_delay_ms"
    ]

    with open(output_file, "w", newline="") as csvfile:

        writer = csv.DictWriter(
            csvfile,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    print("\n===== STAGE 4 CSV SAVED =====")
    print("File location:", output_file)


# ==========================================
# STEP 6: MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    results = run_experiments()

    save_results(results)

    print("\nStage 4 experiments completed successfully.")
