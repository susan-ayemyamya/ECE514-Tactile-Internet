
import csv
import matplotlib.pyplot as plt
from statistics import mean

# CSV input file
INPUT_FILE = "results/arrival_sensitivity.csv"

# Graph output file
OUTPUT_FILE = "graphs/arrival_packet_loss.png"

# Store results by arrival probability
results = {}

# Read CSV data
with open(INPUT_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        arrival = float(row["arrival_probability"])
        loss = float(row["packet_loss_percent"])

        results.setdefault(arrival, []).append(loss)

# Calculate average packet loss across five seeds
arrival_probabilities = sorted(results.keys())

average_losses = [
    mean(results[arrival])
    for arrival in arrival_probabilities
]

# Create graph
plt.figure(figsize=(9, 5))

plt.plot(
    arrival_probabilities,
    average_losses,
    marker="o",
    linewidth=2,
    label="Packet Loss"
)

# Graph labels and formatting
plt.title("Arrival Probability vs Packet Loss")
plt.xlabel("Arrival Probability")
plt.ylabel("Packet Loss (%)")
plt.xticks(arrival_probabilities)
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

# Save graph
plt.savefig(OUTPUT_FILE, dpi=300)

plt.show()

print("Arrival packet loss graph saved successfully!")
print("File location:", OUTPUT_FILE)
