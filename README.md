# Tactile Internet for Remote Robotic Control and Telesurgery

**ECE514 Project | AI-Assisted Analysis of Emerging Internet/6G Applications**

## 1. Project Overview

The Tactile Internet is an emerging communication paradigm that enables real-time interaction between humans and remote machines through highly responsive and reliable communication networks.

This project investigates the performance of a simplified Tactile Internet communication model for remote robotic control and telesurgery. A discrete-time queueing simulator is developed to evaluate packet transmission performance under different traffic arrival patterns and system configurations.

The study investigates random and periodic packet arrivals, analytical queueing model comparison, and sensitivity analysis of buffer capacity, arrival probability, and service probability.

## 2. Research Objectives

The main objectives are to:

- Develop a slot-by-slot queueing simulator representing an edge router.
- Investigate packet transmission under random and periodic traffic patterns.
- Evaluate packet loss, mean queueing delay, and tail latency.
- Compare simulation results with an analytical queueing model.
- Investigate the impact of arrival probability, buffer capacity, and service probability on queue performance.
- Examine the implications of traffic characteristics and queue configuration for latency-sensitive Tactile Internet applications.

## 3. System Model

The project models a single edge router with a finite-capacity FIFO (First-In, First-Out) queue.

The simulator processes events in the following order during each time slot:

1. The router attempts to serve a packet if the queue is non-empty.
2. A new packet arrival is generated according to the selected traffic model.
3. The arriving packet enters the queue if buffer space is available.
4. The packet is dropped if the buffer is full.

Two traffic patterns are investigated:

- **Random traffic:** Packet arrivals follow a Bernoulli arrival process.
- **Periodic traffic:** Packet arrivals are generated using a deterministic phase-accumulator mechanism.

The simulator also supports sensitivity experiments that vary arrival probability, buffer capacity, and service probability while keeping other parameters constant.

## 4. Simulation Configuration

The baseline simulation configuration is:

| Parameter | Value |
|---|---:|
| Buffer capacity | 15 packets |
| Arrival probability | 0.4 per slot |
| Service probability | 0.5 per slot |
| Time-slot duration | 0.1 ms |
| Simulation duration | 2,000,000 slots per run |
| Number of simulation runs | 5 |
| Random seeds | 1–5 |
| Traffic patterns | Random and periodic |

Five different random seeds are used to examine performance across repeated simulation runs.

For the arrival-probability sensitivity experiment, arrival probability is varied from 0.1 to 0.5 while buffer capacity and service probability remain fixed.

For the buffer-capacity sensitivity experiment, buffer capacity is varied from 5 to 30 packets while arrival and service probabilities remain fixed.

For the service-capacity sensitivity experiment, service probability is varied from 0.3 to 0.7 while arrival probability and buffer capacity remain fixed.

## 5. Performance Evaluation

The following performance metrics are evaluated:

- **Packet loss:** Percentage of generated packets that are dropped because the queue is full.
- **Mean queueing delay:** Average elapsed time from packet arrival until its successful service/removal event.
- **P99.9 queueing delay:** The 99.9th-percentile delay calculated separately for each simulation run.

The reported average P99.9 delay is the arithmetic average of the five individual run-level percentiles, not a percentile calculated from pooled packet data.

Packets remaining in the queue at the end of a simulation run are reported separately and excluded from delivered-packet delay statistics.

The measured simulation delays represent queueing delay in the simplified router model, not complete end-to-end communication latency.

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

**Mean Delay Comparison**

![Mean Delay Comparison](graphs/mean_delay_comparison.png)

**P99.9 Delay Comparison**

![P99.9 Delay Comparison](graphs/p99_9_delay_comparison.png)

**Packet Loss Comparison**

![Packet Loss Comparison](graphs/packet_loss_comparison.png)

## 7. Analytical Model Comparison

An analytical M/M/1/B finite-capacity queueing model is used to provide a theoretical performance reference.

For the selected baseline parameters, the analytical model produced:

| Metric | Analytical Result |
|---|---:|
| Packet blocking probability (%) | 0.724068 |
| Mean time in system (ms) | 0.890598 |
| Mean number of packets | 3.536596 |
| Effective throughput (packets/s) | Approximately 3,971 |

The analytical results differ from the discrete-time simulation results because the two models use different assumptions and event-processing mechanisms.

The analytical model assumes continuous-time Poisson arrivals and exponentially distributed service times. The Python simulator uses slotted Bernoulli arrivals and probabilistic service.

Furthermore, the analytical system capacity includes the packet being served, whereas the simulation queue capacity represents waiting packets only.

The comparison is therefore illustrative and should not be interpreted as exact mathematical equivalence or validation of identical model assumptions.

## 8. Sensitivity Analysis

Sensitivity analysis investigates how changes in arrival probability, buffer capacity, and service probability influence queue performance.

Each parameter setting is evaluated using five random seeds, with 2,000,000 simulation slots per run.

### 8.1 Arrival Probability Sensitivity

Arrival probability is varied from 0.1 to 0.5 while service probability is fixed at 0.5 and buffer capacity at 15 packets.

| Arrival Probability | Packet Loss (%) | Mean Delay (ms) | Average Per-Run P99.9 Delay (ms) |
|---:|---:|---:|---:|
| 0.1 | 0.00000 | 0.2254 | 1.22 |
| 0.2 | 0.00000 | 0.2670 | 1.52 |
| 0.3 | 0.00003 | 0.3512 | 2.12 |
| 0.4 | 0.05519 | 0.5972 | 3.44 |
| 0.5 | 3.26765 | 1.6004 | 4.52 |

The results show that increasing arrival probability leads to higher mean delay, tail delay, and packet loss.

When arrival probability approaches the service probability, the queue becomes more heavily occupied. At an arrival probability of 0.5, packet loss increases significantly because the finite buffer cannot accommodate all incoming packets.

**Arrival Probability Graphs**

**Mean Delay**

![Arrival Probability vs Mean Delay](graphs/arrival_mean_delay.png)

**Packet Loss**

![Arrival Probability vs Packet Loss](graphs/arrival_packet_loss.png)

**P99.9 Delay**

![Arrival Probability vs P99.9 Delay](graphs/arrival_p99_9_delay.png)

### 8.2 Buffer Capacity Sensitivity

Buffer capacity is varied across 5, 10, 15, 20, and 30 packets. Arrival probability is fixed at 0.4, and service probability is fixed at 0.5.

| Buffer Capacity (Packets) | Packet Loss (%) | Mean Delay (ms) | Average Per-Run P99.9 Delay (ms) |
|---:|---:|---:|---:|
| 5 | 2.9757 | 0.4486 | 2.00 |
| 10 | 0.3773 | 0.5668 | 2.80 |
| 15 | 0.0552 | 0.5972 | 3.44 |
| 20 | 0.0081 | 0.6042 | 3.80 |
| 30 | 0.00042 | 0.6056 | 3.98 |

Increasing buffer capacity significantly reduces packet loss because more incoming packets can be temporarily stored.

However, larger buffers also allow more packets to wait in the queue, potentially increasing mean and tail delay.

These results demonstrate an important trade-off between packet delivery performance and latency in time-sensitive applications.

**Buffer Capacity Graphs**

**Mean Delay**

![Buffer Capacity vs Mean Delay](graphs/buffer_mean_delay.png)

**Packet Loss**

![Buffer Capacity vs Packet Loss](graphs/buffer_packet_loss.png)

**P99.9 Delay**

![Buffer Capacity vs P99.9 Delay](graphs/buffer_p99_9_delay.png)

### 8.3 Service Capacity Sensitivity

Service probability is varied across 0.3, 0.4, 0.5, 0.6, and 0.7 while arrival probability is fixed at 0.4 and buffer capacity at 15 packets.

| Service Probability | Packet Loss (%) | Mean Delay (ms) | Average Per-Run P99.9 Delay (ms) |
|---:|---:|---:|---:|
| 0.3 | 24.943830 | 4.396427 | 8.76 |
| 0.4 | 3.928795 | 2.007923 | 5.88 |
| 0.5 | 0.055188 | 0.597218 | 3.44 |
| 0.6 | 0.000075 | 0.300878 | 1.76 |
| 0.7 | 0.000000 | 0.200129 | 1.04 |

The results show that increasing service probability significantly reduces packet loss and queueing delay.

At a service probability of 0.3, packet loss reaches 24.9438%, with an average delay of 4.3964 ms, whereas at 0.7, no packet loss is observed and average delay decreases to 0.2001 ms.

These findings demonstrate that higher service capacity improves queue performance by processing incoming packets more efficiently and reducing congestion.

**Service Capacity Graphs**

**Packet Loss**

![Service Probability vs Packet Loss](graphs/service_loss_vs_probability.png)

**Mean Delay**

![Service Probability vs Mean Delay](graphs/service_delay_vs_probability.png)

**P99.9 Delay**

![Service Probability vs P99.9 Delay](graphs/service_p99_vs_probability.png)

### 8.4 Overall Sensitivity Findings

The sensitivity analysis highlights three important observations:

1. Increasing packet arrival probability increases queueing delay and packet loss, particularly as traffic intensity approaches the service capacity.
2. Increasing buffer capacity reduces packet loss but can increase packet waiting time and tail delay.
3. Increasing service probability reduces queue congestion, packet loss, and queueing delay under the tested conditions.

These findings demonstrate that queue configuration requires a balance between latency and packet delivery performance.

The results are based on a simplified single-router simulation and do not represent complete end-to-end robotic control or telesurgery performance.

## 9. Project Structure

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
│   ├── traffic_comparison.py
│   ├── arrival_sensitivity.py
│   ├── buffer_sensitivity.py
│   └── service_sensitivity.py
│
├── results/
│   ├── simulation_results.csv
│   ├── traffic_comparison.csv
│   ├── analytical_simulation_comparison.csv
│   ├── arrival_sensitivity.csv
│   ├── buffer_sensitivity.csv
│   └── service_sensitivity.csv
│
├── graphs/
│   ├── mean_delay_comparison.png
│   ├── p99_9_delay_comparison.png
│   ├── packet_loss_comparison.png
│   ├── arrival_mean_delay.png
│   ├── arrival_packet_loss.png
│   ├── arrival_p99_9_delay.png
│   ├── buffer_mean_delay.png
│   ├── buffer_packet_loss.png
│   ├── buffer_p99_9_delay.png
│   ├── service_loss_vs_probability.png
│   ├── service_delay_vs_probability.png
│   └── service_p99_vs_probability.png
│
├── report/
│
└── README.md
```

## 10. Running the Simulations

### Requirements

- Python 3
- Matplotlib for generating performance graphs

Install Matplotlib if it is not already installed:

```bash
python -m pip install matplotlib
```

Run commands from the project root directory.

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

### Run arrival-probability sensitivity analysis

```bash
python simulation/arrival_sensitivity.py
```

### Run buffer-capacity sensitivity analysis

```bash
python simulation/buffer_sensitivity.py
```

### Run service-capacity sensitivity analysis

```bash
python simulation/service_sensitivity.py
```

The simulation results are saved in CSV format under the `results/` directory. Performance graphs are saved in the `graphs/` directory.

## 11. Limitations

This project uses a simplified single-router queueing model. It does not currently represent the complete end-to-end communication path of a remote robotic control or telesurgery system.

The current model does not include:

- Wireless channel fading and interference.
- Network handover and mobility.
- Multi-hop network routing.
- Multiple competing traffic classes.
- Complete robotic control and haptic feedback loops.

Therefore, the measured packet delays represent simulated router queueing delays, not complete end-to-end or round-trip telesurgery latency.

The analytical and simulation models also have different assumptions and event-processing behaviour. Their comparison is therefore illustrative rather than an exact validation of equivalent models.

## 12. Future Research Directions

Potential extensions include:

- Introducing wireless communication effects and channel variability.
- Investigating multi-hop network architectures.
- Evaluating competing traffic and different service policies.
- Modelling end-to-end robotic control and haptic feedback.
- Studying reliability and latency under more realistic network conditions.

## 13. Team Members

- **Aye Mya Mya**
- **Yi-Ze Chen**

**Course:** ECE514  
**Project:** Tactile Internet for Remote Robotic Control and Telesurgery