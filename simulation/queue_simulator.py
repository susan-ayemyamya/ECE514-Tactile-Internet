
import random
from collections import deque
from statistics import mean
from math import ceil

# =====================================
# STEP 1: Simulation Parameters
# =====================================

BUFFER_SIZE = 15
ARRIVAL_PROBABILITY = 0.4
SERVICE_PROBABILITY = 0.5
SLOT_MS = 0.1
TOTAL_SLOTS = 10000

RANDOM_SEED = 1


# =====================================
# STEP 2: Queue Simulation
# =====================================

def simulate_queue():

    rng = random.Random(RANDOM_SEED)

    # FIFO queue stores packet arrival slots
    queue = deque()

    generated = 0
    delivered = 0
    dropped = 0

    # Store delay of every delivered packet
    packet_delays = []

    # Process each simulation slot
    for slot in range(TOTAL_SLOTS):

        # 1. Service first
        if queue and rng.random() < SERVICE_PROBABILITY:

            # Remove the first packet
            arrival_slot = queue.popleft()

            # Calculate packet delay
            delay_slots = slot - arrival_slot
            delay_ms = delay_slots * SLOT_MS

            packet_delays.append(delay_ms)

            delivered += 1

        # 2. Generate a new packet
        if rng.random() < ARRIVAL_PROBABILITY:

            generated += 1

            # 3. Check buffer capacity
            if len(queue) < BUFFER_SIZE:

                queue.append(slot)

            else:

                dropped += 1

    # =====================================
    # STEP 3: Calculate Performance Metrics
    # =====================================

    if packet_delays:

        # Average packet delay
        average_delay = mean(packet_delays)

        # Sort packet delays
        sorted_delays = sorted(packet_delays)

        # Calculate P99.9 using nearest-rank method
        index = ceil(0.999 * len(sorted_delays)) - 1

        percentile_999 = sorted_delays[index]

    else:

        average_delay = 0
        percentile_999 = 0

    # Packet loss percentage
    packet_loss = (
        dropped / generated * 100
        if generated > 0 else 0
    )

    # =====================================
    # STEP 4: Display Results
    # =====================================

    print("\n===== Queue Simulation Results =====")

    print("Total simulation slots:", TOTAL_SLOTS)
    print("Packets generated:", generated)
    print("Packets delivered:", delivered)
    print("Packets dropped:", dropped)
    print("Packets remaining in queue:", len(queue))

    print("Packet loss (%):", round(packet_loss, 4))

    print("Mean delay (ms):", round(average_delay, 4))

    print("P99.9 delay (ms):", round(percentile_999, 4))


# =====================================
# STEP 5: Run Simulation
# =====================================

if __name__ == "__main__":

    simulate_queue()
