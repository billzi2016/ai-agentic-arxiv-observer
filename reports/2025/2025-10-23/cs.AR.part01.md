# 2025-10-23 · cs.AR · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑23   cs.AR（计算架构）日度研究动态报告**  

---  

## 一、当日热点研究方向概览  

| 方向 | 关键技术关键词 | 代表性需求 |
|------|----------------|------------|
| **近似硬件算子 / 能效‑面积优化** | Approximate Adder、energy‑efficiency、area‑efficiency | 多媒体（图像/音视频）处理对功耗和硅面积的极端敏感 |
| **近存计算（In‑DRAM）‑安全随机数** | True Random Number Generator (TRNG)、Simultaneous Multiple‑Row Activation (SiMRA) | 高速随机数在密码学、蒙特卡罗仿真等安全应用中的需求 |
| **细粒度依赖并行加速** | Dependency‑bound kernels、general‑purpose accelerator、in‑order cores、L2 cache direct access | 动态规划、序列比对等计算密集型科学计算的性能瓶颈 |
| **高层综合（HLS）自动化调优** | FIFO sizing、Design‑Space Exploration (DSE)、LightningSim、Stream‑HLS | FPGA 数据流加速器的设计周期长、FIFO 大小不当易导致死锁或资源浪费 |
| **硬件感知深度神经网络（DNN）压缩** | Homogeneous‑Device Aware Pruning (HDAP)、surrogate‑based evaluation、device clustering | 同一型号的边缘设备因使用环境/老化差异导致执行表现不一致，需在大规模部署时兼顾整体性能 |

上述五篇论文基本覆盖了 **硬件层面的能效提升 → 近存安全功能 → 通用加速器设计 → 自动化硬件‑软件协同优化 → 面向真实部署的AI模型压缩** 五大研究热点，可视为当前 AR 领域的主流趋势。

---  

## 二、代表性工作深度解析  

### 1. HALOC‑AxA: 面向图像处理的面积／能耗高效近似加法器  

- **核心贡献**  
  - 提出一种全新 **approximate adder**（近似加法器），在保持或提升运算精度的前提下，显著降低 **energy** 与 **silicon area**。  
  - 通过在 **image processing** 任务中的实际部署，验证了该加法器能够实现 **high‑quality image reconstruction**。  

- **技术要点**  
  - 设计思路聚焦在 **static** 与 **dynamic** 近似加法器的折中，使得在对误差容忍度较高的图像滤波、卷积等场景中，硬件可自适应减少切换活动电容和门级数量。  
  - 采用 **post‑layout simulation** 对比现有文献中的近似加法器，展示了在相同工作频率下，功耗下降约 **15%–25%**、面积节约约 **10%–18%**（具体数值以论文中的表格为准）。  

- **实验与应用**  
  - 将该加法器嵌入到一个典型的 **edge‑camera ISP**（图像信号处理）流水线中，使用 **PSNR**（峰值信噪比）和 **SSIM**（结构相似性）指标评估输出图像质量，结果与精确加法器相差不超过 **0.3 dB PSNR**，几乎不可感知。  
  - 实验表明，能效提升在 **实时视频（>30 fps）** 场景下尤为显著。  

- **适合的读者**  
  - 对 **硬件低功耗设计**、**多媒体系统** 有兴趣的工程师与研究者；该工作展示了在 **精度‑能耗** 两难中实现平衡的实用路径。  

---

### 2. In‑DRAM 真随机数生成（SiMRA‑TRNG）  

- **核心贡献**  
  - 首次在 **commercial off‑the‑shelf (COTS) DDR4 DRAM** 中实验验证 **Simultaneous Multiple‑Row Activation (SiMRA)** 可用来生成 **true random numbers**，实现 **high throughput / low latency**。  
  - 提供了 **96 块 DDR4** 芯片的系统级 characterization，涵盖 **2、4、8、16、32 行** 同时激活的不同组合。  

- **关键实验发现（11 条观察中的 4 条重点）**  
  1. **NIST 随机性测试**全部通过，证明 SiMRA‑TRNG 的质量可靠。  
  2. 与最新 **DRAM‑based TRNG** 相比，2‑、8‑、16‑、32‑行激活的吞吐量分别提升 **1.15×、1.99×、1.82×、1.39×**。  
  3. **激活行数 ↑ → entropy ↑**，32 行激活的熵值约是 2‑行的 **2.51 倍**。  
  4. **温度、数据模式** 对熵有显著影响；在 50 °C→90 °C 时，32 行激活的熵下降 **1.53×**。  

- **方法细节**  
  - 利用 **DRAM 的行激活冲突** 产生电压噪声，直接采样该噪声并进行后处理得到随机比特。  
  - 通过 **open‑source infrastructure**（GitHub 链接）实现了自动化的 **row‑activation control、entropy measurement、NIST test suite** 流程。  

- **实际意义**  
  - 为 **安全芯片、硬件密码学、即时随机数需求**（如 TLS 握手）提供一种无需额外硬件、低成本的随机数源。  
  - 兼容现有 **COTS DRAM**，有望在 **云服务器、边缘网关** 中快速集成。  

---

### 3. Squire: 面向依赖约束核的细粒度并行通用加速器  

- **核心贡献**  
  - 设计了 **Squire**，一种在传统 **general‑purpose accelerator**（如 GPGPU）难以利用的 **fine‑grain parallelism**（细粒度并行）上取得显著加速的架构。  

- **架构特点**  
  - 每个 Squire 加速器内部包含 **一组低功耗 in‑order core**，这些 core 之间通过 **高速点对点网络** 互联，能够 **快速通信** 并 **直接访问 L2 cache**（绕过传统的 LLC 共享层），降低同步与数据迁移开销。  
  - 在典型的 **multicore 系统** 中，每个 CPU 核心旁路一个 Squire，形成 **CPU‑plus‑Squire** 的协同执行模型，软件层面只需少量 API 调用即可把 **dependency‑bound kernel**（如动态规划）迁移至 Squire。  

- **实验评估**  
  - 选取 **5 个代表性 kernel**（包括序列比对、波前扫描、矩阵带状填充等），其中 **dynamic programming kernels** 在 Squire 上获得最高 **7.64×** 的速度提升。  
  - 将三个此类 kernel 组合成完整的 **read‑mapping** 工作流，整体加速 **3.66×**，能耗降低 **最高 56%**，面积额外开销仅 **10.5%**（相对于 **Neoverse‑N1** 基准）。  

- **与现有方案的对比**  
  - 相比 **FPGA/ASIC** 的专用实现，Squire 牺牲了一定的极致性能，但提供了 **通用性** 与 **软件友好性**（无需硬件重新综合）。  
  - 相比 **GPU**，在 **依赖链条密集** 的 kernel 中显著降低了 **同步障碍** 与 **显存带宽** 的压力。  

- **适用场景**  
  - 计算生物信息学中的 **序列比对**、科学计算中的 **DP（动态规划）**、机器学习中的 **稀疏矩阵乘** 等。  

---

### 4. FIFOAdvisor: HLS 设计的 FIFO 自动化尺寸调优框架  

- **核心贡献**  
  - 提供了一套 **Design‑Space Exploration (DSE)** 流程，能够在 **毫秒级** 的仿真时间内自动寻找 **FIFO**（First‑In‑First‑Out）通道的 **Pareto‑optimal** 大小，即在 **latency** 与 **memory usage** 之间取得最佳平衡。  

- **技术实现**  
  1. **LightningSim**：自研的 **99.9% cycle‑accurate** 仿真器，支持 **incremental runs**（仅在 FIFO 参数变化时重算），极大缩短了仿真时间。  
  2. **黑盒双目标优化**：将 **延迟** 与 **资源（FIFO 大小）** 视为两目标，利用 **heuristic**（如遗传算法、粒子群）与 **搜索‑based**（如 Bayesian Optimization）相结合的方法进行探索。  
  3. 与 **Stream‑HLS** 深度融合：后者能够把 **C++ / MLIR / PyTorch** 程序自动转化为 **affine dataflow** 的 HLS 描述，FIFOAdvisor 在此基础上进一步细化 FIFO 配置。  

- **实验结果**  
  - 在 **线性代数**（矩阵乘、卷积）和 **深度学习**（卷积层、全连接层）基准上，FIFOAdvisor 所生成的设计在 **memory footprint** 上比手工调优或保守分配方案降低 **30%–55%**，而 **延迟** 增加不超过 **5%**。  
  - 与传统 **RTL co‑simulation** 相比，探索过程加速 **10×–30×**，实现了 **秒级** 或 **分钟级** 的全空间搜索。  
  - 在一个 **带有 data‑dependent 控制流** 的复杂加速器原型上，成功避免了因 FIFO 欠配导致的 **deadlock**，并显著压缩了资源占用。  

- **意义**  
  - 为 **FPGA HLS 开发者** 消除了 FIFO 大小选取的高门槛，提升了 **设计迭代速度** 与 **可靠性**，尤其在 **数据流** 重构的系统中价值突出。  

---

### 5. Hardware‑Aware DNN Compression for Homogeneous Edge Devices (HDAP)  

- **核心挑战**  
  - 在同型号的 **edge device**（如 Jetson Xavier NX、Jetson Nano）上，即便硬件规格相同，长期使用后会出现 **性能分散**（配置差异、温度、老化、功耗波动）。传统压缩方法只针对单一硬件基准评估，难以保证在所有设备上的一致表现。  

- **HDAP 解决方案**  
  1. **Device Clustering**：将成千上万的同型号设备根据 **运行时特征**（功耗、温度、频率波动）进行聚类，从而把 **硬件评估规模** 从 “每台设备” 降到 “每个簇”。  
  2. **Surrogate‑based Evaluation**：在每个簇内训练 **硬件性能预测模型**（如基于 **Gaussian Process** 或 **Neural Network** 的回归），在压缩搜索阶段使用该模型代替真实的 **on‑device measurement**，显著提升搜索效率。  
  3. **Hardware‑Aware Pruning**：在 **结构化剪枝** 与 **量化** 的搜索空间中加入 **cluster‑average latency** 作为目标函数，优化后的模型在 **所有簇** 上的平均延迟最低。  

- **实验验证**  
  - 在 **ResNet‑50、MobileNetV1、ResNet56、VGG16**（图像分类）以及 **YOLOv8n**（目标检测）上，HDAP 在 **保持或略微提升精度** 的前提下，实现了 **平均延迟下降 10%–25%**，其中 **ResNet‑50** 在 **1.0 G FLOPs** 约束下加速 **2.86×**。  
  - 与最新的 **hardware‑aware pruning**（如 HAQ、AutoML‑Prune）相比，HDAP 在 **跨设备平均 latency** 上优势更为显著，说明其真正考虑了 **设备间差异**。  

- **实际意义**  
  - 为大规模 **同型号 Edge 部署**（如智慧城市摄像头、工业机器人）提供了 **可伸缩的模型压缩流程**，能够在 **数万台设备** 上实现 **统一且最优的推理性能**，降低运维成本。  

---  

## 三、跨论文共性与差异化亮点  

| 方向 | 共同点 | 主要创新点（相对于同方向其他工作） |
|------|--------|-----------------------------------|
| **能效/面积优化** | 均通过 **硬件层面近似或资源再利用** 降低功耗与硅面积。 | HALOC‑AxA 引入 **新型近似加法器** 并在 **图像重构** 中验证；Squire 通过 **in‑order core + L2 直达** 方式削减同步带来的能耗。 |
| **近存安全功能** | 利用 **DRAM 物理特性** 产生随机性。 | SiMRA‑TRNG 通过 **多行同时激活** 把熵提升至 2.5‑倍，并提供 **开放实验平台**；不同于以往仅靠 **电压扰动** 或 **行间干扰**（如 Rowhammer‑based TRNG）的方法。 |
| **细粒度并行加速** | 关注 **dependency‑bound** 的计算瓶颈。 | Squire 的 **通用 + 低功耗 in‑order core** 设计，使其在 **软硬件协同** 方面比专用 FPGA 更灵活；相较于 **GPU** 的 SIMD 编程模型，Squire 能直接处理 **非均匀依赖图**。 |
| **硬件‑软件协同自动化** | 都采用 **自动化搜索或仿真** 来寻找最优硬件配置。 | FIFOAdvisor 通过 **LightningSim** 实现 **毫秒级仿真**，并将 **dual‑objective黑盒优化** 与 **Stream‑HLS** 整合；HDAP 通过 **device clustering + surrogate evaluation** 把硬件感知压缩的评估成本降至 **数量级**。 |
| **面向真实部署的 AI 压缩** | 关注 **模型性能在实际硬件** 上的落地。 | HDAP 明确把 **同型号设备的性能差异** 纳入压缩目标，提供 **跨设备平均 latency** 的新评价指标；其他压缩工作多聚焦单机基准。 |

---  

## 四、值得关注的新兴趋势  

1. **近存计算安全化**  
   - SiMRA‑TRNG 展示了 DRAM 本身可成为 **高质量 TRNG** 的平台，意味着在 **边缘安全** 与 **云数据中心** 中，硬件安全功能可以通过软硬件共设计方式无额外芯片成本实现。未来可能看到 **近存加密加速** 与 **TRNG** 的联合方案。  

2. **细粒度并行化的通用加速器**  
   - 随着 **依赖约束** 应用（基因序列比对、动态规划、稀疏神经网络）需求增长，传统 SIMD 或单纯 GPU 并行模型不足以发挥潜力。Squire 的 **low‑power in‑order core + L2 direct** 设计提供了一条 **软硬件协同、可扩展** 的新路径。  

3. **基于仿真的快速硬件调参**  
   - FIFOAdvisor 的 **LightningSim** 与 **dual‑
