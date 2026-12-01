
import csv
import matplotlib.pyplot as plt
from statistics import mean

INPUT_FILE = "results/buffer_sensitivity.csv"
OUTPUT_FILE = "graphs/buffer_mean_delay.png"

results = {}

# Read CSV data
with open(INPUT_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        buffer_size = int(row["buffer_size"])
        delay = float(row["mean_delay_ms"])

        results.setdefault(buffer_size, []).append(delay)

# Calculate average delay across five seeds
buffer_sizes = sorted(results.keys())

average_delays = [
    mean(results[size])
    for size in buffer_sizes
]

# Create graph
plt.figure(figsize=(9, 5))

plt.plot(
    buffer_sizes,
    average_delays,
    marker="o",
    linewidth=2,
    label="Mean Packet Delay"
)

plt.title("Buffer Capacity vs Mean Packet Delay")
plt.xlabel("Buffer Capacity (packets)")
plt.ylabel("Mean Packet Delay (ms)")
plt.xticks(buffer_sizes)
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

# Save graph
plt.savefig(OUTPUT_FILE, dpi=300)

plt.show()

print("Buffer mean delay graph saved successfully!")
print("File location:", OUTPUT_FILE)
