
import csv
import matplotlib.pyplot as plt
from statistics import mean

INPUT_FILE = "results/buffer_sensitivity.csv"
OUTPUT_FILE = "graphs/buffer_packet_loss.png"

results = {}

# Read CSV data
with open(INPUT_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        buffer_size = int(row["buffer_size"])
        loss = float(row["packet_loss_percent"])

        results.setdefault(buffer_size, []).append(loss)

# Calculate average packet loss across five seeds
buffer_sizes = sorted(results.keys())

average_losses = [
    mean(results[size])
    for size in buffer_sizes
]

# Create graph
plt.figure(figsize=(9, 5))

plt.plot(
    buffer_sizes,
    average_losses,
    marker="o",
    linewidth=2,
    label="Packet Loss"
)

plt.title("Buffer Capacity vs Packet Loss")
plt.xlabel("Buffer Capacity (packets)")
plt.ylabel("Packet Loss (%)")
plt.xticks(buffer_sizes)
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

# Save graph
plt.savefig(OUTPUT_FILE, dpi=300)

plt.show()

print("Buffer packet loss graph saved successfully!")
print("File location:", OUTPUT_FILE)
