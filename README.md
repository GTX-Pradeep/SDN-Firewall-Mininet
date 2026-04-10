# SDN-Based Rule Firewall 
**Course:** COMPUTER NETWORKS   
**Student Name:** Pradeep T  
**Emulation Environment:** Mininet  
**Controller:** POX (OpenFlow 1.0)

---

## 1. Problem Statement & Objective
The objective of this project is to implement a Software-Defined Networking (SDN) solution to demonstrate:
- **Controller-Switch Interaction:** Using the POX controller to manage an Open vSwitch.
- **Match-Action Flow Rules:** Designing specific rules to block/allow traffic based on IP and Port.
- **Network Observation:** Measuring performance metrics like Latency (Ping) and Throughput (iPerf).

---

## 2. Network Topology & Setup
The topology consists of a **single star network** created via Mininet:
- **Hosts:** 4 (h1, h2, h3, h4)
- **Switch:** 1 Open vSwitch (s1)
- **Controller:** Remote POX Controller

### Execution Commands:
1. **Start Controller:** `./pox.py log.level --DEBUG of_firewall forwarding.l2_learning`
2. **Start Mininet:** `sudo mn --topo single,4 --controller remote --switch ovsk`

![Mininet Topology Setup](snd/topology_setup.jpeg)

---

## 3. Implementation Logic
The firewall logic is defined in `of_firewall.py`. It uses the `ConnectionUp` event to push proactive flow rules to the switch.

### Match-Action Design:
- **Firewall Rule:** Matches `nw_src=10.0.0.3` and `nw_dst=10.0.0.4`. The action is set to **DROP**.
- **Port Security:** Matched traffic for TCP Port 80 is also dropped.
- **Dynamic Learning:** The `l2_learning` module handles standard MAC-learning forwarding for all other traffic.

![Controller Firewall Installation](snd/controller_logs.jpeg)
![L2 Learning discovery](snd/l2_learning_logs.jpeg)

---

## 4. Functional Verification (Demo)

### Scenario 1: Connectivity Test (Ping)
- **Success:** Traffic between authorized hosts (`h1` and `h2`) shows 0% packet loss.
- **Blocked:** Traffic from `h3` to `h4` results in **100% packet loss**, verifying the firewall.

![Ping Test Results](snd/ping_test.png)

### Scenario 2: Switch Flow Table Analysis
Using `sudo ovs-ofctl dump-flows s1`, we verify that the controller has successfully pushed the hardware rules.

![Hardware Flow Table](snd/flow_table.jpeg)

---

## 5. Performance Observation & Analysis

### Throughput Analysis (iPerf)
We initialized an iPerf server and client to measure the network capacity.
- **Measurement:** The link achieved a throughput of **42.3 Gbits/sec**.
- **Analysis:** This shows high efficiency; once the controller installs the flow rule, the switch forwards packets at local kernel speeds without further overhead.

**Server Initialization:**
![iPerf Server Start](snd/iperf_server_init.jpeg)

**Bandwidth Results:**
![iPerf Results](snd/iperf_bandwidth_test.jpeg)

---

## 6. Project Structure
- `of_firewall.py`: SDN Controller script.
- `snd/`: Directory containing all proof-of-execution screenshots.
- `README.md`: Project documentation and analysis.

## References
- POX Controller Wiki: https://github.com/noxrepo/pox/wiki
- Mininet Official Documentation: http://mininet.org/
