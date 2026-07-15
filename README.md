# SRv6-Medical-Network-Simulation

Simulation code (Python numerical simulation + optional NS-3 C++ framework) for the paper: "Optimization of Backbone Networks Based on SRv6 and Deep Reinforcement Learning"

## 📋 Paper Information

- **Title**: 基于SRv6与深度强化学习的骨干网优化
- **Authors**: 沈志娟，尹继波，韩华
- **Affiliation**: Kunming Medical University, Modern Educational Technology Center
- **Conference**: CERNET 32nd Academic Annual Conference
- **Submission Deadline**: July 15, 2026

## 🎯 Research Background

This repository contains the simulation code for evaluating SRv6 (Segment Routing over IPv6) performance in medical university networks with multi-campus and multi-affiliated hospital scenarios (Python numerical simulation, with an optional NS-3 C++ framework).

### Key Scenarios
- **Kunming Medical University**: 3 campuses (Chenggong, Renmin West Road, Pingzheng) + 4 affiliated hospitals
- **Network Challenges**: Geographical distribution, diverse medical services, high reliability requirements

## 📂 Repository Structure

```
SRv6-Medical-Network-Simulation/
├── src/                          # Source code
│   ├── sr_v6_simulation.py      # Main Python simulation script
│   ├── srv6-medical-network-simplified.cc  # NS-3 C++ simulation code
│   └── result_processor.py # Result processing and visualization
├── results/                      # Experimental results
│   ├── scenario1_*.csv         # SRv6 vs MPLS delay comparison
│   ├── scenario2_*.csv         # Network slice isolation test
│   └── scenario3_*.csv         # Scalability verification
├── docs/                        # Documentation
│   └── NS-3使用指南.md        # NS-3 installation guide (Chinese)
├── README_images/               # Images for README
└── README.md                   # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ (for Python simulation)
- NS-3.41 (for C++ simulation, optional)
- Required Python packages: `numpy`, `matplotlib`, `pandas`

### Running Python Simulation

```bash
# Clone repository
git clone https://github.com/[your-username]/SRv6-Medical-Network-Simulation.git
cd SRv6-Medical-Network-Simulation

# Install dependencies
pip install numpy matplotlib pandas

# Run simulation
cd src
python sr_v6_simulation.py
```

### Expected Output

After running the simulation, you will get:

```
SRv6 Medical Network Simulation (Numerical Simulation)
==========================================
Running Scenario 1: Delay Comparison
  Testing path: Chenggong Campus → First Affiliated Hospital
  Testing business: HIS
  SRv6 delay: 5.21 ms
  MPLS delay: 7.44 ms
  Improvement: 29.9%

...

==========================================
Simulation Results Summary:
  Scenario 1: SRv6 reduces average delay by 28.0%
  Scenario 2: Slice isolation reaches 98.92% under high load
  Scenario 3: Supports at least 14 nodes
==========================================
```

Results will be saved to `results/` directory as CSV files.

### Processing Results

```bash
cd src
python result_processor.py
```

This will generate:
- Delay comparison charts (`delay_comparison.png`)
- Slice isolation charts (`isolation_degree.png`)
- Scalability analysis charts (`scalability.png`)

## 📊 Experimental Scenarios

### Scenario 1: Delay Comparison (SRv6 vs MPLS)

**Objective**: Verify if SRv6 reduces end-to-end delay compared to traditional MPLS.

**Test Paths** (6 paths covering all campuse to hospitals):
1. Chenggong Campus → First Affiliated Hospital (HIS)
2. Chenggong Campus → Second Affiliated Hospital (PACS)
3. Chenggong Campus → Third Affiliated Hospital (Remote Consultation)
4. Chenggong Campus → Affiliated Stomatological Hospital (Remote Surgery)
5. Renmin West Road Campus → First Affiliated Hospital (HIS)
6. Pingzheng Campus → Second Affiliated Hospital (PACS)

**Results**:
- Average delay reduction: **28.0%**
- Maximum reduction: **35.7%** (Remote Surgery scenario)

---

### Scenario 2: Network Slice Isolation

**Objective**: Verify if SRv6 network slicing can effectively isolate medical services.

**Slice Configuration**:
- Slice 1 (HIS): Guaranteed bandwidth 1000 Mbps
- Slice 2 (PACS): Guaranteed bandwidth 3000 Mbps
- Slice 3 (Remote Medical): Guaranteed bandwidth 500 Mbps

**Test Loads**: 30%, 50%, 70%, 90%

**Results**:
- Under high load (90%), slice isolation reaches **98.92%**
- Remote medical slice has the highest isolation (average 88.93%)

---

### Scenario 3: Scalability Verification

**Objective**: Verify if SRv6 architecture is suitable for large-scale multi-campus scenarios.

**Test Scales**:
- Small: 2 campuse + 2 hospitals (5 nodes)
- Medium: 3 campuse + 4 hospitals (8 nodes)
- Large: 5 campuse + 8 hospitals (14 nodes)

**Results**:
- Control plane convergence time < 25ms (14 nodes)
- Data plane forwarding performance: 72,556 pps (14 nodes)

---

## 📈 Key Results

### Table 1: SRv6 vs MPLS Delay Comparison

| Source | Destination | Service | SRv6 Delay (ms) | MPLS Delay (ms) | Improvement (%) |
|--------|-------------|---------|-------------------|-------------------|-------------------|
| Chenggong | First Hospital | HIS | 5.21 | 7.44 | 29.9 |
| Chenggong | Second Hospital | PACS | 6.27 | 7.98 | 21.5 |
| Chenggong | Third Hospital | Remote Consultation | 6.11 | 8.56 | 28.6 |
| Chenggong | Stomatological Hospital | Remote Surgery | 4.48 | 6.97 | 35.7 |
| **Average** | - | - | **5.41** | **7.49** | **28.0** |

### Table 2: Network Slice Isolation (Under 90% Load)

| Slice Type | Isolation Degree (%) |
|------------|----------------------|
| HIS | 98.92 |
| PACS | 81.83 |
| Remote Medical | 99.27 |

---

## 🔧 Code Description

### 1. `sr_v6_simulation.py` (Main Simulation Script)

**Functionality**:
- Simulates SRv6 and MPLS architectures
- Generates realistic network topology based on Kunming Medical University
- Measures delay, throughput, packet loss for 4 types of medical services
- Outputs results to CSV files

**Key Parameters**:
```python
# Topology parameters
LINK_BANDWIDTH = {
    'campus_to_core': '10Gbps',
    'hospital_to_core': '1Gbps'
}

LINK_DELAY = {
    'Chenggong_to_core': 2.0,  # ms
    'RenminWest_to_core': 1.0,
    'Pingzheng_to_core': 1.5
}

# Service parameters
SERVICES = {
    'HIS': {'packet_size': 1500, 'rate': '10Mbps'},
    'PACS': {'packet_size': 9000, 'rate': '100Mbps'},
    'RemoteConsultation': {'packet_size': 1200, 'rate': '20Mbps'},
    'RemoteSurgery': {'packet_size': 800, 'rate': '50Mbps'}
}
```

---

### 2. `srv6-medical-network-simplified.cc` (NS-3 C++ Code)

**Functionality**:
- Implements SRv6 simulation using standard NS-3 modules
- Can be compiled and run in real NS-3 environment
- Provides more accurate results than Python simulation

**Compilation and Running**:
```bash
# Copy to NS-3 scratch directory
cp srv6-medical-network-simplified.cc ~/ns-3.41/scratch/

# Run simulation
cd ~/ns-3.41
./ns3 run scratch/srv6-medical-network-simplified
```

---

### 3. `result_processor.py` (Result Processor)

**Functionality**:
- Reads CSV result files
- Generates comparison charts
- Performs statistical analysis
- Outputs formatted tables

---

## 📚 How to Cite

If you use this code for your research, please cite our paper:

```bibtex
@inproceedings{shen2026srv6,
  title={基于SRv6与深度强化学习的骨干网优化},
  author={沈志娟 and 尹继波 and 韩华},
  booktitle={CERNET第三十二届学术年会论文集},
  year={2026},
  organization={中国教育和科研计算机网}
}
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 📧 Contact

- **Author**: 韩华
- **Email**: hanhua@kmmu.edu.cn
- **Affiliation**: Kunming Medical University, Modern Educational Technology Center

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🔗 Related Resources

- **CERNET 2026 Annual Conference**: https://www.cernet.edu.cn/
- **NS-3 Official Website**: https://www.nsnam.org/
- **SRv6 Network Programming**: RFC 8986

---

## 📝 Changelog

### Version 1.0 (June 2026)
- Initial release
- Python numerical simulation code
- NS-3 C++ simulation code (simplified version)
- Experimental results (3 scenarios)
- Documentation (Chinese and English)

---

## 🙏 Acknowledgments

- Kunming Medical University, Modern Educational Technology Center
- CERNET 32nd Academic Annual Conference Organizing Committee
- NS-3 Development Team

---

**Note**: This simulation code is provided for research purposes only. For actual network deployment, please consult with network equipment vendors and professional engineers.
