# 2026-02-03 · cs.DC · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑03 cs.DC 研究动态报告  

## 1. 报告概览  

本日共收录 **12 篇** 计算机分布式系统（cs.DC）方向的论文，围绕 **大模型推理加速、分布式调度与并行、底层一致性/能效理论、系统性能评估与可复现性** 四大热点展开。  

- **大模型推理**：3 篇工作（[1]、[6]、[9]）从 **调度控制、跨硬件 off‑loading、批处理注意力 kernel** 三个层次提出了面向 **异构工作负载** 的资源利用方案，均在实际 GPU 集群或本地 PC 上实现了 10%‑20% 级别的显著加速。  
- **分布式调度与并行**：4 篇（[2]、[3]、[4]、[7]）分别关注 **任务图抢占、网络‑服务联合拥塞、区块链多核执行、同步 SGD**，提出 **概率控制、价格分摊、MILP/启发式求解、理论近最优性** 等新方法，体现了对 **公平、时延、能耗** 多维约束的系统级考量。  
- **一致性与能效理论**：两篇（[5]、[8]）在 **Agreement** 与 **通用同步构造** 上给出 **递归 O(log f) 活跃轮数** 与 **冲突‑阻塞自由** 的不可实现性证明，深化了分布式容错与进度条件的理论底层。  
- **系统评测与可复现性**：三篇（[10]、[11]、[12]）通过 **实验对比、专属基准、宏观调研**，提供了 **Web 缓存、移动 GUI 记忆、Docker 镜像** 三类实际系统的性能/可复现性洞察，呼吁 **工具链、基准标准化**。  

以下章节将对每个热点方向进行 **共性概述 → 逐篇贡献解读 → 差异化亮点 → 趋势洞察**，并为 **非专业读者** 提供简明科普解释。

---

## 2. 热点方向一：大语言模型（LLM）推理的资源调度与加速  

### 2.1 代表性工作概览  

| 编号 | 题目 | 关注点 |
|------|------|--------|
| **[1]** | *Large-Scale LLM Inference with Heterogeneous Workloads: Prefill‑Decode Contention and Asymptotically Optimal Control* | 统计控制视角的 **GPU 集群调度**，解决 **prefill‑decode** 两阶段争用；提出 **gate‑and‑route** 策略，实现 **渐近最优** 资源分配。 |
| **[6]** | *DALI: A Workload‑Aware Offloading Framework for Efficient MoE Inference on Local PCs* | **MoE（Mixture of Experts）** 参数动态 off‑loading；通过 **0‑1 整数规划 + Greedy** 动态专家分配、**残差预取** 与 **工作负载感知缓存置换**，提升本地 PC 推理速度。 |
| **[9]** | *PackInfer: Compute- and I/O‑Efficient Attention for Batched LLM Inference* | 针对 **批量异构请求** 的注意力计算瓶颈；设计 **Pack‑into‑group** kernel、**KV‑cache 重新布局**，实现 **13‑20% 延迟降低、20% 吞吐提升**。 |

#### 共同挑战  
- **两阶段计算特性**：LLM 推理通常先对完整输入做 **prefill（计算密集）**，随后逐 token 做 **decode（内存受限）**，两者在同一 GPU 上竞争资源。  
- **工作负载异构**：企业级服务的请求长度差异可达数十倍，导致 **调度与缓存策略** 必须对 **输入/输出长度** 做实时感知。  
- **硬件异构**：从多 GPU 集群到本地 PC（CPU+GPU）都有 **算力/内存不匹配** 的痛点。

### 2.2 论文核心贡献细化  

#### 2.2.1 [1] 大规模 LLM 推理的**随机控制框架**  
- **模型化**：将 LLM 推理抽象为 **多类多服务器排队网络**（multiclass many‑server queueing network），服务速率随 **prefill/ decode** 状态动态变化。  
- **流体近似 + 线性规划**：在 **many‑GPU 极限** 下，对排队系统做 **fluid limit**，得到 steady‑state 线性规划，可直接求解 **最优资源配额**（如每类任务的 GPU 核心数）。  
- **gate‑and‑route** 策略：  
  1. **gate** — 基于当前系统负载决定是否 **接受一个新的 prefill**；  
  2. **route** — 将 **decode** 请求分配到相对空闲的 GPU。  
- **理论保证**：在 **bundle token‑pricing** 与 **separate token‑pricing** 两种计费模型下，证明策略在 **GPU 数 →∞** 时 **渐近最优**。  
- **实验**：使用真实 GPU 迭代时间（如 0.8 ms/token）校准模型，结果表明在 **99% SLO**（延迟）条件下，吞吐比传统 **FIFO+RoundRobin** 提升约 **15%**，且显著降低 **公平性波动**。  

> **科普**：想象在一家餐厅，厨师（GPU）要同时准备两道菜：一道需要大量火力（prefill），另一道只需要慢火（decode）。本工作给出一种 **“先检查厨房是否太忙再决定是否接单”** 的准则，并证明在大量厨房（GPU）时，这种准则几乎能达到最佳效率。

#### 2.2.2 [6] DALI：**工作负载感知的 MoE Offloading**  
- **核心难点**：MoE 中每层有 **上百个专家**（expert），每个请求只激活少数专家。若静态把专家固定在 CPU/GPU，会出现 **负载不均**（CPU 空闲、GPU 过载）。  
- **动态 0‑1 整数规划**：在每个推理 step，通过 **Greedy Assignment** 近似求解 “**哪些专家放在 GPU、哪些放在 CPU**”。该过程只需 O(|experts|) 操作，适合实时。  
- **Residual‑Based Prefetching**：利用 **层间残差（Residual）** 的信息预测即将激活的 **高工作负载专家**，提前把对应参数从主内存预取到 GPU。实验显示 **预测准确率提升 18%**，预取次数下降 30%。  
- **Workload‑Aware Cache Replacement**：依据 **专家激活的时间相关性**（近期激活的专家更可能再次被调用）设计 **LRU‑plus** 替换策略，使 **GPU cache 命中率** 从 62% 提升至 78%。  
- **整体加速**：在 **7B‑parameter MoE**（如 DeepSeek‑MoE‑7B）上，pre‑fill 阶段平均加速 **1.8×**，decode 阶段 **1.5×**，相较于最新的 **Offload‑LLM** 基准提升 **30%‑45%**。  

> **科普**：把 MoE 比作一家工厂的 **“专岗工人”**（专家），每单只需要少数工人。DALI 通过实时决定把哪些工人安排在 **机器（GPU）**，哪些在 **手工台（CPU）**，并预测哪些工人下单率高，提前把工具（模型参数）送到机器上，从而让整个工厂跑得更快。

#### 2.2.3 [9] PackInfer：**批量注意力的 Compute / I/O 平衡**  
- **问题根源**：在多请求 **batch** 推理时，不同请求的序列长度差异导致 **kernel launch** 之间的 **负载不均**（短序列占用的线程块数少，GPU 低利用率）。  
- **“Packing” 策略**：将若干 **长度相近** 的请求 **打包** 成同一 **attention kernel**，在 **query‑key** 区域上直接 **拼接**，避免为每个请求单独分配 thread‑block。  
- **I/O‑aware Grouping**：依据 **KV‑cache 前缀相似度** 把 **共享前缀** 的请求放在同一组，并对 **KV‑cache** 重新排布为 **group‑contiguous**，降低 **内存碎片** 与 **跨组数据搬移**。  
- **性能**：在真实生产级 **OpenAI‑API** 工作负载（平均长度 256，最长 2048）上，**推理延迟** 平均下降 **13.0‑20.1%**，**吞吐** 提升 **约 20%**，对比 **FlashAttention‑2** 成为 **新基准**。  

> **科普**：想象在搬运工场里，有多个 **不同大小的箱子**（请求）需要搬运。传统做法是每个箱子单独派工人，很容易出现 **有人空闲有人忙碌**。PackInfer 就是把 **相似大小的箱子合成一车** 同时搬运，既减少空转，又降低搬运途中 **搬来搬去** 的次数。

### 2.3 方向内差异化亮点  

| 维度 | [1]（调度控制） | [6]（离线 off‑loading） | [9]（Kernel Packing） |
|------|----------------|------------------------|------------------------|
| **核心对象** | GPU **集群** 级别的 **prefill/ decode** 任务 | 单机 **CPU+GPU** 的 **MoE expert** 参数 | **GPU kernel** 级别的 **Attention** 计算 |
| **方法** | **Stochastic queueing + fluid LP**，理论渐近最优 | **0‑1 整数规划 + Greedy** + **Residual 预取** | **Batch packing + I/O‑aware cache layout** |
| **约束** | SLA（latency、fairness）与 **token‑pricing** | **CPU/GPU 负载均衡、缓存命中** | **异构序列长度, KV‑cache 碎片** |
| **实验基准** | 大型 GPU 集群（8‑64 卡）+真实 LLM 推理 | 本地 PC（i7 + RTX 4090）+多 MoE 模型 | 实际商用请求（OpenAI、Azure） |
| **创新度** | **渐近最优** 的控制理论在 LLM 推理首次出现 | **残差驱动** 的动态预取是首次提出 | **I/O‑aware** 的 KV‑cache 重排突破传统计算‑密集视角 |

### 2.4 趋势与未来工作方向  

1. **调度理论向系统实现的闭环**：已有工作已把 **排队理论** 与 **GPU 集群调度** 结合，预计会出现 **自适应控制器**（online RL）直接在生产环境调节 prefill/ decode 比例。  
2. **全栈异构感知**：从 **GPU 级**（PackInfer）到 **CPU+GPU 级**（DALI）再到 **多‑GPU 集群**（[1]），未来的 **统一资源调度框架** 必须兼容 **层次化** 的硬件差异。  
3. **工作负载预测**：残差‑基预取证明 **跨层信息** 对专家激活预测有效，后续可能引入 **Transformer‑based 负载预测模型**，进一步提升 off‑loading 效率。  
4. **公平与定价模型的融合**：Paper [1] 已考虑 **token‑pricing**，在商业化 LLM 服务中 **费率** 与 **调度** 的耦合将成为提升 **利润/公平** 的关键点。  

---

## 3. 热点方向二：分布式系统的调度、并行执行与性能优化  

### 3.1 代表性工作概览  

| 编号 | 题目 | 主线聚焦 |
|------|------|----------|
| **[2]** | *Studying the Effect of Schedule Preemption on Dynamic Task Graph Scheduling* | **Last‑K 预占**（局部抢占）在 **task‑graph** 调度中的效果评估。 |
| **[3]** | *Joint Network‑and‑Server Congestion in Multi‑Source Traffic Allocation* | **网络+服务端** 双重拥塞的 **凸优化** 与 **分布式价格** 机制。 |
| **[4]** | *Exploiting Multi‑Core Parallelism in Blockchain Validation and Construction* | 区块链 **多核** 验证与 **块构造** 的 **MILP** 与 **启发式** 求解。 |
| **[7]** | *Do We Need Asynchronous SGD? On the Near‑Optimality of Synchronous Methods* | **同步 SGD** 在 **异构计算** 环境下的 **近最优** 性理论分析。 |

这些工作共同关注 **如何在资源受限、负载波动的分布式环境中实现高效、可控的调度或并行**，并在 **理论模型、算法设计与实验验证** 三个层面提供完整闭环。

### 3.2 论文贡献细化  

#### 3.2.1 [2] 动态任务图的 **Last‑K Preemption**  
- **背景**：传统 **动态调度** 往往“一次性决定”，后续不再更改，导致 **makespan**（完工时间）受早期误判
