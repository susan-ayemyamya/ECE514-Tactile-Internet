
import csv
import matplotlib.pyplot as plt
from statistics import mean

INPUT_FILE = "results/buffer_sensitivity.csv"
OUTPUT_FILE = "graphs/buffer_p99_9_delay.png"

results = {}

# Read CSV data
with open(INPUT_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        buffer_size = int(row["buffer_size"])
        delay = float(row["p99_9_delay_ms"])

        results.setdefault(buffer_size, []).append(delay)

# Calculate average P99.9 across five seeds
buffer_sizes = sorted(results.keys())

average_percentiles = [
    mean(results[size])
    for size in buffer_sizes
]

# Create graph
plt.figure(figsize=(9, 5))

plt.plot(
    buffer_sizes,
    average_percentiles,
    marker="o",
    linewidth=2,
    label="Average per-run P99.9 Delay"
)

plt.title("Buffer Capacity vs P99.9 Packet Delay")
plt.xlabel("Buffer Capacity (packets)")
plt.ylabel("Average per-run P99.9 Delay (ms)")
plt.xticks(buffer_sizes)
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

# Save graph
plt.savefig(OUTPUT_FILE, dpi=300)

plt.show()

print("Buffer P99.9 delay graph saved successfully!")
print("File location:", OUTPUT_FILE)
