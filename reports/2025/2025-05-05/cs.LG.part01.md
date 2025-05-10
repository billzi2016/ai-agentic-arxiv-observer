# 2025-05-05 · cs.LG · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑05 cs.LG 研究动态报告  
**数据来源**：本日 arXiv cs.LG 类别共 59 篇论文（标题+摘要）。  
**报告原则**  
- 完全基于摘要，严格不捏造。  
- 保留所有英文专有名词（模型、数据集、方法名）。  
- 结构化、层次分明，面向非专业读者的科普说明。  

---  

## Ⅰ. 当日热点研究方向概览  

| 序号 | 方向 | 涉及论文（编号） |
|------|------|----------------|
| 1 | **大模型压缩与高效部署** | 4、7、9、24、52、53、54、55（数据层面） |
| 2 | **联邦学习、隐私与稳健聚合** | 2、8、13、18、21、23、40 |
| 3 | **鲁棒性 / 安全（对抗、OOD、去学习）** | 2、5、6、45、46 |
| 4 | **神经算子与系统级分析** | 3、59、29、30（理论） |
| 5 | **跨模态 / 多模态学习** | 12、17、25、27、31、32、36、38 |
| 6 | **梯度/优化新技巧** | 5、6、10、22、41、51 |
| 7 | **理论分析与新范式** | 11、28、30、41、51、53 |
| 8 | **特定应用案例** | 14、15、16、19、20、33、34、35、37、42、43、44、47、48、49、56、57、58 |
| 9 | **数据平台、基准与挑战** | 12（时间序列‑文本数据集）、25（GNN 解释基准）、26（FedGM 数据压缩）、50（PLAID 物理仿真数据）、56（ONERA CFD 数据集） |

> **总体趋势**：  
> - **“大模型向边缘”**：多篇工作聚焦在 **量化、熵编码、率‑失真优化**（EntroLLM、Radio、Quantization analysis），并提供 **无需再训练** 的实用方案，显示出 LLM 部署从云端向端侧迁移的强劲动力。  
> - **“隐私‑效率并重的联邦学习”**：从 **human‑in‑the‑loop OOD**、**DP‑TS‑UCB**、**One‑shot FL** 到 **自适应聚合 (Bayesian, FedSDAF)**，表明学界正尝试在 **单轮/动态更新** 与 **严控隐私泄露** 之间筑起新的平衡。  
> - **“可解释性与稳健性融合”**：对 **对抗训练的 norm‑自适应**、**Sharpness‑Aware‑Z‑Score 过滤**、**Counterfactual‑BRACE**、**Unlearning vs Obfuscation** 等方法的广泛探索，凸显了 **安全‑可解释** 需求在实际部署中的迫切性。  
> - **“神经算子迈向系统层面”**：**Equation‑Free 与局部 Neural Operators**、**Fourier Neural Operators**（界面预测）等把 **黑箱算子** 推向 **固定点 / 稳定性 / 分支分析** 等经典数值任务，开启了 **AI‑辅助数值分析** 的新篇章。  
> - **“跨模态、语言‑时间序列融合”**：**T2S、LLM‑time‑series survey、ChemDual** 等案例表明 **LLM 作为通用序列模型** 正被迁移到 **化学、金融、气候等专业时序领域**。

下面按方向展开细致分析，并在每个方向中挑出**代表性工作**进行对比；随后提供**逐篇简要摘要**，保证每篇论文的核心贡献、方法要点、任务与实验信息均被覆盖。

---  

## Ⅱ. 方向一：大模型压缩与高效部署  

### 1. 共同挑战  
- **参数规模与存储瓶颈**：LLM 典型参数量在十亿以上，常规 **float32 / fp16** 远超移动/边缘设备的显存与带宽。  
- **保持精度的同时降低存储/计算**：需在 **量化、稀疏、熵编码、率‑失真** 等手段之间寻求最佳 trade‑off。  

### 2. 代表性工作比较  

| 编号 | 题目 | 方法核心 | 关键实验/结果 |
|------|------|----------|----------------|
| **4** | Optimizing LLMs for Resource‑Constrained Environments: A Survey | 系统综述 **Knowledge Distillation / Model Quantization / Model Pruning**，并提及 **Mixture‑of‑Experts、Early‑exit** 等补充技术 | 为研究者提供完整技术图谱，指出未来方向 |
| **7** | EntroLLM | **混合量化 + entropy‑coding (Huffman)**；采用 **unsigned & asymmetric quant**，实现 **8‑bit → 7×**、**4‑bit → 11.3×** 的压缩率；在 **smolLM‑1.7B / phi3‑mini‑4k / mistral‑7B** 上实现 **30% 存储削减** 与 **31.9‑146.6% 推理加速** | **零再训练**、兼容现有 PTQ 流程，适用于边缘部署 |
| **9** | Quantitative Analysis of Performance Drop in DeepSeek Model Quantization | 首次对 **DeepSeek‑R1 / V3** 进行 **多位宽量化**（4‑bit、3‑bit 动态）评估；提出 **DQ3_K_M**（动态 3‑bit）在 **FP8 → 4‑bit** 仍保持 **几乎无性能下降**，并支持 **单机 8‑GPU** 部署 | 为大模型量化提供实证基准 |
| **52** | Radio: Rate‑Distortion Optimization for Large Language Model Compression | 以 **信息论的率‑失真** 为框架，直接在 **后训练** 阶段进行 **量化**，用户可指定 **目标模型大小或精度**，理论上可扩展至 **百亿参数** 规模 | 为模型压缩提供 **可调的理论上限** |
| **24** | Bielik v3 Small: Technical Report | 通过 **自研波兰 tokenizer (APT4)**、**Weighted Instruction Cross‑Entropy Loss**、**自适应学习率**，在 **1.5B/4.5B** 参数下实现 **与 2‑3 倍更大模型相当** 的性能；展示了 **小模型** 通过 **任务‑定制化训练** 亦可达到优异效果 | 为 **低资源语言**（波兰语）提供高效 LLM 方案 |

#### 差异与亮点  

- **EntroLLM** 与 **Radio** 最大的区别在于实现层面：EntroLLM 借助 **硬件友好的 Huffman 编码** 与 **混合量化**，强调 **解码延迟最小化**；Radio 则从 **信息论最优** 角度出发，提供 **用户可调压缩目标**，更偏理论。  
- **DeepSeek 量化报告** 关注 **多位宽**（3‑bit、4‑bit）对 **特定大模型**的影响，为 **行业落地**（GPU 单机）提供可操作的实现细节；相比之下 **EntroLLM** 更强调 **通用性与无需再训练**。  
- **Bielik v3** 侧重 **语言‑特化**（波兰语）和 **指令微调**，展示了在 **训练阶段** 通过 **tokenizer 与 loss 设计** 可直接获得 **轻量高效** 的 LLM；而 4、7、52 则聚焦 **后训练压缩**。  

### 3. 下一步值得关注的趋势  

1. **统一的可配置压缩框架**：未来可能出现 **率‑失真 + entropy‑coding + mixed‑precision** 的统一 API，使工程师只需指定 **目标显存** 即可自动完成压缩。  
2. **跨语言、跨任务的“小模型+指令微调”**：像 Bielik 这类 **语言特化** 小模型将在 **资源受限语言** 上形成生态。  
3. **压缩后微调/自适应校准**：当前大多强调 **无需再训练**，但随模型升级，**后压缩微调（post‑quant fine‑tune）** 将成为提升精度的关键手段。  

---  

## Ⅲ. 方向二：联邦学习、隐私保护与稳健聚合  

### 1. 共同背景  
- **数据分散** 与 **隐私法规**（GDPR、DP）迫使模型训练在 **端侧** 完成。  
- **传统 FL** 需要多轮通信、假设已知攻击者数量，难以应对 **动态、未知的恶意客户端**。  

### 2. 代表性工作  

| 编号 | 题目 | 创新点 | 实验/理论验证 |
|------|------|--------|----------------|
| **2** | Adaptive Scoring and Thresholding with Human Feedback for Robust OOD Detection | **人机交互** 在部署时 **实时更新** scoring function 与阈值；在 **OpenOOD** 上实现 **TPR 提升+严格 FPR 控制** | 提供 **FPR 控制的理论保证**（stationary 条件） |
| **8** | Connecting Thompson Sampling and UCB: Towards More Efficient Trade-offs Between Privacy and Regret | **DP‑TS‑UCB**：把 **Gaussian TS** 与 **Gaussian DP** 结合，引入参数 **α** 控制 **隐私‑regret** 权衡；给出 **GDP** 与 **Regret** 上界 | 基于 **anti‑concentration** 证明 |
| **13** | Towards One‑shot Federated Learning: Advances, Challenges, and Future Directions | **系统性综述**：一次性聚合的 **初始化 / 聚合 / 异构数据** 方法；分析 **可扩展性与泛化** 局限 | 为后续 **一轮 FL** 研究提供路线图 |
| **18** | Bayesian Robust Aggregation for Federated Learning | 采用 **贝叶斯推断** 对每个客户端是否诚实的概率进行 **边缘化**，得到 **最大似然均值**；在 **CIFAR‑10/100、SVHN** 等多种攻击下 **SOTA** 表现 | 与 **Krum** 等专用防御等效但更简单 |
| **21** | FedSDAF: Leveraging Source Domain Awareness for Enhanced Federated Domain Generalization | 引入 **Domain‑Aware Adapter (本地)** + **Domain‑Invariant Adapter (共享)**，通过 **双向知识蒸馏** 实现 **源域知识** 的有效利用；在 **OfficeHome、PACS、VLCS、DomainNet** 上显著领先 | 首次证明 **源域特征** 比目标域更具泛化性 |
| **23** | Lazy But Effective: Collaborative Personalized Federated Learning with Heterogeneous Data | **Lazy Influence** 近似影响函数，用于 **分布式客户端聚类**，在 **Nordic next‑word prediction**、**CIFAR‑100** 等任务中恢复 **全局模型性能**，接近 **Oracle clustering** | 实证表明 **计算开销** 与 **聚类效果** 均优于现有方法 |
| **40** | HSplitLoRA: A Heterogeneous Split Parameter‑Efficient Fine‑Tuning Framework for Large Language Models | 将 **LoRA** 与 **Split Learning** 结合，对 **不同算力客户端** 动态配置 **适配器秩** 与 **模型切分点**；提出 **噪声‑自由聚合** 机制，提升 **收敛速度** 与 **精度** | 在 **LLM 微调** 场景下显著优于基准 |
| **2** 与 **8** 在 **实时 OOD / 隐私‑regret** 交叉点上提供 **人‑机闭环** 与 **理论隐私保证**，可视为 **联邦 + 防御** 的同步演进。 |

### 3. 关键趋势  

- **“一次性/极少轮”联邦学习**：从 **One‑shot**（13）到 **人机交互的在线更新**（2）显示出 **通信成本逼近零** 的实际需求。  
- **“源域意识”** 与
