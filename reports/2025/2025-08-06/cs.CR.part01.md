# 2025-08-06 · cs.CR · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑06 cs.CR 每日研究动态报告**  
（共 18 篇论文，全部依据原摘要撰写，未加入任何推断或未出现的信息）

---

## 一、热点方向概览  

| 方向 | 代表性议题 | 关键技术趋势 |
|------|------------|---------------|
| **自适应后门攻击与防御** | 多触发、与 benign 特征高度耦合的后门；长时序预测的后门植入 | ① **Isolate Trigger (IsTr)**：利用特征提取器 vs. 分类器的关注差异，设计 *Steps* 与 *Differential‑Middle‑Slice*；采用 **unlearning‑based repair**；检测准确率 > 95%，检测开销降低 10×。<br>② **BadTime**：针对多变量长期时序预测（MLTSF）提出分布式、滞后感知的触发器，使攻击可延伸至 720 步（相较于 ≤12 步的前人），在 1% 污染率下 MAE 下降 > 50%。 |
| **联邦学习（FL）中的隐私与安全** | 同态加密（HE）开销、梯度逆向攻击、稀疏更新泄漏 | ① **SenseCrypt**：基于模型参数 **sensitivity** 对客户端进行隐私‑保留聚类，计算每个聚类的 “straggler‑free” 加密比例，求解多目标优化以 **在 58.4%–88.7%** 的训练时间缩减下保持对逆向攻击的防御。<br>② **Selective Encryption (SE) 评估**：系统性比较多种显著性度量，提出 **distance‑based significance analysis**；实验显示 **gradient magnitude** 是对主流攻击（LeNet、CNN、BERT、GPT‑2）最稳健的度量，但不存在“一刀切”方案。<br>③ **Per‑element Secure Aggregation**：在 **Flamingo** 协议上加入仅在 ≥ t 个非零贡献的索引上公开聚合值的掩码，实现对稀疏更新的 **data‑reconstruction** 防御，额外开销可接受。<br>④ **DP‑DocLDM**：将 **conditional latent diffusion models (LDM)** 与 **Differential Privacy (DP)** 结合，生成类‑条件文档图像（ε ∈ {1,5,10}），用于训练下游分类器，显著提升在 RVL‑CDIP 与 Tobacco3482 上的效果，规避了 DP‑Adam 直接训练导致的性能惩罚。<br>⑤ **A Robust Pipeline for DP‑FL on Imbalanced Clinical Data**：在心血管风险预测任务上，结合 **SMOTETomek**（客户端层面）与 **FedProx**（非 IID 优化），在 **ε = 9.0** 时实现召回 > 77%，展示了隐私‑效用折中曲线的可操作区域。 |
| **恶意软件对抗与欺骗** | Keylogger 防御、跨链原子交换的 Grief／Bribery 攻击 | ① **Hook‑based Deception Framework**：利用 API hooking 截获键盘事件并注入逼真的假击键；加入 **硬化的 Hook 层** 自动检测并恢复被破坏的 Hook，成功迷惑 50 余真实 keylogger 样本，性能开销几乎不可感知。<br>② **4‑Swap**：仅四笔交易实现 **grief‑free、bribery‑safe** 的跨链原子交换，兼容 Bitcoin、无需新 opcode，交易数比 Hedged Swap（6 笔）更少，理论博弈分析证明理性参与者无偏离动机。 |
| **机器学习模型的可解释安全** | 图结构 LLM、SQL 行为检测、生成图像来源鉴别 | ① **Adversarial Attacks on Graph‑aware LLMs**：针对 **LLAGA** 与 **GRAPHPROMPTER** 实施训练时毒化和测试时对抗；发现 **LLAGA** 的节点序列模板是主要漏洞，**GRAPHPROMPTER** 的 GNN 编码器相对更稳健。提出 **GALGUARD**：LLM‑based 特征校正 + GNN 防御。<br>② **SQL‑based Intrusion Detection**：两层检测框架，先用 **DistilBERT** + 集成异常检测捕获 “out‑of‑scope” 查询，再通过微调的 **BERT** 对 “in‑scope” 查询进行角色‑标签化分类，兼顾无标注数据的利用和少量标注的高精度。<br>③ **SPRINT**：基于 **Secret Pixel Reconstruction** 的模型指纹，采用隐藏的重建任务使验证过程对攻击者不可见；在 FFHQ 上对 12‑模型池实现 99.17%（闭域）和在 6‑模型相似检查点上保持 98.83% 准确率， adaptive 移除/伪造成功率 ≤ 1%。 |
| **内部威胁检测的多模态与时序建模** | 日志多视角、跨模态特征融合、长程依赖 | ① **DMFI**：将日志转为 **语义视图**（邮件、URL 等）和 **行为抽象视图**（4W‑guided 序列），分别用 LoRA‑tuned LLM 做细化，再经轻量 MLP 融合；引入 **DMFI‑B** 通过正负样本分离提升在 CERT r4.2 / r5.2 上的检出率。<br>② **MambaITD**：利用 **Mamba** 状态空间模型对行为序列与间隔序列建模，结合 **门控特征融合** 与 **最大类间方差** 自适应阈值，较 Transformer 方法在效率与准确率上均有显著优势。<br>③ **Log2Sig**：使用 **Multivariate Variational Mode Decomposition (MVMD)** 抽取多尺度 **Intrinsic Mode Functions**，将频域信号与基于 Mamba 的时序编码一起送入 MLP；在同样的 CERT 数据集上超越现有 SOTA。 |
| **工业控制系统（ICS）与安全评估** | 自动化攻击模式生成 | **Attack Pattern Mining** 通过数据驱动方式在实际水处理厂收集的运营数据上生成 **> 100 k** 条攻击模式，提供了大规模、真实场景的威胁库供后续评估使用。 |
| **密码技术的能耗与量子安全** | 能耗评估、参数紧化 | ① **Energy Consumption of TLS / Searchable Encryption / FHE**：测得 TLS 能耗约 **2×**，可搜索加密约 **10×**，全同态加密约 **10⁵×**（相较于非私密实现）。提供了使用开源工具复现的实验流程，呼吁在 PET 设计中兼顾 **可持续性** 与 **硬件加速**。<br>② **Tight Quantum‑Security Bounds for SPHINCS+ & NTRU**：引入考虑 **去相干时间 τᵈ** 与并行化限制的量子攻击模型；通过改进的熵集中不等式将 SPHINCS+ 参数降低 **15‑20%**，并用 **量子格子熵 H_Q(Λ)** 优化 NTRU 参数，给出可直接用于标准化的实现建议。 |

---

## 二、代表性工作深度解析  

### 1. 自适应后门检测与消除 —— **Isolate Trigger (IsTr)**
- **核心观察**：特征提取器倾向捕获 **benign 特征**，而分类层更关注 **trigger**。  
- **方法创新**  
  - **Steps** 与 **Differential‑Middle‑Slice**：通过对中间层特征差分，分离隐藏触发器与正常特征。  
  - **Unlearning‑based Repair**：在保持正常精度的前提下，利用逆向学习（unlearning）去除所有已知与自然后门。  
- **实验场景**：手写数字（MNIST/类似）、人脸识别、交通标识识别。  
- **效果**：检测开销比现有防御下降 **≈ 10×**，检测准确率 **> 95%**，修复后攻击成功率 **< 3%**，对“trigger 与 benign 强耦合”的自适应攻击仍保持鲁棒。  

### 2. 长时序预测后门 —— **BadTime**
- **挑战**：① 长预测窗口导致触发器信息稀释；② 为保持隐蔽性，后门信号必须极度稀疏。  
- **技术突破**  
  - **分布式、滞后感知触发器**：利用变量间相关性、时滞结构，触发器在多个变量、多个时间步上同步出现。  
  - **Hybrid Sample Selection + Decoupled Training Objective**：低污染率（1%）下仍可学习到后门，使目标序列的 MAE 降低 **> 50%**。  
- **攻击范围**：将可控的目标模式影响 **720** 步（相较于 ≤ 12 步的之前方法提升 **60 倍**），并在异常检测下保持 **3×** 更高的隐蔽性。  

### 3. 联邦学习中的自适应同态加密 —— **SenseCrypt**
- **出发点**：不同设备的数据分布与算力差异导致统一的 **selective HE** 掩码不能兼顾安全与效率。  
- **三步框架**  
  1. **privacy‑preserving clustering**：基于模型参数敏感度（sensitivity）对客户端进行同分布聚类。  
  2. **score‑based straggler‑free ratio**：为每个聚类计算可安全加密的参数比例，避免客户端因加密量过大而拖慢。  
  3. **multi‑objective optimization**：在每个客户端内部求解 **最小化 HE 开销** 与 **最大化模型安全** 的平衡问题。  
- **实验结果**：对抗最新的 **gradient inversion** 攻击保持安全，模型精度与 IID 场景相当，训练时间相对传统 HE **下降 58.4%‑88.7%**。  

### 4. 选择性加密系统评估 —— **Selective Encryption Evaluation**
- **系统性比较**：几种显著性度量（gradient magnitude、layer‑wise variance、distance‑based 等）在 LeNet、CNN、BERT、GPT‑2 上分别对 **Optimization‑based Gradient Inversion** 的抵抗力进行量化。  
- **关键结论**：  
  - **Gradient magnitude** 为多数模型的稳健选择。  
  - **无单一策略** 能在所有攻击/模型组合中实现最优，需要依据具体 **模型结构** 与 **隐私需求** 进行策略选取。  
- **实用指南**：提供了度量选择流程图，帮助研发者在不牺牲显著计算资源的前提下部署 selective encryption。  

### 5. 每元素安全聚合 —— **Per‑element SecAgg**
- **安全漏洞**：在稀疏更新的情况下，单一非零值在聚合后直接暴露，可被逆向重建。  
- **解决方案**：仅在每个索引的非零贡献数 **≥ t** 时公开聚合值；对低贡献索引进行 **masking**。  
- **实现特点**：完全基于已有 SecAgg 加密原语，无需额外公钥基础设施，兼容 **Flamingo** 低轮协议。  
- **代价评估**：计算/通信额外开销在可接受范围（实验表明 ≤ 12%），同时显著抑制了基于稀疏更新的 **data‑reconstruction** 攻击。  

### 6. 生成式文档图像的差分隐私 —— **DP‑DocLDM**
- **目标**：使用 **条件 latent diffusion models (LDM)** 生成 **类‑条件** 文档图像，替代真实私人文档用于下游分类训练。  
- **隐私实现**：在 LDM 训练或微调阶段加入 **DP‑Adam / DP‑DM** 等差分隐私噪声控制，ε ∈ {1,5,10}。  
- **实验发现**：在 **RVL‑CDIP** 与 **Tobacco3482** 上，合成图像质量足以让普通分类器达接近真实数据的准确率，且相较于直接对分类器使用 **DP‑Adam** 可提升 **10%‑20%** 的下游性能。  

### 7. 医疗联邦学习的不平衡处理 —— **DP‑FL Pipeline with SMOTETomek & FedProx**
- **核心难点**：高度不平衡的临床标签导致默认 FL（FedAvg）召回率为 **0**。  
- **策略**  
  - 客户端层面 **SMOTETomek**（过采样+噪声去除）平衡本地数据。  
  - **FedProx** 对非 IID 环境进行正则化，提升全局收敛。  
- **隐私‑效用曲线**：在 **ε = 9.0** 时实现 **召回 > 77%**，证明在较强 DP 保障下仍可保持临床实用性。  

### 8. 跟踪式键盘记录器的欺骗框架 —— **Hook‑based Deception**
- **传统防御局限**：仅检测/清除 keylogger，未能主动误导攻击者。  
- **创新点**  
  - **API Hooking** 运行时拦截键盘相关调用，注入 **真实感的假击键**。  
  - **硬化 Hook 层** 能自动检测 hook 被破坏并迅速恢复，抵御 anti‑hook 技术。  
- **实测**：对 “super keylogger” 与 50 份真实 keylogger（10 种家族）均表现出 **零错误率** 的欺骗成功，且系统性能开销几乎不可感知。  

### 9. 四笔交易原子交换 —— **4‑Swap**
- **问题**：已有的 **Grief‑Free**（5 笔）与 **Hedged**（6 笔）方案仍需额外交易导致更高的 **grief** 风险。  
- **方案概述**：将 **griefing premium** 与 **principal** 合并到每链的单一交易中，实现 **4** 笔完成资产互换。  
- **安全性**：通过游戏论分析证明，理性参与者无动机偏离协议；兼容 Bitcoin，且无需新增 opcode。  

### 10. 量子安全密码参数紧化 —— **SPHINCS+ 与 NTRU**
- **模型**：引入 **decoherence time τᵈ** 与并行化上限，构建更贴近实际的量子攻击模型。  
- **成果**  
  - 对 SPHINCS+ 采用改进的 **entropy concentration inequality**，将签名参数尺寸降低 **15‑20%**，安全
