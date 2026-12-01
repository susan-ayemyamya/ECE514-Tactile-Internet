
import csv
import matplotlib.pyplot as plt
from statistics import mean

# CSV input file
INPUT_FILE = "results/arrival_sensitivity.csv"

# Graph output file
OUTPUT_FILE = "graphs/arrival_mean_delay.png"

# Store results by arrival probability
results = {}

# Read CSV data
with open(INPUT_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        arrival = float(row["arrival_probability"])
        delay = float(row["mean_delay_ms"])

        results.setdefault(arrival, []).append(delay)

# Calculate average delay across five seeds
arrival_probabilities = sorted(results.keys())

average_delays = [
    mean(results[arrival])
    for arrival in arrival_probabilities
]

# Create graph
plt.figure(figsize=(9, 5))

plt.plot(
    arrival_probabilities,
    average_delays,
    marker="o",
    linewidth=2,
    label="Mean Packet Delay"
)

# Graph labels and formatting
plt.title("Arrival Probability vs Mean Packet Delay")
plt.xlabel("Arrival Probability")
plt.ylabel("Mean Packet Delay (ms)")
plt.xticks(arrival_probabilities)
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

# Save graph
plt.savefig(OUTPUT_FILE, dpi=300)

plt.show()

print("Arrival mean delay graph saved successfully!")
print("File location:", OUTPUT_FILE)
