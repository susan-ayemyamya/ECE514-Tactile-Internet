
import random
from collections import deque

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
# STEP 2: Basic Queue Simulation
# =====================================

def simulate_queue():

    rng = random.Random(RANDOM_SEED)

    # FIFO queue stores packet arrival slots
    queue = deque()

    generated = 0
    delivered = 0
    dropped = 0

    # Process each simulation slot
    for slot in range(TOTAL_SLOTS):

        # 1. Service first
        if queue and rng.random() < SERVICE_PROBABILITY:

            queue.popleft()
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
    # STEP 3: Display Results
    # =====================================

    print("\n===== Queue Simulation Results =====")

    print("Total simulation slots:", TOTAL_SLOTS)
    print("Packets generated:", generated)
    print("Packets delivered:", delivered)
    print("Packets dropped:", dropped)
    print("Packets remaining in queue:", len(queue))

    if generated > 0:

        packet_loss = (dropped / generated) * 100

        print("Packet loss (%):", round(packet_loss, 4))


# =====================================
# STEP 4: Run Simulation
# =====================================

if __name__ == "__main__":

    simulate_queue()
