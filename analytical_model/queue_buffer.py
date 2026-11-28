"""Create a PNG showing queue performance for different capacities."""
from pathlib import Path
import matplotlib.pyplot as plt


def ask(label, default, kind=float):
    return kind(input(f"{label} [{default}]: ") or default)


def performance(arrival, service, capacity, slot_ms):
    ratio = arrival / service
    weights = [1]
    for _ in range(capacity):
        weights.append(weights[-1] * ratio)

    probabilities = [weight / sum(weights) for weight in weights]
    loss = probabilities[-1]
    mean_packets = sum(n * p for n, p in enumerate(probabilities))
    delay_ms = mean_packets / (arrival * (1 - loss)) * slot_ms
    return 100 * loss, delay_ms, mean_packets


def main():
    print("Queue performance chart (press Enter to use each default)\n")
    arrival = ask("Arrival probability", 0.4)
    service = ask("Service probability", 0.5)
    slot_ms = ask("Time slot (ms)", 0.1)
    first = ask("Minimum capacity", 1, int)
    last = ask("Maximum capacity", 30, int)
    step = ask("Capacity step", 1, int)

    if not (0 < arrival < 1 and 0 < service < 1 and arrival + service <= 1):
        raise ValueError("Probabilities must be positive, less than 1, and sum to at most 1.")
    if slot_ms <= 0 or first < 1 or last < first or step < 1:
        raise ValueError("Use positive time, capacities, and step; maximum must be >= minimum.")

    capacities = list(range(first, last + 1, step))
    if capacities[-1] != last:
        capacities.append(last)
    results = [
        performance(arrival, service, capacity, slot_ms)
        for capacity in capacities
    ]
    labels = ["Packet loss (%)", "Mean router time (ms)", "Mean packets"]

    figure, axes = plt.subplots(3, 1, figsize=(9, 10), sharex=True)
    for axis, label, values in zip(axes, labels, zip(*results)):
        axis.plot(capacities, values, marker="o")
        axis.set_ylabel(label)
        axis.grid(True, alpha=0.3)
    axes[-1].set_xlabel("Capacity B")
    figure.suptitle("Queue Performance by Capacity")
    figure.tight_layout()

    output = Path(__file__).resolve().parent / "Queue_Results_Buffer.png"
    figure.savefig(output, dpi=150)
    plt.close(figure)
    print(f"\nPNG saved to: {output}")


if __name__ == "__main__":
    main()
