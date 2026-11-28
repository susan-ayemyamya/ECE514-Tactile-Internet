"""Create a PNG showing queue performance for different arrival probabilities."""
from pathlib import Path
import matplotlib.pyplot as plt


def ask(label, default, kind=float):
    return kind(input(f"{label} [{default}]: ") or default)


def performance(arrival, service, capacity, slot_ms):
    ratio = arrival / service
    weights = [1]
    for _ in range(capacity):
        weights.append(weights[-1] * ratio)

    total = sum(weights)
    probabilities = [weight / total for weight in weights]
    loss = probabilities[-1]
    mean_packets = sum(n * p for n, p in enumerate(probabilities))
    delay_ms = mean_packets / (arrival * (1 - loss)) * slot_ms
    return 100 * loss, delay_ms, mean_packets


def main():
    print("Queue performance chart (press Enter to use each default)\n")
    capacity = ask("Buffer size B", 15, int)
    service = ask("Service probability", 0.5)
    slot_ms = ask("Time slot (ms)", 0.1)
    min_arrival = ask("Minimum arrival probability a", 0.1)
    max_arrival = ask("Maximum arrival probability a", 0.5)
    arrival_step = ask("Arrival probability split", 0.1)

    if capacity < 1 or slot_ms <= 0:
        raise ValueError("Buffer size and time slot must be positive.")
    if not 0 < service < 1:
        raise ValueError("Service probability must be between 0 and 1.")
    if not (0 < min_arrival <= max_arrival < 1 and arrival_step > 0):
        raise ValueError(
            "Arrival probabilities must be between 0 and 1, minimum must "
            "not exceed maximum, and split must be positive."
        )
    arrivals = []
    count = 0
    while min_arrival + count * arrival_step <= max_arrival + arrival_step * 1e-9:
        arrivals.append(min(min_arrival + count * arrival_step, max_arrival))
        count += 1
    if any(arrival + service > 1 for arrival in arrivals):
        raise ValueError("Each arrival probability plus service probability must be at most 1.")

    results = [
        performance(arrival, service, capacity, slot_ms)
        for arrival in arrivals
    ]
    labels = ["Packet loss (%)", "Mean router time (ms)", "Mean packets"]

    figure, axes = plt.subplots(3, 1, figsize=(9, 10), sharex=True)
    for axis, label, values in zip(axes, labels, zip(*results)):
        axis.plot(arrivals, values, marker="o")
        axis.set_ylabel(label)
        axis.grid(True, alpha=0.3)
    axes[-1].set_xlabel("Arrival probability a")
    figure.suptitle(f"Queue Performance (B={capacity}, c={service})")
    figure.tight_layout()

    output = Path(__file__).resolve().parent / "Queue_Results_Arrival.png"
    figure.savefig(output, dpi=150)
    plt.close(figure)
    print(f"\nPNG saved to: {output}")


if __name__ == "__main__":
    main()