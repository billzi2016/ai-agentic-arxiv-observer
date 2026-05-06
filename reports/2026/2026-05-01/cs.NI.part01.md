# 2026-05-01 · cs.NI · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑01 **cs.NI（网络与信息系统）** 研究动态报告  

---

## 一、热点方向概览  

| 方向 | 主要研究问题 | 关键技术/方法 | 代表性论文 |
|------|--------------|--------------|-----------|
| **异构频谱共存与公平调度** | NR‑U 与 Wi‑Fi 在同一未授权频段的资源竞争导致公平性与吞吐量失衡。 | 基于 **Deep Reinforcement Learning (DRL)** 的 **Policy‑driven** 控制、**Deep Q‑Network (DQN)**、奖励层设计。 | 1. *Policy‑Driven DRL‑Based TXOP Adaptation in NR‑U and Wi‑Fi Coexistence* |
| **B5G/6G 与工业工作流协同** | 工业服务的多阶段工作流在不同阶段有不同 QoS 需求，传统的“每次请求‑QoS”方式难以提前规划。 | **Capability‑aware coordination framework**：网络公开可持续的 QoS 配置曲线，工业侧映射工作流阶段并提交需求轨迹；支持在执行期间的协同更新。 | 2. *Beyond Per‑Request QoS: Coordinating Industrial Workflows with B5G/6G Network Capabilities* |
| **移动性管理（切换）中的上下文持久化** | 传统基于测量的切换规则在 UE 移动后会“重新初始化”，导致 **Cold‑Start** 问题，出现**ping‑pong**与**HOF**。 | **Inductive Latent Context Persistence (ILCP)**：将源 gNB 的 recurrent state 压缩为 128 B（通过 Xn），在目标 gNB 解压并融合，实现跨 gNB 的上下文传递。 | 3. *Inductive Latent Context Persistence: Closing the Post‑Handover Cold Start in 6G RAN* |
| **联邦多模态学习的可逆性（Unlearning）** | 在 **Federated Multimodal Learning (FML)** 中，删除（unlearn）某些客户端的数据会因跨模态耦合和子空间纠缠而导致残留记忆。 | **Entanglement‑Aware Subspace Excision (EASE)**：① 双向位移（visual & language）关闭跨模态重构通道；② 余弦‑正弦分解（Cosine‑Sine decomposition）拆分“忘记专属”子空间；③ **Forget Lock** 限制残余漂移。 | 4. *EASE: Federated Multimodal Unlearning via Entanglement‑Aware Anchor Closure* |
| **协议鲁棒性与对抗测试** | 传统基于手工案例的协议评测难以覆盖所有潜在恶劣网络环境，容易遗漏隐藏缺陷。 | **AdvNet**：通过 **ML‑based optimization** 自动生成对抗网络环境；加入噪声抑制机制以应对真实协议性能的随机波动。 | 5. *AdvNet: Revealing Performance Issues in Network Protocols by Generating Adversarial Environments* |
| **O‑RAN 中的干扰与资源调度** | 多厂家、密集部署的 5G O‑RAN 环境下，基站间缺乏有效协同导致 **inter‑cell interference**，而现有调度多为单机或仿真驱动。 | 两篇论文分别提出 **AIIM**（基于 near‑RT RIC 的 xApp）和 **MORPH**（多源吞吐量融合的 RL 管线），都采用 **学习驱动的 PRB（Physical Resource Block）分配**，但在系统实现与训练信号来源上各有侧重。 | 6. *AIIM: Adaptive Inter‑cell Interference Mitigation for Heterogeneous Multi‑vendor 5G O‑RAN Networks*  <br> 7. *MORPH: Multi‑Environment Orchestrated Reinforcement Learning for PRB Handling in O‑RAN* |

> **总体趋势**：  
> 1. **深度强化学习（DRL）与多源信号融合** 正在从单一仿真走向“实测‑+‑理论‑+‑模拟”三位一体的训练体系，以提升在真实网络中部署的稳健性。  
> 2. **跨层、跨域信息持久化**（如 ILCP 的状态迁移、AIIM/MORPH 的跨基站协同）成为提升 5G/6G 关键性能指标的必备手段。  
> 3. **网络服务的前瞻性（Capability‑aware）** 正从“按需请求”向“能力公开＋需求映射”转变，为工业 4.0/5.0 场景提供更可靠的 QoS 保障。  
> 4. **可逆机器学习（Unlearning）** 在隐私合规、灾难恢复和模型更新方面的需求日益凸显，EASE 为跨模态联邦场景提供了系统化的解法。  
> 5. **对抗式环境生成** 正成为协议与算法鲁棒性评估的新范式，AdvNet 的出现标志着该方向从“手工‑Case”向“自动‑搜索”迈进。

---

## 二、代表性工作详解  

### 1. Policy‑Driven DRL‑Based TXOP Adaptation in NR‑U and Wi‑Fi Coexistence  

- **核心贡献**  
  - 将 NR‑U 与 Wi‑Fi 的共存管理建模为 **Markov Decision Process (MDP)**，并使用 **Deep Q‑Network (DQN)** 在线学习 TXOP（Transmission Opportunity）控制策略。  
  - 通过**奖励层（policy layer）**的精细设计，将公平性、整体吞吐量、网络效用三个目标显式量化，从而实现 **policy‑driven** 的灵活权衡。  
  - 提出三类策略：**absolute fairness**、**moderate fairness**、**utility‑based fairness**，能够在同一框架下切换不同运营点。  

- **实验与结果**  
  - 在系统级仿真中，Jain 公平指数（JFI）> 0.9，说明在严格公平控制下仍保持高公平度。  
  - 与 absolute fairness 相比，moderate fairness 将总体吞吐提升 **68.22 %**；utility‑based fairness 在效用提升上更进一步，达到 **177.6 %**。  

- **意义**  
  - 为未来 **unlicensed 5G (NR‑U)** 与既有 **Wi‑Fi** 环境提供了一种可配置、可解释的共存机制，有助于运营商在监管要求与业务需求之间找到最优平衡。

### 2. Beyond Per‑Request QoS: Coordinating Industrial Workflows with B5G/6G Network Capabilities  

- **核心贡献**  
  - 直面工业服务 **多阶段工作流**（如视频检测 → 质量检查 → 结果上传）对网络 QoS 的时变需求，提出 **capacity‑aware coordination framework**。  
  - 网络在 **bounded planning window** 内公开其 **可持续 QoS 配置曲线**（如可达带宽、时延、可靠性上限），工业侧通过 **需求轨迹映射** 将未来工作流阶段映射到这些配置。  
  - 支持 **协同更新**：当网络条件在执行期间发生变化，双方可共同调整需求轨迹以避免服务中断。  

- **案例与验证**  
  - 在真实 B5G 平台上进行 **工业视频检测** 实验，配合大规模仿真。结果显示：  
    - **服务连续性** 明显提升（中断次数显著下降）。  
    - **重判/拒绝率** 降低，工作流完成率在高负载下提升约 **12 %**。  

- **意义**  
  - 将网络从“被动响应”转向“主动曝光能力”，为 **工业 4.0/5.0** 场景提供前瞻性的网络资源规划模型，具备可扩展至边缘计算、数字孪生等更广泛的工业业务。

### 3. Inductive Latent Context Persistence (ILCP)  

- **核心贡献**  
  - 解决现有 **GNN/Transformer** 切换模型在 **HO（handover）** 后丢失 UE 迁移历史的 **Cold‑Start** 问题。  
  - 将源 gNB 的 recurrent state **压缩为 128 byte** 的向量，通过 **3GPP Xn** 接口安全传输至目标 gNB。  
  - 在目标侧 **解压并适配**，实现跨 gNB 的上下文持续。模型整体被抽象为 **dynamic heterogeneous graph**（UE、gNB、测量、Xn 边）。  

- **实验结果**  
  - 在 **Vienna 4G/5G drive‑test** 数据集上：  
    - **Ping‑pong HO** 率降至 **0.0 %**（对比基线 6.5 %）。  
    - **后切换准确率** 提升 **+5.1 pp**（最高 **+13.3 pp**）在 50‑250 ms 区间。  
    - 单卡 **NVIDIA GTX 1080** 上 **p99 latency** 为 **7.7 ms**，满足实时切换需求。  
  - 在阴影衰落、NLOS 阻塞、SSB‑burst 稀疏等扰动下，HOF 稳定保持 **10‑13 %**，而传统 A3/A5 规则在测量扰动时 HOF 升至 **57‑65 %**。  

- **意义**  
  - 为 **6G** 与 **未来 5G‑Advanced** 中的 AI‑assisted 移动性管理提供了**跨基站状态迁移**的实用方案，显著降低切换过程的冲突与资源浪费。

### 4. EASE: Federated Multimodal Unlearning via Entanglement‑Aware Anchor Closure  

- **核心贡献**  
  - 在 **Federated Multimodal Learning (FML)** 场景中，明确 **Anchor Principle**：跨模态耦合、子空间纠缠、持续联邦更新三个残留锚点会导致忘记不彻底。  
  - **双向位移（bilateral displacement）**：同时在视觉和语言分支上进行参数调节，切断 **bilinear cross‑modal reconstruction** 通道。  
  - **Cosine‑Sine decomposition**：将客户端更新子空间分解为 **忘记专属方向** 与 **保留共享方向**，实现子空间层面的精细分离。  
  - **Forget Lock**：在每轮更新中限制残余漂移，确保忘记过程收敛且不干扰保留知识。  

- **实验表现**  
  - 在 **Flickr30K** 数据集上使用 **CLIP‑B/32** 作为基模型：  
    - **忘记侧 R@1** 与离线重训练参考差距 **≤ 0.2**。  
    - **保留侧 R@1** 差距 **≤ 4.2**，体现对保留知识的良好保护。  
  - 在多种客户端删减与新增实验中，EASE 均保持 **稳定的 R@1** 表现，优于已有联邦数据删除方法。  

- **意义**  
  - 为 **隐私合规**（GDPR/CCPA）以及 **跨组织协作** 中的模型撤销提供了系统化、可量化的解决方案，尤其适用于 **多模态（图文）检索** 与 **跨语言对齐** 场景。

### 5. AdvNet: Revealing Performance Issues in Network Protocols by Generating Adversarial Environments  

- **核心贡献**  
  - 开发 **AdvNet**：一个使用 **ML‑based optimizer**（如 Bayesian Optimization + Evolution Strategies）自动搜索网络参数空间（RTT、丢包率、带宽、流量模型等），生成能够导致目标协议 **异常性能**（高时延、低吞吐、频繁重传）的对抗环境。  
  - 引入 **噪声‑抑制模块**，对同一网络配置的多次实验取均值并使用统计检验，以过滤随机波动对评测的干扰。  

- **实验与发现**  
  - 对 **27** 个 Linux kernel‑space 传输层协议实现（包括单路径 CC：Cubic、BBR；多路径 CC：MPTCP、Multipath‑BBR）进行攻击性环境生成。  
  - 在 **6** 类不同性能目标下（低时延、低抖动、高吞吐、能源效率等），AdvNet 成功发现 **10** 余个以前未记录的 **Linux kernel bug**，以及 **多个 CC 实现的隐藏边界条件**（如特定拥塞窗口递增/递减规律导致的吞吐崩溃）。  
  - 对比传统手工测试集，AdvNet 在 **发现缺陷数量** 上提升约 **3.5 倍**，在 **对抗环境多样性**（参数组合数）上提升约 **8×**。  

- **意义**  
  - 为 **协议研发**、**实现验证** 提供了“一键生成极端测试”的新工具链，强调 **鲁棒性**（Robustness）应成为下一代协议评测的关键维度。

### 6. AIIM: Adaptive Inter‑cell Interference Mitigation for Heterogeneous Multi‑vendor 5G O‑RAN Networks  

- **核心贡献**  
  - 在 **O‑RAN near‑RT RIC** 中实现 **xApp**（AIIM），实现 **跨基站 PRB（Physical Resource Block）协同分配**，动态缓解 **inter‑cell interference**。  
  - 采用 **强化学习**（具体实现基于 **Proximal Policy Optimization (PPO)**）对每个基站的 PRB 分配策略进行联合优化，考虑 **用户 QoS 需求、路径损耗、邻区 PRB 重叠** 等因素。  
  - **全栈实验平台**：结合 **srsRAN**（SDR‑based gNB/UE）、**Open5GS**（核心网），以及 **ORAN‑SC**（near‑RT RIC），实现 **软硬件混合的真实 PHY‑层交互**，兼具可重复性与成本可控。  

- **实验结果**  
  - 与 **Proportional‑Fair** 调度基线相比：  
    - **QoS 满足率** 提升 **≈ 18 %**（尤其在高密度 UE 场景）。  
    - **因干扰导致的 PRB 丢失** 降低约 **22 %**，而 **总体网络吞吐** 基本持平，说明 AIIM 在不牺牲总体容量的前提下改善了用户体验。  
  - 在多厂商 gNB 共存（不同基站硬件、不同调度实现）情况下仍保持 **稳定收敛**（5 % 以内的策略波动）。  

- **意义**  
  - 为 O‑RAN 生态中的 **多厂商协同** 与 **实时干扰抑制** 提供了可落地的学习驱动方案，展示了 **近实时 RIC** 在网络层面智能控制的真正潜力。

### 7. MORPH: Multi‑Environment Orchestrated Reinforcement Learning for PRB Handling in O‑RAN  

- **核心贡献**  
  - 解决 **RL 训练信号来源单一** 导致的 **policy over‑fit** 问题，提出 **measurement‑grounded multi‑environment pipeline**：  
    1. **实测吞吐**：在 **OpenAirInterface (OAI)** RF‑sim 模式下，使用 **iPerf** 收集端到端吞吐；  
    2. **分布式 MCS‑估计**：基于路径损耗条件的 **Modulation & Coding Scheme (MCS)** 选择分布，构造 **理论吞吐** 估算器；  
    3. **高保真 PHY‑Simulator**：基于 3GPP 参数化的 OFDM 仿真器，快速产生 **大规模吞吐** 估计。  
  - 将三类信号 **融合**（加权或自适应校准）后作为 RL 环境的奖励，训练 **PRB‑level slice‑aware** 资源分配策略。  

- **实验与对比**  
  - 在 **OAI** 完整协议栈上分别训练：  
    - **仅实测** agent、**仅仿真** agent、**MORPH** 融合 agent。
