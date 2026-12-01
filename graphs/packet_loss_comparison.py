
import csv
import matplotlib.pyplot as plt

INPUT_FILE = "results/traffic_comparison.csv"
OUTPUT_FILE = "graphs/packet_loss_comparison.png"

random_loss = []
periodic_loss = []

with open(INPUT_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        seed = int(row["seed"])
        loss = float(row["packet_loss_percent"])

        if row["traffic_type"] == "random":
            random_loss.append((seed, loss))

        elif row["traffic_type"] == "periodic":
            periodic_loss.append((seed, loss))

random_loss.sort()
periodic_loss.sort()

seeds_random = [item[0] for item in random_loss]
loss_random = [item[1] for item in random_loss]

seeds_periodic = [item[0] for item in periodic_loss]
loss_periodic = [item[1] for item in periodic_loss]

plt.figure(figsize=(9, 5))

plt.plot(
    seeds_random,
    loss_random,
    marker="o",
    linewidth=2,
    label="Random Traffic"
)

plt.plot(
    seeds_periodic,
    loss_periodic,
    marker="s",
    linewidth=2,
    label="Periodic Traffic"
)

plt.title("Packet Loss: Random vs Periodic Traffic")
plt.xlabel("Simulation Seed")
plt.ylabel("Packet Loss (%)")
plt.xticks([1, 2, 3, 4, 5])
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()

plt.savefig(OUTPUT_FILE, dpi=300)
plt.show()

print("Graph 3 saved successfully!")
print("File location:", OUTPUT_FILE)
