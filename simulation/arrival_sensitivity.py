
import random
import csv
from pathlib import Path
from collections import deque
from statistics import mean
from math import ceil

# ==========================================
# ARRIVAL PROBABILITY SENSITIVITY ANALYSIS
# ==========================================

BUFFER_SIZE = 15
SERVICE_PROBABILITY = 0.5
SLOT_MS = 0.1

TOTAL_SLOTS = 2_000_000
RANDOM_SEEDS = [1, 2, 3, 4, 5]

ARRIVAL_PROBABILITIES = [0.1, 0.2, 0.3, 0.4, 0.5]


# ==========================================
# QUEUE SIMULATION
# ==========================================

def simulate_queue(seed, arrival_probability):

    rng = random.Random(seed)

    queue = deque()

    generated = 0
    delivered = 0
    dropped = 0

    packet_delays = []

    for slot in range(TOTAL_SLOTS):

        # 1. Service first
        if queue and rng.random() < SERVICE_PROBABILITY:

            arrival_slot = queue.popleft()

            delay_slots = slot - arrival_slot
            delay_ms = delay_slots * SLOT_MS

            packet_delays.append(delay_ms)

            delivered += 1

        # 2. Generate a new packet
        if rng.random() < arrival_probability:

            generated += 1

            # 3. Check buffer capacity
            if len(queue) < BUFFER_SIZE:
                queue.append(slot)
            else:
                dropped += 1

    # ======================================
    # CALCULATE PERFORMANCE METRICS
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
        "arrival_probability": arrival_probability,
        "seed": seed,
        "generated": generated,
        "delivered": delivered,
        "dropped": dropped,
        "queue_remaining": len(queue),
        "packet_loss_percent": packet_loss,
        "mean_delay_ms": average_delay,
        "p99_9_delay_ms": percentile_999
    }


# ==========================================
# RUN SENSITIVITY EXPERIMENTS
# ==========================================

def run_experiments():

    all_results = []

    print("\n===== ARRIVAL PROBABILITY SENSITIVITY =====")

    for arrival in ARRIVAL_PROBABILITIES:

        print("\nArrival probability:", arrival)

        for seed in RANDOM_SEEDS:

            result = simulate_queue(seed, arrival)

            all_results.append(result)

            print(
                "Seed:", seed,
                "| Packet loss:", round(
                    result["packet_loss_percent"], 4
                ),
                "% | Mean delay:", round(
                    result["mean_delay_ms"], 4
                ),
                "ms | P99.9:", round(
                    result["p99_9_delay_ms"], 4
                ),
                "ms"
            )

    return all_results


# ==========================================
# SAVE RESULTS TO A NEW CSV FILE
# ==========================================

def save_results(results):

    output_folder = Path("results")
    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / "arrival_sensitivity.csv"

    fieldnames = [
        "arrival_probability",
        "seed",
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

    print("\n===== RESULTS SAVED =====")
    print("File location:", output_file)


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    results = run_experiments()

    save_results(results)

    print("\nArrival probability sensitivity analysis completed.")
