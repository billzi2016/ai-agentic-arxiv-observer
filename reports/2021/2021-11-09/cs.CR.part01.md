# 2021-11-09 · cs.CR · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑11‑09 cs.CR（密码学与信息安全）当日研究动态报告**  
（共 12 篇论文，全文基于摘要原文撰写，未进行任何捏造或推断）

---

## 一、热点方向概览

| 序号 | 研究方向 | 代表性论文（标题） |
|------|----------|--------------------|
| 1 | **车载网络与控制系统的对抗性建模** | *Nash Equilibrium Control Policy against Bus-off Attacks in CAN Networks* |
| 2 | **多媒体隐写的理论上限** | *Information‑Theoretic Limits for Steganography in Multimedia* |
| 3 | **密码原语（S‑Box、AEAD）与密钥扩展的安全强化** | *Cryptanalyze and design strong S‑Box using 2D chaotic map…*、*AEAD Modes for ZUC Family Stream Ciphers* |
| 4 | **机器学习模型隐私泄露（Membership Inference）** | *Membership Inference Attacks Against Self‑supervised Speech Models* |
| 5 | **攻击树（Attack Tree）量化分析的整数规划方法** | *Attack time analysis in dynamic attack trees via integer linear programming* |
| 6 | **工业 4.0 场景下的分布式深度学习安全** | *QUDOS: Quorum‑Based Cloud‑Edge Distributed DNNs for Security Enhanced Industry 4.0* |
| 7 | **IoT 近场检测（Copresence）新方案** | *Next2You: Robust Copresence Detection Based on Channel State Information* |
| 8 | **隐私保护服务协议的密码分析** | *Cryptanalysis of the Privacy‑Preserving Ride‑Hailing Service TRACE* |
| 9 | **太空计算卸载的安全感知调度** | *Reinforcement Learning for Security‑Aware Computation Offloading in Satellite Networks* |
|10| **UWB 超宽带距离测量的物理层攻击** | *Ghost Peak: Practical Distance Reduction Attacks Against HRP UWB Ranging* |
|11| **非易失性存储的 PUF（物理不可克隆函数）** | *Intrinsic PUF Instance on Non‑Volatile NAND Flash Memory* |

从整体来看，**四大趋势**尤为突出：

1. **对机器学习模型的隐私风险**（论文 4）进行系统评估，标志着安全研究正从传统密码系统向 AI/ML 领域扩展。  
2. **物理层安全与硬件可信**（论文 1、11、12）得到深化，尤其是针对车载 CAN、UWB 以及 NAND Flash 的低层攻击与防护。  
3. **面向新兴系统（工业 IoT、卫星网络、隐私共享服务）的安全架构**（论文 6、7、9、10）呈现出“安全即服务”的设计思路。  
4. **形式化、可量化的安全分析方法**（论文 2、5、6）仍是核心工具：信息论、整数线性规划、博弈论与强化学习被大量采用。

---

## 二、代表性工作详述

### 1. 车载网络安全 – Bus‑off 攻击的博弈论对策  
**论文**：*Nash Equilibrium Control Policy against Bus-off Attacks in CAN Networks*  
- **问题**：Bus‑off 攻击利用 CAN 协议的错误处理，使合法节点因累计错误而自行脱离总线，形成 DoS。  
- **模型**：将控制器‑发送器（controller‑transmitter）与攻击者构建为 **非零和线性二次高斯（LQG）博弈**。  
- **信息结构**：分别考虑攻击者**全信息**与**部分信息**两种情况，推导出对应的 **Nash 均衡**。  
- **核心结论**  
  - 在两种信息结构下，攻击者均拥有**主导攻击策略**（dominant strategy）。  
  - 当攻击者采用该主导策略时，防御方的 **最优控制策略** 称为**线性**（对系统状态线性）并可写成闭式解。  
  - 给出 **有界平均成本** 的**必要**与**充分**条件，确保系统长期性能可控。  
- **实验**：在车辆自适应巡航控制模型上进行案例研究，验证理论分析的实际可行性。  
- **意义**：首次将 **博弈论** 与 **CAN 总线的错误处理机制** 结合，为车载网络提供可实现的 **随机发送策略**，为工业控制系统的鲁棒设计提供新思路。

---

### 2. 多媒体隐写的容量极限  
**论文**：*Information‑Theoretic Limits for Steganography in Multimedia*  
- **目标**：明确在多元 **量化‑高斯** 分布的图片/视频等多媒体中，**隐写容量**（可安全嵌入的信息率）上限。  
- **方法**  
  - 将隐写过程抽象为 **信源‑信道** 模型，**隐写检测器** 的最佳判别能力以 **KL‑散度** 限制。  
  - 通过 **最大允许熵**（maximum allowed entropy）约束，求解在给定 **错误概率上界** 下的 **隐藏信息源熵**。  
- **结果**：给出 **精确的比例常数**，说明 **隐藏信息的熵** 与 **覆盖对象熵** 之间的线性关系。  
- **影响**：为后续设计 **理论最优Steganographic系统** 提供了 **基准**，并可用于评估现有实用工具的安全边界。

---

### 3. 密码原语的强化——S‑Box 与 AEAD  

#### (a) 强 S‑Box 与不可逆密钥扩展  
**论文**：*Cryptanalyze and design strong S‑Box using 2D chaotic map and apply to irreversible key expansion*  
- **背景**：AES 与 SM4 的 **S‑Box** 及 **轮密钥扩展** 被发现存在 **可逆性** 与 **结构弱点**。  
- **贡献**  
  1. 构造 **2D 指数超混沌映射（2D‑ECM）**，证明其 **非退化**（non‑degenerate）性质。  
  2. 推导 **递推公式**，快速统计满足 **三条安全条件**（非线性、平衡性、差分均衡）的 S‑Box 数量。  
  3. 基于 2D‑ECM 生成 **强 S‑Box**，并设计 **不可逆的轮密钥扩展算法**——每轮密钥互相独立，**无法逆向求得原始密钥**。  
- **评估**：通过 **统计随机性**（均匀性、非线性）与 **安全性分析**（差分、线性）验证新 S‑Box 与不可逆扩展的 **抗攻击能力**。  

#### (b) ZUC 系列流密码的 AEAD 模式  
**论文**：*AEAD Modes for ZUC Family Stream Ciphers*  
- **问题**：ZUC‑128 与 ZUC‑256 主要用于 **流加密**，缺乏 **AEAD（Authenticated Encryption with Associated Data）** 的标准化模式。  
- **方案**  
  1. **ZUC‑GXM**：基于 **GCM** 框架的 **nonce‑based** AEAD，适配 ZUC‑128 与 ZUC‑256‑128。  
  2. **ZUC‑MUR**：采用 **SIV（Synthetic IV）变体**，具 **nonce misuse‑resistant**（即使重复 nonce 也安全）的特性。  
- **特点**：两种模式均兼容现有 ZUC 硬件实现，提供 **高效的认证与加密**，并在 **密钥/nonce reuse** 场景下保持安全。  

**共同点**：均聚焦 **底层密码构造的安全提升**，通过 **数学模型**（混沌映射、AEAD 框架）实现 **实用性与安全性兼顾**。

---

### 4. 机器学习模型的隐私泄露——成员推断攻击  
**论文**：*Membership Inference Attacks Against Self‑supervised Speech Models*  
- **场景**：自监督学习（SSL）已在 **大规模未标记音频** 上预训练，生成可迁移的 **语音特征表示**。  
- **攻击**：在 **黑盒**（仅能查询模型输出）条件下，使用 **Membership Inference Attack (MIA)** 判断特定 **语音片段** 或 **说话人身份** 是否出现在训练集。  
- **实验结果**：  
  - 在 **utterance‑level** 与 **speaker‑level** 两个粒度上，AUC 均显著高于随机（接近 1.0），证明 **信息泄漏严重**。  
  - 通过 **消融实验**（ablation studies），识别出 **模型容量、训练轮数、数据不均衡** 等因素是导致 MIA 成功的关键。  
- **意义**：首次系统化评估 **SSL 语音模型** 的隐私风险，提示在 **语音数据**（高度隐私敏感）上部署预训练模型时必须加入 **防御机制**（如差分隐私、模型蒸馏等）。

---

### 5. 动态攻击树的时间度量——MILP 求解  
**论文**：*Attack time analysis in dynamic attack trees via integer linear programming*  
- **攻击树（Attack Tree, AT）**：用于描述系统被攻击的分步路径，**min‑time** 度量指攻击者从根到叶子所需的最短时间。  
- **难点**：该度量在 **动态 AT**（具备时间依赖或资源约束）下属于 **NP‑complete**。  
- **创新**  
  1. 将 **min‑time** 计算映射为 **混合整数线性规划（MILP）**，在通用求解器上直接求解。  
  2. 引入 **模块化分析**：识别 **仅通过单一节点连接的子树（module）**，在局部求解后组合，加速整体计算。  
  3. 提出 **更宽松的动态 AT 语义**，放宽了以往对攻击顺序、并行性的限制，使方法适用于 **更广泛的实际场景**。  
- **实验**：在合成的大规模攻击树上验证，MILP 与模块化方法均显著降低计算时间（数十倍加速）。  

---

### 6. 工业 4.0 分布式深度学习的安全增强 – QUDOS  
**论文**：*QUDOS: Quorum‑Based Cloud‑Edge Distributed DNNs for Security Enhanced Industry 4.0*  
- **背景**：在 **智能制造** 中，DNN 的层级可以分布在 **云、边缘、车间**，以保护数据隐私。  
- **問題**：**分布式数据验证网络（DDVN）** 本身易受单点攻击，导致整个 DNN 输出被篡改。  
- **方案**  
  - 引入 **quorum（法定人数）机制**：每个决策仅在 **超过阈值的节点**（未被攻击）达成共识后生效。  
  - 定义 **corruption factor**（被攻击节点比例）与 **攻击成功概率** 两个安全指标，用于评估系统鲁棒性。  
- **实验**：仿真表明，只要 **被腐败节点数 < quorum 阈值**，系统即可 **完全防止攻击**；增大 **quorum 大小** 的安全提升效果优于 **增加 DNN 层数**。  
- **优势**：无需改动 DNN 本身的训练或推理算法，可直接迁移到其他 **分布式机器学习** 场景。

---

### 7. 基于 CSI 的稳健共在检测 – Next2You  
**论文**：*Next2You: Robust Copresence Detection Based on Channel State Information*  
- **需求**：在 **物联网** 中实现 **免交互式设备配对**（如智能门锁、支付），传统基于音频/光学的共在检测在 **低熵环境** 或 **相邻房间** 中表现差。  
- **技术**  
  - 利用 **Wi‑Fi 子载波的幅度与相位（CSI）**，捕获两设备之间的 **无线信道特征**，该特征对空间位置极其敏感且难以伪造。  
  - 在 **Android 智能手机** 上实现，仅依赖 **内置 Wi‑Fi 芯片**（无额外硬件）。  
- **评估**：在 5 种真实场景、累计 95 小时的 CSI 数据上，**误判率 < 4%**，即使在 **空屋、相邻房间** 中亦保持高准确率，并能够 **实时** 检测。  
- **安全性**：对 **中继攻击、信道操控** 等常见攻击表现出强鲁棒性。  

---

### 8. 隐私共享出行平台 TRACE 的密码学破坏  
**论文**：*Cryptanalysis of the Privacy‑Preserving Ride‑Hailing Service TRACE*  
- **系统**：TRACE 采用 **位置遮蔽 + 区域划分**，实现 **服务提供商** 在不获取精确坐标的情况下完成 **乘客‑车辆匹配**。  
- **攻击要点**  
  1. **空间划分泄露**：通过分析 **相同随机数** 在不同消息中的重复使用，构造 **线性方程组**，在 **分钟级** 内恢复服务商维护的 **四分象限划分**。  
  2. **精确位置恢复**：服务提供商（RS）可利用相同机制在 **秒级** 内从 **遮蔽值** 逆算出乘客或车辆的 **真实坐标**。  
- **实验**：在推荐的安全参数下，普通笔记本电脑即可在 **<1 s** 完成位置恢复，**<1 min** 完成空间划分泄露。  
- **结论**：TRACE 的“honest‑but‑curious”安全模型 **不成立**，对行业隐私保护方案提出警示。

---

### 9. 卫星网络计算卸载的安全感知强化 – 基于 DDPG 的 RL  
**论文**：*Reinforcement Learning for Security‑Aware Computation Offloading in Satellite Networks*  
- **场景**：**NewSpace** 卫星提供 **边缘计算** 能力，但计算资源昂贵，任务需 **卸载** 至地面站或其他卫星。  
- **安全挑战**：卸载过程改变
