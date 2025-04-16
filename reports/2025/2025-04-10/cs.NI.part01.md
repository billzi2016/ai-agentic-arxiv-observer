# 2025-04-10 · cs.NI · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑10  cs.NI（网络与互联网）每日研究动态报告**  
**共 6 篇论文**（完整标题与摘要已在原始材料中给出，以下内容全部严格依据摘要撰写，未出现的细节一概不写）

---

## Ⅰ. 本日热点方向概览  

| 热点方向 | 涉及论文 | 关键技术关键词 | 关注的核心问题 |
|---|---|---|---|
| **语义通信 (Semantic Communication) 在 6G 中的落地** | ① LLM‑Enabled Data Transmission in End‑to‑End Semantic Communication  <br>③ A Hybrid Semantic RAN Protocol Stack Design for 6G System and Its Implementation | Knowledge Graph (KG)、Large Language Model (LLM)、BERT、Hybrid SC‑RAN、OFDM、Downlink Control Information (DCI) | 如何在保持“意义”不变的前提下压缩传输数据、如何在 6G 网络中兼容传统比特‑级传输与语义级传输 |
| **空天地一体化网络的服务编排** | ② Deep Learning Based Service Composition in Integrated Aerial‑Terrestrial Networks | Aerial Base Station (ABS)、Deep Reinforcement Learning (DRL)、预测‑+‑图匹配的服务编排 | 在 ABS 轨迹不确定、用户迁移频繁的环境下，实现低时延、成本‑最优的服务部署 |
| **边缘量子计算 + 强化学习的任务卸载** | ④ Hybrid Reinforcement Learning‑based Sustainable Multi‑User Computation Offloading for Mobile Edge‑Quantum Computing | Mobile Edge‑Quantum Computing (MEQC)、Hybrid discrete‑continuous multi‑agent RL、能耗‑时延联合优化 | 传统边缘计算只能处理经典任务，量子资源加入后如何合理分配、如何在长期运行中保持能耗与时延的可持续性 |
| **大模型 (LLM) 在网络运维的落地** | ⑤ Cellular‑X: An LLM‑empowered Cellular Agent for Efficient Base Station Operations | 多模态 LLM、Retrieval‑Augmented Generation (RAG)、USRP X310、语音交互 | 将 LLM 技术直接用于基站配置、故障排查，提高现场工程师的工作效率 |
| **NeRF 与无线信道建模的结合** | ⑥ NeRF‑APT: A New NeRF Framework for Wireless Channel Prediction | Neural Radiance Fields (NeRF)、Encoder‑Decoder、Attention‑enhanced skip connections | 传统 MLP‑式 NeRF 难以捕捉复杂的无线传播特性，如何借助更强的特征提取结构提升信道预测精度 |

> **总体趋势**：2025 年的网络与互联网研究正强势向“三大融合”迈进——**语义层 + 大模型 + 量子/空间资源**。传统的比特‑级、单一硬件架构正被“意义‑驱动的智能化”所取代。  

---

## II. 代表性工作详细评述  

### 1️⃣ 语义通信：从概念验证到协议栈实现  

#### 共同点  
- **目标统一**：在 AR/VR、工业控制等对**时延与语义完整性**要求极高的场景下，压缩比特量的同时保证信息意义不失。  
- **核心技术链**：均使用 **大语言模型（LLM）** 进行语义编码/解码；在发送端引入 **知识图谱（KG）** 或 **知识提取**，在接收端配合 **BERT** 进行语义相似度提升。  

#### ① LLM‑Enabled Data Transmission in End‑to‑End Semantic Communication  
- **方法概览**：  
  1. **KG 提取**：发送端先用 Knowledge Graph 抽取句子中的关键实体和关系。  
  2. **LLM 编码**：对抽取的图结构进行 LLM（具体模型未指明）编码，得到紧凑的语义向量。  
  3. **接收端 LLM 解码 + BERT 精炼**：另一 LLM 负责恢复文本，随后使用 BERT（双向编码器）进一步润色，提升语义相似度。  
- **实验结果**：  
  - **数据压缩**：相较于原始文本，传输体积下降 **30 %**（主要归功于 KG‑based 压缩）。  
  - **语义相似度**：使用某种未说明的相似度度量，得到 **84 %**，显著高于 DeepSC（63 %）。  
- **应用场景**：针对 **文本** 信息的端到端语义通信，适用于 **AR/VR 文字交互、远程协作系统**。  

#### ③ A Hybrid Semantic RAN Protocol Stack Design for 6G System and Its Implementation  
- **方法概览**：  
  - **Hybrid SC‑RAN**：在传统 **OFDM** 物理层之上，设计 **兼容语义/非语义** 的协议栈（HSC‑RAN）。  
  - **DCI 扩展**：提出一种新的 **Downlink Control Information (DCI)** 格式，能够在同一时隙内携带 **SC 包**（用于实时视频）和 **非 SC 包**（用于文本）。  
  - **Demo 实现**：以 **PDSCH**（Physical Downlink Shared Channel）为例，演示了 **同时传输** 语义信息与比特信息的完整链路。  
- **实验结果**：  
  - **重建质量**：在接收端实现 **高保真** 的视频（SC）和 **准确文本**（非 SC），兼容性与过渡平滑性得到验证。  
- **创新点**：首次从 **协议层面**（而非仅模型层）提供 **语义与传统通信共存** 的完整方案，为 6G 商用化奠定系统级基础。  

#### 小结（两篇的差异与亮点）  
| 维度 | ① KG‑LLM 方案 | ③ HSC‑RAN 方案 |
|---|---|---|
| **关注对象** | 纯文本语义压缩 | 同时支持 **视频**（语义）+ **文本**（比特） |
| **技术切入点** | 知识图谱 + LLM 编码 → BERT 精炼 | 协议栈层面的 **DCI** 扩展 + OFDM 兼容 |
| **实现层级** | **模型层**（端到端） | **系统层**（PHY‑MAC‑DCI） |
| **实验验证** | 与 DeepSC 对比的相似度与压缩率 | 实际硬件（PDSCH）Demo，展示共存能力 |

> **技术趋势解读**：从**模型层**的语义压缩到**协议层**的共存标准，语义通信正从“概念验证”快速迈向 **5G/6G 标准化**。KG 与 LLM 的组合提供了可解释的语义抽取路径，而协议栈的 DCI 设计则为运营商部署提供了 **向后兼容** 的抓手。

---

### 2️⃣ 空天地一体化网络的智能服务编排  

#### ② Deep Learning Based Service Composition in Integrated Aerial‑Terrestrial Networks  
- **问题背景**：随着 **IoT 大规模接入** 与 **AR/VR 高带宽需求**，单纯依赖地面基站难以满足 **覆盖、时延、算力** 三重约束。  
- **系统模型**：  
  - **ABS（Aerial Base Station）** 组成空中层，提供可移动的覆盖与算力。  
  - **服务函数（SF）** 的 **放置** 与 **编排** 被抽象为 **优化问题**。  
  - **网络动态性**：ABS 轨迹未知、用户迁移导致的 **服务请求路径多变**。  
- **核心方法**：  
  1. **预测子模块**：采用 **Deep Reinforcement Learning (DRL)** 预测 **ABS 位置** 与 **服务请求的时空分布**。  
  2. **启发式同构图匹配**：在预测得到的候选位置上，使用 **graph isomorphism matching**（图同构匹配）实现 **低时延、成本最优** 的服务函数映射。  
- **实验表现**：  
  - **准确率提升**：ABS 位置预测的准确率显著高于传统基线（具体数值未给出）。  
  - **成本与可扩展性**：在多种网络负载下，成本（如能源、频谱）降低，系统 **可扩展性** 与 **响应速度** 均优于现有方案。  
- **实际意义**：为 **灾区、偏远地区** 甚至 **城市空中平台**（如无人机、飞艇）提供了 **即插即用** 的服务编排框架，直接面向 **Edge‑Cloud** 跨域协同。

> **趋势提示**：**预测‑驱动 + 图匹配** 的组合正在成为 **空天地协同** 中的核心编排思路。未来可能进一步融合 **多模态感知**（视觉、雷达）与 **大模型**，提升对 ABS 轨迹的实时感知与预测精度。

---

### 3️⃣ 边缘量子计算 + 多智能体强化学习的任务卸载  

#### ④ Hybrid Reinforcement Learning‑based Sustainable Multi‑User Computation Offloading for Mobile Edge‑Quantum Computing  
- **创新概念**：提出 **MEQC（Mobile Edge‑Quantum Computing）**——在接近终端的边缘服务器上同时部署 **经典 CPU** 与 **量子处理单元 (QPU)**，实现 **经典‑量子协同计算**。  
- **系统架构**：  
  - 移动终端可将 **经典任务** 与 **量子任务** 分别或混合卸载至边缘服务器。  
  - 服务器内部拥有 **双核**（经典+量子）计算资源。  
- **问题建模**：  
  - **目标**：在 **时延** 与 **能耗** 两个维度上最小化 **系统成本**。  
  - **变量**：任务的 **卸载决定**、**量子/经典算力分配**、**任务划分比例**。  
- **求解方案**：  
  - **Hybrid discrete‑continuous multi‑agent RL**：每个用户视作一个智能体，离散决策（是否卸载）与连续决策（算力份额）共同学习。  
  - 通过 **长期奖励** 引导系统在 **可持续**（energy‑aware）与 **时延敏感** 两方面取得平衡。  
- **实验结果**：  
  - 与已存在的基线方案（未说明具体）相比，**系统成本** **降低约 30 %**。  
  - 展示了 **多用户** 场景下的 **鲁棒性** 与 **收敛速度**。  
- **潜在应用**：适用于 **大规模多模态数据处理**（如视频 + 量子加密）、**网络安全**（量子密钥分发）以及 **工业 IoT** 中对 **高算力** 与 **低时延** 双重需求的场景。

> **趋势洞察**：量子计算从 **云端实验室** 正快速下沉至 **边缘**，与此同时 **强化学习** 成为 **跨层次资源调度** 的主要工具。未来的 **边缘平台** 可能演化为 **“经典‑量子双核”**，并通过 **多智能体协作** 实时调整资源分配。

---

### 4️⃣ LLM 在移动通信运维的直接落地  

#### ⑤ Cellular‑X: An LLM‑empowered Cellular Agent for Efficient Base Station Operations  
- **产品化目标**：将 **大语言模型** 嵌入基站运维流程，帮助现场工程师**快速定位、配置、故障排除**。  
- **关键技术**：  
  - **多模态 LLM**：能够同时处理 **文本、图片、语音**（如现场拍摄的设备照片、语音指令）。  
  - **Retrieval‑Augmented Generation (RAG)**：在生成配置指令前先检索内部技术文档、标准规范，确保答案的**准确性与时效性**。  
  - **迭代自纠**：模型在生成后会自行检查并在必要时请求补充信息，实现 **闭环校正**。  
- **系统功能**：  
  1. **自动化定制化基站设置**（如功率、天线倾角）。  
  2. **文档检索式问答**（工程手册、维护日志）。  
  3. **语音控制的配置报告** 与**即时修订**（适用于手套或噪声环境下的现场操作）。  
- **实现平台**：基于 **USRP X310** 硬件测试平台，提供 **Demo 视频** 与 **GitHub** 开源实现（链接已给出）。  
- **价值评估**：通过**大幅降低**查询与配置时间，从而提升现场工作效率，尤其在 **5G/6G 基站大规模部署** 的前期调试阶段具有明显优势。

> **行业意义**：LLM 正从 **文本生成** 向 **网络运维的实战助理** 迁移，未来可能扩展至 **网络自组织**、**故障自愈** 与 **策略制定** 的更高层次任务。

---

### 5️⃣ NeRF 与无线信道预测的深度融合  

#### ⑥ NeRF‑APT: A New NeRF Framework for Wireless Channel Prediction  
- **背景**：传统 **NeRF（Neural Radiance Fields）** 已在图像、三维重建中表现出色，但其内部 **MLP** 容量不足以模拟 **多径、衍射、散射** 等复杂无线传播现象。  
- **架构创新**：  
  - **Encoder‑Decoder** 结构：Encoder 捕获环境的局部特征，Decoder 负责重建 **信道响应**。  
  - **Attention‑enhanced Skip Connections**：在 Encoder 与 Decoder 之间的跨层跳连中加入 **注意力机制**，显著提升跨层信息的关联度，使模型能够更好地捕捉空间‑频率耦合特征。  
- **实验设置**：在 **真实测量数据集** 与 **合成仿真数据集** 上进行广泛对比。  
- **结果**：在所有评测指标上 **优于** 现有最先进（SOTA）方法，具体提升幅度未给出，但已通过 **大量实验** 证实其 **通用性** 与 **鲁棒性**。  
- **应用场景**：  
  - **精准信道建模**：对新基站站点、室内外混合环境的信道进行快速、低成本的预测。  
  - **网络规划**：在 **6G 频段**（如 THz）下，提供更精细的路径损耗与多径分布估计。  

> **技术展望**：NeRF 与 **注意力机制** 的结合打开了 **“视觉‑无线”** 跨模态建模的新局面，未来可能与 **场景感知的数字孪生**、**AR‑assisted 网络部署** 深度融合。

---

## III. 综合趋势与未来展望  

1. **“大模型驱动的语义网络”** 正在从 **单纯的压缩**（KG‑LLM）走向 **协议层级的兼容**（HSC‑RAN），意味着 **6G 标准制定** 中将出现 **语义控制信息（DCI‑Semantic）** 章节。  
2. **空天地协同** 与 **预测‑编排框架**（DRL + 图匹配）表明 **资源调度** 正向 **高度预测化、图结构化** 演进，特别适用于
