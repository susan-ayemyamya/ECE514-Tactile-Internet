
import random
import csv
from pathlib import Path
from collections import deque
from statistics import mean
from math import ceil

import matplotlib.pyplot as plt

# ==========================================
# SERVICE CAPACITY SENSITIVITY ANALYSIS
# ==========================================

BUFFER_SIZE = 15
ARRIVAL_PROBABILITY = 0.4
SLOT_MS = 0.1

TOTAL_SLOTS = 2_000_000
RANDOM_SEEDS = [1, 2, 3, 4, 5]

SERVICE_PROBABILITIES = [0.3, 0.4, 0.5, 0.6, 0.7]

OUTPUT_FILE = Path("../results/service_sensitivity.csv")
GRAPH_DIR = Path("../graphs")


# ==========================================
# SIMULATION FUNCTION
# ==========================================

def run_simulation(service_probability, seed):

    rng = random.Random(seed)

    queue = deque()

    generated = 0
    delivered = 0
    dropped = 0

    delays = []

    for slot in range(TOTAL_SLOTS):

        # 1. Attempt packet service first
        if queue:
            if rng.random() < service_probability:

                arrival_slot = queue.popleft()

                delay_slots = slot - arrival_slot
                delay_ms = delay_slots * SLOT_MS

                delays.append(delay_ms)
                delivered += 1

        # 2. Generate a new packet arrival
        if rng.random() < ARRIVAL_PROBABILITY:

            generated += 1

            if len(queue) < BUFFER_SIZE:
                queue.append(slot)
            else:
                dropped += 1

    # ======================================
    # CALCULATE PERFORMANCE METRICS
    # ======================================

    packet_loss_percent = (
        dropped / generated * 100
        if generated > 0 else 0
    )

    average_delay_ms = (
        mean(delays)
        if delays else 0
    )

    if delays:
        sorted_delays = sorted(delays)

        p99_index = ceil(0.999 * len(sorted_delays)) - 1

        p99_9_delay_ms = sorted_delays[p99_index]
    else:
        p99_9_delay_ms = 0

    return {
        "service_probability": service_probability,
        "seed": seed,
        "generated": generated,
        "delivered": delivered,
        "dropped": dropped,
        "queue_remaining": len(queue),
        "packet_loss_percent": packet_loss_percent,
        "average_delay_ms": average_delay_ms,
        "p99_9_delay_ms": p99_9_delay_ms
    }


# ==========================================
# GRAPH GENERATION
# ==========================================

def generate_graphs(results):

    GRAPH_DIR.mkdir(parents=True, exist_ok=True)

    probabilities = []
    average_losses = []
    average_delays = []
    average_p99_delays = []

    for probability in SERVICE_PROBABILITIES:

        probability_results = [
            result for result in results
            if result["service_probability"] == probability
        ]

        probabilities.append(probability)

        average_losses.append(
            mean(
                result["packet_loss_percent"]
                for result in probability_results
            )
        )

        average_delays.append(
            mean(
                result["average_delay_ms"]
                for result in probability_results
            )
        )

        average_p99_delays.append(
            mean(
                result["p99_9_delay_ms"]
                for result in probability_results
            )
        )

    # ======================================
    # GRAPH 1: PACKET LOSS
    # ======================================

    plt.figure(figsize=(8, 5))

    plt.plot(
        probabilities,
        average_losses,
        marker="o"
    )

    plt.xlabel("Service Probability")
    plt.ylabel("Average Packet Loss (%)")
    plt.title("Packet Loss vs Service Probability")
    plt.grid(True)

    plt.savefig(
        GRAPH_DIR / "service_loss_vs_probability.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # ======================================
    # GRAPH 2: AVERAGE DELAY
    # ======================================

    plt.figure(figsize=(8, 5))

    plt.plot(
        probabilities,
        average_delays,
        marker="o"
    )

    plt.xlabel("Service Probability")
    plt.ylabel("Average Delay (ms)")
    plt.title("Average Delay vs Service Probability")
    plt.grid(True)

    plt.savefig(
        GRAPH_DIR / "service_delay_vs_probability.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # ======================================
    # GRAPH 3: P99.9 DELAY
    # ======================================

    plt.figure(figsize=(8, 5))

    plt.plot(
        probabilities,
        average_p99_delays,
        marker="o"
    )

    plt.xlabel("Service Probability")
    plt.ylabel("Average P99.9 Delay (ms)")
    plt.title("P99.9 Delay vs Service Probability")
    plt.grid(True)

    plt.savefig(
        GRAPH_DIR / "service_p99_vs_probability.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("\nService sensitivity graphs generated:")
    print(GRAPH_DIR / "service_loss_vs_probability.png")
    print(GRAPH_DIR / "service_delay_vs_probability.png")
    print(GRAPH_DIR / "service_p99_vs_probability.png")


# ==========================================
# MAIN EXPERIMENT
# ==========================================

def main():

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    results = []

    for service_probability in SERVICE_PROBABILITIES:

        print(
            f"\nTesting service probability: "
            f"{service_probability}"
        )

        for seed in RANDOM_SEEDS:

            result = run_simulation(
                service_probability,
                seed
            )

            results.append(result)

            print(
                f"Seed {seed}: "
                f"Loss = {result['packet_loss_percent']:.6f}%, "
                f"Mean Delay = {result['average_delay_ms']:.6f} ms, "
                f"P99.9 = {result['p99_9_delay_ms']:.3f} ms"
            )

    # ======================================
    # SAVE RESULTS TO CSV
    # ======================================

    fieldnames = [
        "service_probability",
        "seed",
        "generated",
        "delivered",
        "dropped",
        "queue_remaining",
        "packet_loss_percent",
        "average_delay_ms",
        "p99_9_delay_ms"
    ]

    with open(
        OUTPUT_FILE,
        "w",
        newline=""
    ) as csvfile:

        writer = csv.DictWriter(
            csvfile,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    print("\n===================================")
    print("SERVICE SENSITIVITY ANALYSIS DONE")
    print("===================================")

    print(f"Results saved to: {OUTPUT_FILE}")

    # ======================================
    # GENERATE PERFORMANCE GRAPHS
    # ======================================

    generate_graphs(results)


if __name__ == "__main__":
    main()
