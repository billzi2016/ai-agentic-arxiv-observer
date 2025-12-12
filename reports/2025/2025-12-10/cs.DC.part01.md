# 2025-12-10 · cs.DC · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑10 cs.DC 研究动态报告  

## 一、总体概览  

本日共收录 **12 篇** 计算与数据中心（Distributed Computing）方向的论文，围绕 **大模型服务化、隐私‑边缘协同、分布式检索与缓存、系统可靠性与调度** 四大热点展开。  
- **大模型推理**：包括 Mixture‑of‑Experts (MoE) 的专家并行调度、跨模型预热、分布式推测解码以及移动端 RAG 的层次缓存。  
- **隐私‑边缘协同**：提出了针对 Vision Transformer（ViT）的层次化离线分片、以及面向 Web3.0 的去中心化协同缓存框架。  
- **大规模检索与模拟**：从磁盘‑ANN 系统、向量检索的全局图、到千卡 GPU 级别的脉冲神经网络构建，均展示了 **“规模‑可伸缩‑低延迟”** 的技术路线。  
- **系统可靠性与调度**：从 **Straggler‑Tolerant 训练系统**、**可恢复无锁锁**、到 **多目标云调度**（Pareto‑based Hybrid Whale‑Seagull），体现了对 **资源效率、容错与公平性** 的持续关注。  

以下分别对每篇论文的核心贡献、技术要点、实验验证以及意义进行细致梳理，并在每个主题下归纳共性与差异。  

---

## 二、热点专题详解  

### 1. 大模型推理与服务化  

| 论文 | 关键技术 | 解决的痛点 | 实验平台 | 主要结果 |
|------|----------|------------|----------|----------|
| **[1] Efficient MoE Serving in the Memory‑Bound Regime: Balance Activated Experts, Not Tokens** | **METRO**（Minimum Expert Token ROuting）<br>‑ 新型 token‑routing 算法 <br>‑ 全局 Top‑k allGather 替代 allToAll | 传统 EP 只平衡每 GPU 处理的 token 数，导致 **激活专家数量激增**，在 decode 阶段出现内存瓶颈。 | vLLM 上 8×A100，专有模拟器（8‑16×B200） | Decode 延迟下降 **11‑22%**，吞吐提升 **3‑21%**；在固定 SLO 下，吞吐最高 **4.11×** 于 EPLB。 |
| **[4] WarmServe: Enabling One‑for‑Many GPU Prewarming for Multi‑LLM Serving** | **一对多预热**机制 <br>‑ 预测工作负载 <br>‑ 模型放置 + KV‑cache 预留 <br>‑ 高效张量切换 | 多模型共享 GPU 时 **TTFT**（首 token 延迟）严重受限，缺乏对未来请求峰值的感知。 | 真实 LLM 负载（多租户） | Tail TTFT 缩短 **最高 50.8×**，吞吐提升 **2.5×** 于最先进的 GPU‑sharing 系统。 |
| **[11] GoodSpeed: Optimizing Fair Goodput with Adaptive Speculative Decoding in Distributed Edge Inference** | **GOODSPEED** 框架 <br>‑ 中央验证服务器 + 多异构 draft server <br>‑ 梯度调度实现 **对数效用** 最大化 <br>‑ 流体样本路径理论保证收敛 | 传统推测解码在多服务器协同时 **goodput** 与 **公平性** 难兼顾。 | 分布式边缘推理实验（多 draft + 大模型） | 在动态负载下实现 **近最优 goodput**，并提供 **公平性上界** 的理论保证。 |
| **[12] PerCache: Predictive Hierarchical Cache for RAG Applications on Mobile Devices** | **层次化预测缓存** <br>‑ 查询‑QKV 多层匹配 <br>‑ 未来查询预测填充 <br>‑ 动态配置适配系统负载 | 移动端 RAG 受限于 **长 Prompt 与算力**，现有云端 KV‑cache 复用方案在移动场景失效。 | 商品手机（CPU/GPU）+ 移动 LLM 引擎 | 延迟降低 **34.4%**（相较最佳基线），在资源波动下保持最优性能。 |

#### 共同趋势  

1. **从“token‑层面”向“专家/模型层面”平衡迁移**：METRO 通过平衡激活专家数，直接降低 memory pressure；WarmServe 通过预加载整个模型权重解决 TTFT；两者的核心思想都是 **在资源受限的记忆/带宽瓶颈下，提前“准备”关键计算单元**。  
2. **工作负载预测成为系统调度的关键**：WarmServe、GoodSpeed 与 PerCache 均显式使用 **负载/查询预测**（时间序列或机器学习）来决定资源预留或缓存填充策略，突破了传统的被动调度。  
3. **公平性/效用函数的引入**：GoodSpeed 将 **对数效用最大化** 作为调度目标，体现了面向多租户环境的公平性考量，这在以往只关注整体吞吐的 LLM 服务工作中尚属首次。  
4. **跨层协同**：PerCache 的层次缓存把 **查询相似性**、**QKV reuse** 与 **预测填充** 紧密耦合，展示了 **“缓存‑推理‑调度”** 三位一体的端侧优化思路。

#### 与传统方案的差异  

- **METRO** 与传统 EP（如 EPLB）唯一的区别在于 **“平衡激活专家数”** 而非 token 数；此举在 decode 期 **显著降低显存占用**，实现了 **内存‑受限** 场景的性能提升。  
- **WarmServe** 的 **KV‑cache 预留** 与 **张量切换** 直接避免了在模型切换时的显存碎片化，区别于仅通过 **autoscaling** 动态启动实例的方案。  
- **GoodSpeed** 将 **goodput**（有效接受 token 速率）抽象为 **公平效用函数**，并提供 **理论收敛保证**，这在此前的 **speculative decoding** 研究中极少出现。  
- **PerCache** 的 **预测式层次缓存** 兼顾 **查询相似度** 与 **QKV 复用**，显著优于单纯的 KV‑cache 或语义缓存，且专为 **移动端资源受限** 设计。

---

### 2. 隐私‑边缘协同与去中心化缓存  

| 论文 | 关键技术 | 目标场景 | 实验要点 | 成果 |
|------|----------|----------|----------|------|
| **[2] A Distributed Framework for Privacy‑Enhanced Vision Transformers on the Edge** | **层次化分片 Offloading** <br>‑ Edge orchestrator（手机 / Jetson）<br>‑ 多独立云服务器分担子图 <br>‑ 最终合并仅在本地完成 | 需要 **保护图像内容** 的 ViT 推理（如 Segment Anything Model） | 在 SAM 上对分片比例、网络带宽进行对比 | **分割精度几乎不降**，但 **内容重建风险显著降低**，实现了 **隐私‑可扩展** 的边‑云协同。 |
| **[10] TDC‑Cache: A Trustworthy Decentralized Cooperative Caching Framework for Web3.0** | **两层架构**：Decentralized Oracle Network (DON) + Deep RL‑based Decentralized Caching (DRL‑DC) <br>‑ PoCL（Proof of Cooperative Learning）共识 | Web3.0 去中心化存储的 **缓存冗余、数据不一致** 问题 | 与现有去中心化缓存对比（延迟、命中率、共识成功率） | 平均访问延迟 **降低 20%**，命中率提升 **最高 18%**，共识成功率提升 **10%**。 |

#### 共同趋势  

- **“数据分片/缓存分布 + 本地可信汇聚”** 成为 **隐私保护** 与 **去中心化** 的核心模式。  
- 两篇工作都强调 **不让单一外部节点拥有完整数据**：在视觉任务中通过 **图像块分片**，在 Web3.0 中通过 **分布式 Oracle** 进行协同缓存决策。  
- **智能决策层**（边缘调度器、DRL‑DC）均采用 **学习/预测** 手段来动态优化资源分配，突出 **自适应** 与 **鲁棒** 的设计理念。

#### 与以往方案的区别  

- 传统云端 ViT 推理只把整幅图像上传，**完全暴露原始像素**；[2] 通过 **“无单点完整图像”** 的分片机制，实现了 **从根本上降低 reconstruction 风险**。  
- 现有去中心化缓存（如 IPFS‑Cache）多基于 **静态规则**，缺乏对 **网络拓扑/请求动态** 的适应性；TDC‑Cache 引入 **深度强化学习 + PoCL 共识**，实现 **在线自适应缓存策略** 并提供 **可信性证明**。

---

### 3. 大规模检索、模拟与硬件协同  

| 论文 | 核心创新 | 规模/目标 | 实验平台 | 关键指标 |
|------|----------|-----------|----------|----------|
| **[3] Passing the Baton: High Throughput Distributed Disk‑Based Vector Search with BatANN** | **全局单图 + 跨机状态转移**（把查询完整状态转给远端继续搜索）<br>‑ 近线性吞吐扩展 | 1 B 向量、Recall 0.95 | 10 台服务器（标准 TCP） | 吞吐提升 **1.44‑2.09×** 于 DistributedANN，延迟 ≤ **3 ms**。 |
| **[5] Scalable Construction of Spiking Neural Networks using up to thousands of GPUs** | **MPI‑驱动的本地连通性构建** + 点对点/集合通信两套方案 | 大规模皮层模型（10⁹ 神经元规模） | 多 GPU 集群（千卡） | 展示 **线性/准线性** 扩展，验证了 **点对点** 与 **集合通信** 两种模式的性能边界。 |
| **[7] SynthPix: A lightspeed PIV image generator** | **JAX 实现的流式 PIV 合成**，支持 **GPU/TPU 并行**，参数化的 **噪声/模糊/光照** 控制 | 实时生成 PIV 图像对用于训练/基准 | 多加速器（GPU/TPU） | 生成速率足以 **在线喂入学习管线**，显著降低 I/O 与存储开销。 |

#### 共同趋势  

1. **“全局视图 + 局部执行转移”**：BatANN 把查询状态迁移到存储位置，避免了频繁的跨节点网络往返；同理，SynthPix 通过 **流式生成** 把大量离线数据搬移成本转化为 **计算成本**，两者都在 **降低网络 I/O** 上做文章。  
2. **面向 **“磁盘‑ANN”** 与 **“千卡‑SNN”** 的 **大规模并行**：在数据规模逼近 **十亿级**甚至 **十亿神经元** 时，传统单机内存方案失效，论文展示了 **MPI / GPU‑direct** 的可行路径。  
3. **硬件亲和性**：BatANN 利用 **标准 TCP** 与 **GPU 加速** 实现低延迟；SynthPix 直接利用 **JAX XLA** 优化，说明 **软硬件协同** 已成为高吞吐系统设计的必备要素。

#### 与传统方法的差异  

- 传统磁盘‑ANN 系统（如 Faiss IVF‑PQ）依赖 **多轮类似搜索 → 高网络开销**，BatANN 通过 **“状态托管”** 的方式实现 **本地化搜索**，从而在 **吞吐** 与 **延迟** 两端显著领先。  
- 早期 SNN 构建往往在 **单机内存** 中完成，难以扩展到 **十亿神经元**；本文通过 **MPI 分布式拓扑构建** 与 **点对点/集合通信** 双模式，提供了 **从 GPU 集群到未来 exascale** 的平滑迁移路线。  
- SynthPix 相比传统离线 PIV 数据集生成（如 MATLAB / OpenFOAM），摆脱了 **磁盘 I/O 瓶颈**，实现 **“生成即消费”**，极大提升了数据密集型学习的迭代速度。

---

### 4. 系统可靠性、容错与多目标调度  

| 论文 | 方法/框架 | 关注点 | 实验环境 | 关键收益 |
|------|------------|--------|----------|----------|
| **[8] Straggler Tolerant and Resilient DL Training on Homogeneous GPUs** | **STAR**：动态同步模式选择（分组）+ 资源分配防止 CPU/BW 过载 | 同步 SGD 的 **Straggler** 与 **ASGD 资源浪费** | AWS（PS 与 All‑reduce） | TTA 降低 **48‑84% (PS)**、**51‑70% (All‑reduce)**，保持收敛精度。 |
| **[9] Recoverable Lock‑Free Locks** | **可恢复无锁锁** 转换框架（对已有锁实现自动生成） | **锁的阻塞** 与 **崩溃恢复** | 代码层面验证（正确性证明） | 首个实现 **锁‑自由 + 可恢复** 的转换，支持 **嵌套锁**，不牺牲原有语义。 |
| **[6] PHWSOA: A Pareto‑based Hybrid Whale‑Seagull Scheduling for Multi‑Objective Tasks in Cloud Computing** | **PHWSOA**：WOA + SOA 混合 + Pareto 主导 + Halton 初始化 + 并行加速 | 只优化单一指标的调度器 | CloudSim（NASA‑iPSC、HPC2N 工作负载） | **Makespan ↓ 72.1%**、**负载均衡 ↑ 36.8%**、**成本 ↓ 23.5%**，显著优于 GA、WOA 等基线。 |

#### 共同趋势  

- **自适应调度** 成为提升系统容错与资源利用的关键手段：STAR 通过 **运行时同步模式切换**，PHWSOA 通过 **Pareto 导向的多目标进化**，两者均在 **预测/监控** 基础上动态调整。  
- **恢复能力** 与 **无锁化** 正在向 **更细粒度** 迁移：Recoverable Lock‑Free Locks 将 **传统阻塞锁** 转换为 **可恢复的无锁实现**，为分布式共享内存提供了 **更高的容错层次**。  
- **实验验证从模拟到真实云**：PHWSOA 在 CloudSim 中使用真实工作负载，STAR 在 AWS 上对 PS 与 All‑reduce 两种主流架构进行对比，显示了 **从理论到实用的完整闭环**。

#### 与传统方案的区别  

- 传统训练系统（如 Horovod）只在 **同步 SSGD** 与 **异步 ASGD** 之间做二选一，忽视 **CPU / 网络瓶颈**；STAR 在 **资源使用
