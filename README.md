# Tactile Internet for Remote Robotic Control and Telesurgery

**ECE514 Project | Simulation and Performance Evaluation**

## 1. Project Overview

The Tactile Internet is an emerging communication paradigm that enables real-time interaction between humans and remote machines through ultra-low-latency and highly reliable networks.

This project investigates the performance of a simplified Tactile Internet communication model for remote robotic control and telesurgery. A discrete-time queueing simulator is developed to evaluate packet transmission performance under different traffic arrival patterns.

The study focuses on the impact of random and periodic packet arrivals on network performance, using an analytical queueing model as a theoretical reference.

## 2. Research Objectives

The main objectives are to:

- Develop a slot-by-slot queueing simulator representing an edge router.
- Investigate packet transmission under random and periodic traffic patterns.
- Evaluate packet loss, mean packet delay, and tail latency.
- Compare simulation results with an analytical queueing model.
- Examine the implications of traffic characteristics for latency-sensitive Tactile Internet applications.

## 3. System Model

The project models a single edge router with a finite-capacity FIFO (First-In, First-Out) queue.

The simulated communication process includes:

1. Packets arrive at the router.
2. Packets enter the queue when buffer space is available.
3. The router attempts to serve queued packets.
4. Packets are dropped when the buffer is full and a new packet arrives.

Two traffic patterns are investigated:

- **Random traffic:** Packet arrivals follow a Bernoulli arrival process.
- **Periodic traffic:** Packet arrivals are generated using a deterministic phase-accumulator mechanism.

## 4. Simulation Configuration

| Parameter | Value |
|---|---:|
| Buffer capacity | 15 packets |
| Arrival probability | 0.4 |
| Service probability | 0.5 |
| Time-slot duration | 0.1 ms |
| Simulation duration | 2,000,000 slots per run |
| Number of simulation runs | 5 |
| Traffic patterns | Random and periodic |

The experiments use five different random seeds to examine performance across repeated simulation runs.

## 5. Performance Evaluation

The following performance metrics are evaluated:

- **Packet loss:** Percentage of generated packets that are dropped.
- **Mean delay:** Average time spent in the simulated router by successfully delivered packets.
- **P99.9 delay:** 99.9th-percentile delay calculated separately for each simulation run.

The reported average P99.9 delay is the arithmetic average of the five individual run-level percentiles, not a percentile calculated from pooled packet data.

## 6. Experimental Results

### 6.1 Random vs. Periodic Traffic

The following table summarizes the five-run simulation averages.

| Performance Metric | Random Traffic | Periodic Traffic |
|---|---:|---:|
| Average packet loss (%) | 0.046127 | 0.000025 |
| Mean delay (ms) | 0.593959 | 0.360618 |
| Average per-run P99.9 delay (ms) | 3.42 | 2.14 |

The results indicate that periodic traffic achieved lower packet loss and lower delay than random traffic under the selected simulation configuration.

Compared with random traffic, periodic traffic achieved approximately:

- **39.3% lower mean delay**
- **37.4% lower average per-run P99.9 delay**
- Substantially lower packet loss

### 6.2 Performance Graphs

The following graphs illustrate the performance differences between the two traffic patterns.

#### Mean Delay Comparison

![Mean Delay Comparison](graphs/mean_delay_comparison.png)

#### P99.9 Delay Comparison

![P99.9 Delay Comparison](graphs/p99_9_delay_comparison.png)

#### Packet Loss Comparison

![Packet Loss Comparison](graphs/packet_loss_comparison.png)

## 7. Analytical Model Comparison

An analytical finite-buffer queueing model is also implemented to provide a theoretical performance reference.

For the selected parameters, the analytical model produced:

| Metric | Analytical Model |
|---|---:|
| Packet loss (%) | 0.724068 |
| Mean delay (ms) | 0.890598 |
| Mean number of packets | 3.536596 |

The analytical results differ from the discrete-time random traffic simulation results. This comparison is illustrative because the analytical and simulation models use different event-processing assumptions.

The analytical model is compared with random traffic because its arrival assumptions correspond to the Bernoulli traffic model, rather than the deterministic periodic traffic model.

## 8. Project Structure

```text
ECE514-Tactile-Internet/
│
├── analytical_model/
│   ├── queue_arrival.py
│   ├── queue_buffer.py
│   └── analytical_simulation_comparison.py
│
├── simulation/
│   ├── queue_simulator.py
│   └── traffic_comparison.py
│
├── results/
│   ├── simulation_results.csv
│   ├── traffic_comparison.csv
│   └── analytical_simulation_comparison.csv
│
├── graphs/
│   ├── mean_delay_comparison.png
│   ├── mean_delay_comparison.py
│   ├── p99_9_delay_comparison.png
│   ├── p99_9_delay_comparison.py
│   ├── packet_loss_comparison.png
│   └── packet_loss_comparison.py
│
├── report/
│
└── README.md
```

## 9. Running the Simulations

### Requirements

- Python 3
- Matplotlib for generating performance graphs

Install Matplotlib if it is not already installed:

```bash
python -m pip install matplotlib
```

### Run the queue simulator

```bash
python simulation/queue_simulator.py
```

### Run the traffic comparison

```bash
python simulation/traffic_comparison.py
```

### Run the analytical and simulation comparison

```bash
python analytical_model/analytical_simulation_comparison.py
```

The simulation results are saved in CSV format under the `results/` directory.

## 10. Limitations

This project uses a simplified single-router queueing model. It does not currently represent the complete end-to-end communication path of a remote robotic control or telesurgery system.

The current model does not include:

- Wireless channel fading and interference.
- Network handover and mobility.
- Multi-hop network routing.
- Multiple competing traffic classes.
- Complete robotic control and haptic feedback loops.

Therefore, the measured packet delays represent simulated router queueing delays, not complete end-to-end or round-trip telesurgery latency.

## 11. Future Research Directions

Potential extensions include:

- Introducing wireless communication effects and channel variability.
- Investigating multi-hop network architectures.
- Evaluating competing traffic and different service policies.
- Modelling end-to-end robotic control and haptic feedback.
- Studying reliability and latency under more realistic network conditions.

## 12. Team Members

- **Aye Mya Mya**
- **Yi-Ze Chen**

**Course:** ECE514  
**Project:** Tactile Internet for Remote Robotic Control and Telesurgery