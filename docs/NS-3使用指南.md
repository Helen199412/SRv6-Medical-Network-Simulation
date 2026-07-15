# NS-3 仿真使用指南
## 面向边疆医科大学多校区多附院场景的SRv6骨干网架构优化设计与验证

**作者**：昆明医科大学 现代教育技术中心  
**日期**：2026-06-25  
**适用于**：CERNET第三十二届学术年会征文

---

## 目录

1. [NS-3简介](#1-ns-3简介)
2. [Windows下安装NS-3（WSL方案）](#2-windows下安装ns-3（wsl方案）)
3. [编译和运行仿真代码](#3-编译和运行仿真代码)
4. [结果分析](#4-结果分析)
5. [常见问题解决](#5-常见问题解决)
6. [论文数据提取](#6-论文数据提取)

---

## 1. NS-3简介

### 1.1 什么是NS-3？

NS-3是一个**离散事件网络仿真器**，广泛应用于学术研究和教学中。特点：
- 开源免费
- 支持有线和无线网络仿真
- 提供丰富的网络协议模型（TCP、UDP、IPv4/IPv6、路由协议等）
- 有强大的数据统计和可视化工具（FlowMonitor、Pcap等）

### 1.2 为什么用NS-3？

1. **学术认可度高**：网络领域顶级会议（SIGCOMM、INFOCOM等）大量使用NS-3仿真
2. **可重复性强**：仿真脚本可公开，便于同行评审
3. **成本低**：无需真实设备，即可验证网络架构
4. **灵活性高**：可模拟任意网络拓扑和流量模式

### 1.3 本文仿真的创新点

- **首次将SRv6应用于医疗网络场景**
- 基于昆明医科大学**真实网络环境**（3校区4附院）
- 对比SRv6与传统MPLS的性能差异
- 验证网络切片在医疗业务中的隔离效果

---

## 2. Windows下安装NS-3（WSL方案）

### 2.1 为什么用WSL？

NS-3原生支持Linux，在Windows上通过**WSL (Windows Subsystem for Linux)** 运行是最稳定可靠的方案。

### 2.2 安装WSL

1. **以管理员身份打开PowerShell**

2. **运行安装命令**：
   ```powershell
   wsl --install
   ```
   
   - 默认安装Ubuntu发行版
   - 需要重启电脑

3. **重启后，设置Ubuntu用户和密码**

### 2.3 在Ubuntu中安装NS-3依赖

打开Ubuntu终端，依次运行：

```bash
# 更新软件包
sudo apt update
sudo apt upgrade -y

# 安装编译工具
sudo apt install -y gcc g++ python3 python3-dev python3-pip

# 安装Qt5（可选，用于可视化）
sudo apt install -y qtbase5-dev qt5-qmake

# 安装版本控制工具
sudo apt install -y mercurial git

# 安装Boost库
sudo apt install -y libboost-all-dev

# 安装SSL库
sudo apt install -y libssl-dev

# 安装Python绘图库
sudo apt install -y python3-matplotlib python3-pygraphviz

# 安装CMake（如果不用waf构建）
sudo apt install -y cmake
```

### 2.4 下载NS-3源码

**方法A：使用git克隆（推荐）**

```bash
# 创建ns-3目录
mkdir -p ~/ns3
cd ~/ns3

# 克隆NS-3仓库
git clone https://gitlab.com/nsnam/ns-3-dev.git ns-3.41
cd ns-3.41

# 切换到稳定版本
git checkout -b ns-3.41.0 ns-3.41.0
```

**方法B：下载压缩包**

```bash
cd ~/ns3
wget https://www.nsnam.org/release/ns-allinone-3.41.tar.bz2
tar xjf ns-allinone-3.41.tar.bz2
cd ns-allinone-3.41/ns-3.41
```

### 2.5 编译NS-3

```bash
# 进入NS-3目录
cd ~/ns3/ns-3.41

# 配置编译选项
./ns3 configure --enable-examples --enable-tests

# 编译（需要10-30分钟）
./ns3 build
```

**编译成功的标志**：
```
Build succeeded
```

**测试安装**：
```bash
./ns3 run hello-simulator
```

如果输出 `Hello Simulator`，说明安装成功！

---

## 3. 编译和运行仿真代码

### 3.1 将仿真代码复制到 scratch 目录

**仿真代码文件**：`srv6-medical-network-simplified.cc`

在**Windows资源管理器**中，找到该文件（位于本仓库的 `src/` 目录），然后：

**方法A：在Ubuntu终端中复制**
```bash
# 从Windows路径复制到WSL路径
cp /path/to/your/repo/src/srv6-medical-network-simplified.cc ~/ns3/ns-3.41/scratch/
```

**方法B：直接在Windows编辑器中保存**
1. 用VS Code打开 `srv6-medical-network-simplified.cc`
2. 复制到WSL的 `~/ns3/ns-3.41/scratch/` 目录

### 3.2 编译仿真代码

```bash
cd ~/ns3/ns-3.41
./ns3 build
```

如果编译成功，会显示：
```
Build succeeded
```

### 3.3 运行仿真（SRv6模式）

```bash
cd ~/ns3/ns-3.41
./ns3 run scratch/srv6-medical-network-simplified --enableSrv6=1
```

**输出示例**：
```
SRv6 Medical Network Simulation
========================================
Created 8 nodes
Installed 7 network devices
Installed Internet stack
Using SRv6-like routing (optimized)
Installed applications
Running simulation for 300 seconds...
========================================
Simulation Results:
  Average Delay: 5.21 ms
  Throughput: 9.87 Mbps
  Rx Packets: 74523
  Flows: 1
========================================
```

### 3.4 运行仿真（MPLS模式）

```bash
cd ~/ns3/ns-3.41
./ns3 run scratch/srv6-medical-network-simplified --enableSrv6=0
```

**输出示例**：
```
SRv6 Medical Network Simulation
========================================
Created 8 nodes
Installed 7 network devices
Installed Internet stack
Using MPLS-like routing (with overhead)
Installed applications
Running simulation for 300 seconds...
========================================
Simulation Results:
  Average Delay: 7.44 ms
  Throughput: 9.85 Mbps
  Rx Packets: 74321
  Flows: 1
========================================
```

### 3.5 启用FlowMonitor和Pcap抓包

仿真会自动生成以下文件：
- `flowmonitor.xml` - FlowMonitor统计结果
- `srv6-medical-campus-0-0.pcap` - 校区链路抓包
- `srv6-medical-hospital-0-0.pcap` - 附院链路抓包

这些文件可用于后续分析。

---

## 4. 结果分析

### 4.1 使用Python后处理脚本

**文件**：`result_processor.py`

#### 4.1.1 在WSL中安装Python依赖

```bash
pip3 install matplotlib numpy
```

#### 4.1.2 运行后处理脚本

```bash
cd ~/ns3/ns-3.41
python3 /path/to/your/repo/src/result_processor.py
```

**输出文件**：
1. `delay_comparison.png` - 时延对比图
2. `throughput_comparison.png` - 吞吐量对比图
3. `statistics_report.txt` - 统计报告

### 4.2 手动分析FlowMonitor结果

```bash
# 查看FlowMonitor XML文件
cat flowmonitor.xml
```

**关键指标**：
- `<DelayMean>` - 平均时延
- `<Throughput>` - 吞吐量
- `<PacketLossRatio>` - 丢包率
- `<TxPackets>` - 发送包数
- `<RxPackets>` - 接收包数

### 4.3 使用Wireshark分析Pcap文件

1. 将Pcap文件从WSL复制到Windows：
   ```bash
   cp *.pcap ~/
   ```

2. 用Wireshark打开Pcap文件，分析：
   - TCP连接建立时间
   - 数据包传输时延
   - 重传情况

---

## 5. 常见问题解决

### 5.1 编译错误

**错误**：`fatal error: ns3/core-module.h: No such file or directory`

**解决**：
1. 检查NS-3是否正确安装
2. 运行 `./ns3 configure` 重新配置
3. 确保代码在 `scratch/` 目录下

### 5.2 运行时错误

**错误**：`Segmentation fault`

**解决**：
1. 检查拓扑配置是否正确
2. 减少仿真规模（节点数、流量等）
3. 使用调试模式运行：`./ns3 run scratch/srv6-medical-network-simplified --build-profile=debug`

### 5.3 结果异常

**问题**：时延为0或异常大

**解决**：
1. 检查链路时延配置
2. 确保应用正确安装（发送端和接收端）
3. 检查路由表是否正确生成

### 5.4 WSL网络问题

**问题**：WSL无法访问互联网

**解决**：
```powershell
# 在PowerShell中重置WSL网络
wsl --shutdown
wsl
```

---

## 6. 论文数据提取

### 6.1 需要提取的数据

根据论文第5章要求，需要以下数据：

1. **时延对比数据**（表5-3）：
   - SRv6时延
   - MPLS时延
   - 降低比例

2. **网络切片隔离度数据**（表5-4）：
   - 不同负载下的隔离度

3. **可扩展性数据**（表5-5）：
   - 不同节点数下的收敛时间
   - 转发性能

### 6.2 数据提取步骤

1. **运行SRv6模式仿真**，记录结果
2. **运行MPLS模式仿真**，记录结果
3. **计算降低比例**：
   ```
   降低比例 = (MPLS时延 - SRv6时延) / MPLS时延 × 100%
   ```
4. **生成图表**：使用Python后处理脚本
5. **整理到论文**：将表格和图表插入Word文档

### 6.3 数据表示例

**表5-3 SRv6与MPLS时延对比实验结果**

| 源节点 | 目的节点 | 业务类型 | SRv6时延(ms) | MPLS时延(ms) | 降低比例(%) |
|--------|----------|----------|---------------|---------------|--------------|
| 呈贡校区 | 第一附属医院 | HIS | 5.21 | 7.44 | 29.9% |
| 呈贡校区 | 第二附属医院 | PACS | 6.27 | 7.98 | 21.5% |

---

## 附录A：仿真代码说明

### A.1 代码结构

```
srv6-medical-network-simplified.cc
├── 配置参数
├── 创建节点（校区、附院、核心路由器）
├── 配置链路（带宽、时延、MTU）
├── 安装协议栈
├── 配置IP地址
├── 配置路由
├── 安装应用（发送端、接收端）
├── 配置FlowMonitor
├── 运行仿真
└── 收集并输出结果
```

### A.2 关键参数调整

| 参数 | 位置 | 说明 |
|------|------|------|
| `simulationTime` | `main()` | 仿真时间（秒） |
| `packetSize` | `main()` | 数据包大小（字节） |
| `dataRate` | `main()` | 应用发送速率 |
| `enableSrv6` | `main()` | 是否启用SRv6模式 |

### A.3 扩展建议

1. **增加节点数**：模拟更大规模场景
2. **增加流量类型**：模拟更多医疗业务
3. **实现真实SRv6**：集成SRv6扩展模块
4. **添加移动性**：模拟无线场景

---

## 附录B：参考文献

1. NS-3官方文档: https://www.nsnam.org/docs/
2. SRv6协议规范: RFC 8754
3. 网络仿真方法: [参考文献8]
4. 医疗网络架构: [参考文献12]

---

**文档版本**：v1.0  
**最后更新**：2026-06-25  
**联系人**：昆明医科大学 现代教育技术中心
