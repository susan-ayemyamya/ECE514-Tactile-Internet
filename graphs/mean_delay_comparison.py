
import csv
import matplotlib.pyplot as plt

# CSV input file
INPUT_FILE = "results/traffic_comparison.csv"

# Graph output file
OUTPUT_FILE = "graphs/mean_delay_comparison.png"

# Store results
random_delays = []
periodic_delays = []

# Read CSV data
with open(INPUT_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        seed = int(row["seed"])
        delay = float(row["mean_delay_ms"])

        if row["traffic_type"] == "random":
            random_delays.append((seed, delay))

        elif row["traffic_type"] == "periodic":
            periodic_delays.append((seed, delay))

# Sort results by seed
random_delays.sort()
periodic_delays.sort()

seeds_random = [item[0] for item in random_delays]
delays_random = [item[1] for item in random_delays]

seeds_periodic = [item[0] for item in periodic_delays]
delays_periodic = [item[1] for item in periodic_delays]

# Create graph
plt.figure(figsize=(9, 5))

plt.plot(
    seeds_random,
    delays_random,
    marker="o",
    linewidth=2,
    label="Random Traffic"
)

plt.plot(
    seeds_periodic,
    delays_periodic,
    marker="s",
    linewidth=2,
    label="Periodic Traffic"
)

# Graph labels and formatting
plt.title("Mean Packet Delay: Random vs Periodic Traffic")
plt.xlabel("Simulation Seed")
plt.ylabel("Mean Packet Delay (ms)")
plt.xticks([1, 2, 3, 4, 5])
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

# Save graph
plt.savefig(OUTPUT_FILE, dpi=300)

plt.show()

print("Graph 1 saved successfully!")
print("File location:", OUTPUT_FILE)
