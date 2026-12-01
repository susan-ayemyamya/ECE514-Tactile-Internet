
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

def simulate_queue(seed):

    rng = random.Random(seed)

    # FIFO queue stores packet arrival slots
    queue = deque()

    generated = 0
    delivered = 0
    dropped = 0

    # Store delays of successfully delivered packets
    packet_delays = []

    # Process every simulation slot
    for slot in range(TOTAL_SLOTS):

        # 1. Service first
        if queue and rng.random() < SERVICE_PROBABILITY:

            arrival_slot = queue.popleft()

            # Calculate packet delay
            delay_slots = slot - arrival_slot
            delay_ms = delay_slots * SLOT_MS

            packet_delays.append(delay_ms)

            delivered += 1

        # 2. Generate a new packet
        if rng.random() < ARRIVAL_PROBABILITY:

            generated += 1

            # 3. Check buffer capacity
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

        # P99.9 using nearest-rank method
        index = ceil(0.999 * len(sorted_delays)) - 1

        percentile_999 = sorted_delays[index]

    else:

        average_delay = 0
        percentile_999 = 0

    packet_loss = (
        dropped / generated * 100
        if generated > 0 else 0
    )

    # Return results for this simulation run
    return {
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
# STEP 4: RUN FIVE EXPERIMENTS
# ==========================================

def run_experiments():

    all_results = []

    print("\n===== STAGE 3: MULTIPLE SIMULATION RUNS =====")

    for seed in RANDOM_SEEDS:

        print("\nRunning simulation with seed:", seed)

        result = simulate_queue(seed)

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

    output_file = output_folder / "simulation_results.csv"

    fieldnames = [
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

    print("\n===== CSV FILE SAVED =====")
    print("File location:", output_file)


# ==========================================
# STEP 6: MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    results = run_experiments()

    save_results(results)

    print("\nAll five simulation runs completed successfully.")
