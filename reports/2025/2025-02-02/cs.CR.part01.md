# 2025-02-02 · cs.CR · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑02 cs.CR（计算机安全）每日研究动态报告  

> 本报告依据 arXiv 2025‑02‑02 当日所有 **cs.CR** 类论文的标题与摘要撰写，严格忠实原文信息，避免任何捏造或推断。为帮助非专业读者理解，报告在每个技术点后均加入通俗解释，并对同一研究方向的多篇工作进行归纳、对比与趋势分析。

---

## 一、热点研究方向概览  

| 序号 | 方向 | 代表性论文（标题） | 关键技术/方法 | 主要实验/评估 | 备注 |
|------|------|-------------------|--------------|--------------|------|
| 1 | **时间序列模型的后门攻击与防御** | TrojanTime: Backdoor Attacks on Time Series Classification | 两阶段训练、伪数据生成、logits‑alignment、BN‑freezing | 在 UCR 基准 4 种 TSC 架构上使用 5 种触发器，保持干净精度的同时实现高攻击成功率 | 首个针对时间序列分类的后门攻击框架 |
| 2 | **多模态大语言模型（MLLM）对 jailbreak 攻击的鲁棒性** | Towards Robust Multimodal Large Language Models Against Jailbreak Attacks / `Do as I say not as I do`: A Semi‑Automated Approach for Jailbreak Prompt Attack against Multimodal LLMs | 对抗训练 + CoE‑Attack（对比嵌入攻击） / Flanking Attack（语音+文本多模态诱导） | 6 种 MLLM + 6/7 种 jailbreak 方法，ASR 0.67‑0.93；安全性提升显著 | 同时出现防御（SafeMLLM）与新型攻击（Flanking Attack） |
| 3 | **图神经网络（GNN）在任意扰动下的可证鲁棒性** | AGNNCert: Defending Graph Neural Networks against Arbitrary Perturbations with Deterministic Certification | 确定性认证、支持边/节点/特征三类扰动，一体化证据框架 | 多个节点/图分类基准、真实图数据集，对比 SOTA 认证方法 | 首个覆盖所有三类扰动的 GNN 认证防御 |
| 4 | **隐私保护的数据结构与差分隐私** | DPBloomfilter: Securing Bloom Filters with Differential Privacy | 将 Random Response 融入 Bloom filter，实现差分隐私 | 仿真实验展示在相同时间复杂度下保持高效用 | 首个对 membership query 提供 DP 保障的 Bloom filter |
| 5 | **模型来源追溯与知识产权保护** | Model Provenance Testing for Large Language Models | 基于输出相似性的统计多假设检验，仅黑箱 API 访问 | 30 M‑4 B 参数模型、600+ 实例，Precision 90‑95 %，Recall 80‑90 % | 为 LLM 派生关系提供可操作的检测手段 |
| 6 | **激活近似对 LLM 安全性的影响及防御** | Activation Approximations Can Incur Safety Vulnerabilities Even in Aligned LLMs | 系统评测七类激活近似（多项式化、稀疏化、量化），提出 QuadA 防御 | 10 个对齐 LLM，安全指标普遍下降；QuadA 显著恢复 | 首次从安全视角审视激活近似技术 |
| 7 | **私密推理 + Prompt Ensemble 的统一方案** | SecPE: Secure Prompt Ensembling for Private and Robust Large Language Models | FHE 实现 Prompt Ensembling 的核心算子（加密 Argmax 等） | 8 项任务，效率额外 2.5 % 开销，Argmax 速度提升 35.4× | 将隐私推理和鲁棒推理首次合并 |
| 8 | **多智能体系统安全与自我改进** | AgentBreeder: Mitigating the AI Safety Risks of Multi‑Agent Scaffolds via Self‑Improvement | 多目标进化搜索、蓝/红两种模式 | 在推理、数学、专用安全基准上提升 79.4 %（蓝）或发现弱化支架（红） | 为多智能体“脚手架”提供安全评估与改进框架 |
| 9 | **宏观安全综合调研** | Safety at Scale: A Comprehensive Survey of Large Model and Agent Safety | 系统化分类、威胁图谱、数据集/基准梳理 | 覆盖 VFMs、LLMs、VLP、VLM、Diffusion、Agent | 为整个大模型安全社区提供路线图 |
| 10 | **安全框架与 AI/ML 在 IT 安全中的集成** | Integrating Cybersecurity Frameworks into IT Security: A Comprehensive Analysis of Threat Mitigation Strategies and Adaptive Technologies | NIST、Zero‑Trust、ISO/IEC 27001 与 AI/ML 实时检测的融合 | 行业案例（金融、医疗、政府）分析，提出实现路径 | 侧重政策、组织层面的安全治理 |
| 11 | **（未归类）** – 本报告已将所有 11 篇论文覆盖，未出现额外方向。

---

## 二、方向细分与代表性工作深入解读  

### 1. 时间序列分类（TSC）后门攻击  
**核心挑战**：传统后门攻击假设攻击者可以在模型训练阶段直接污染训练数据。但在真实部署中，攻击者往往只能在模型已上线后获取少量查询权限，且难以获得完整训练集。  

**TrojanTime** 的创新点  
- **两步训练**：① 通过对外部任意数据集进行目标对抗攻击，合成“伪数据集”；② 在伪数据集及其对应的被植入触发器版本上继续训练。  
- **保持干净性能**：第二阶段引入 **logits alignment**（让干净与被毒化样本的输出 logits 对齐）和 **BatchNorm 冻结**，防止模型因后门学习而牺牲对正常样本的泛化。  
- **实验**：在 UCR 基准的 4 种主流 TSC 架构（如 ResNet‑TS、InceptionTime 等）上测试 5 种不同触发器，实现 **攻击成功率（ASR）** 高且 **干净精度（clean accuracy）** 基本不下降。  
- **防御**：提出“**防御性去学习（defensive unlearning）**”策略，能够在保持干净精度的同时显著降低 ASR。  

> **科普解释**：想象你在训练一个识别心电图的模型，攻击者在模型已部署后偷偷添加一种特殊的信号（触发器），只要出现该信号模型就输出错误的诊断。TrojanTime 通过“先制造假数据再植入后门”的手段，使这种攻击在不破坏模型正常功能的前提下成功。

### 2. 多模态大语言模型（MLLM）对 jailbreak 攻击的防御与新型攻击  

#### (a) 防御：SafeMLLM  
- **对抗训练框架**：交替进行 **攻击步骤**（生成对抗噪声）和 **模型更新步骤**（消除噪声影响）。  
- **CoE‑Attack**（Contrastive Embedding Attack）：在嵌入空间上施加对比学习目标，迫使模型在面对微小嵌入扰动时仍保持安全输出。  
- **评测**：对 6 种主流 MLLM（包括跨模态 Vision‑LLM）以及 6 种 jailbreak 方法均实现显著防御，保持任务性能不受影响。  

#### (b) 攻击：Flanking Attack（声纹+文本）  
- **创新点**：利用**语音输入**与**文本输入**同步给模型喂入“友好”叙事性内容（benign prompts），在其间夹带违禁指令，实现绕过安全过滤。  
- **半自动评估框架**：自评模块检测模型输出是否违反政策，可快速量化攻击成功率。  
- **实验**：在 7 种违禁情景下，ASR 达 **0.67‑0.93**，展示了多模态交互（音+图+文）带来的新攻击面。  

> **科普解释**：传统 jailbreak 只通过文字指令欺骗模型；Flanking Attack 则像在对话中穿插“旁白”与“隐蔽指令”，让模型误以为是在正常交流，从而泄露敏感内容。SafeMLLM 则通过让模型“习惯”对抗噪声的方式，提升对这种跨模态攻击的免疫力。

### 3. 图神经网络（GNN）全方位可证防御 —— AGNNCert  

- **挑战**：现有证据防御大多只针对单一扰动类型（仅边、仅节点或仅特征），且针对特定任务（仅节点分类或仅图分类）。  
- **AGNNCert** 通过**确定性**的鲁棒性证书，统一处理 **边、节点、特征** 三类扰动，并适配 **节点分类** 与 **图分类** 两大任务。  
- **技术要点**：  
  1. 将三类扰动的可行空间建模为统一的 **扰动集**。  
  2. 采用 **局部线性化** 与 **Worst‑Case 区间评估**，在不牺牲计算效率的前提下给出 **100% 准确**的鲁棒性上界。  
- **实验**：在多个公开图基准（Cora、PubMed、MUTAG 等）以及两套真实图数据（社交网络、化学分子）上，对比 SOTA 证书方法，AGNNCert 在 **任意扰动** 场景下均显著提升证书宽度和成功率。  

> **科普解释**：想象一个社交网络的模型预测用户是否会点赞，攻击者可以同时改动用户之间的连接（边）、添加/删除用户（节点）或修改用户属性（特征）。AGNNCert 能够在理论上证明，无论攻击者怎样组合这些改动，只要不超过一定范围，模型的输出都不会被误导。

### 4. 差分隐私 + Bloom Filter —— DPBloomfilter  

- **背景**：Bloom filter 常用于海量集合的快速 membership query（如网络黑名单、缓存去重），但其内部位数组会泄露用户是否出现过的隐私信息。  
- **DPBloomfilter** 将 **Random Response** 随机响应机制直接嵌入 Bloom filter 的位更新过程，实现 **ε‑差分隐私** 保障。  
- **复杂度**：保持与原生 Bloom filter 相同的 **O(k)** 插入与查询时间（k 为哈希函数数），不增加显著计算开销。  
- **实验**：在模拟大规模数据集上对比原始 Bloom filter 与 DPBloomfilter，展示在相同误报率（FPR）下，后者仍能提供严格的隐私保证。  

> **科普解释**：就像在图书馆里用一张“是否在藏书目录”卡片快速判断一本书是否存在，DPBloomfilter 在卡片内部加入随机噪声，使外部观察者无法确定某本书是否真的在库中，从而保护借阅者隐私。

### 5. LLM 模型来源追溯 —— Model Provenance Testing  

- **问题**：随着开源 LLM 越来越多，模型被频繁 **fine‑tune**、**distill**、**merge**；在出现偏见或安全漏洞时，需要快速判定该模型是否源自某个受信任的基模型。  
- **方法**：  
  1. **黑箱输出相似性检测**：在大量随机查询上收集模型输出，构建输出分布。  
  2. **多重假设检验**：与非相关模型的基线分布进行统计比较，判断是否存在显著相似性。  
- **实验规模**：30 M‑4 B 参数模型，600+ 实例，覆盖多家开源 LLM（如 Llama、Mistral 系列），精度 90‑95 %，召回 80‑90 %。  
- **意义**：为 **知识产权保护**、**安全追责**、**模型审计** 提供了部署成本低（仅 API 调用）的可行方案。  

> **科普解释**：类似于法医比对指纹，系统通过大量“提问-回答”记录，用统计手段判断两个模型是否“留下相同指纹”，即是否有继承关系。

### 6. 激活近似安全隐患与 QuadA 防御  

- **背景**：为降低 LLM 推理成本，常采用 **激活近似**（如对激活函数做多项式近似、稀疏化、低位量化），在保持模型输出基本不变的前提下提升速度。  
- **安全评估**：系统性测试了 7 种激活近似技术（覆盖 **Polynomialization、Sparsification、Quantization** 三大类），在 10 种已对齐的 LLM（Llama、Gemma、Mistral 等）上发现 **安全指标普遍下降**（如对抗鲁棒性、对话安全过滤等）  
- **关键发现**：  
  1. 近似误差在激活层的累积会导致 **对抗噪声放大**。  
  2. **稀疏化** 易引入 **梯度泄露**，被攻击者利用生成更有效的 jailbreak 提示。  
  3. **量化** 的不均匀误差导致模型在特定词汇上产生异常输出。  
- **QuadA**：基于误差模式的共性，提出 **四阶段校正**（Quantization‑aware, Uncertainty‑guided, Distillation‑assisted, Adaptive‑masking）来恢复安全性，实验表明在所有近似方案上均能显著提升安全指标。  

> **科普解释**：把模型的内部计算“简化”就像把一段精细的画作压缩成低分辨率图像，虽然肉眼仍能看出大体，却可能遗漏细节，导致安全检测器误判。QuadA 相当于在压缩后重新锐化关键细节，确保安全检测不受影响。

### 7. 私密推理 + Prompt Ensemble 的统一框架 —— SecPE  

- **需求**：用户在使用 LLM 服务时希望 **数据隐私**（不泄露输入）和 **对抗鲁棒性**（防止恶意提示导致错误输出）两者兼得。  
- **技术路线**：  
  1. **全同态加密（FHE）** 实现 Prompt Ensemble 的核心算子（包括 **Encrypted Argmax**），避免明文解密导致信息泄露。  
  2. 设计 **轻量化加密协议**，在保证安全的前提下仅引入 **2.5 %** 的计算开销。  
  3. 对比传统私密推理方案，**Argmax** 操作提升 35.4 倍，显著缓解了 Prompt Ensemble 的瓶颈。  
- **实验**：在 8 项任务（文本分类、问答、情感分析等）上验证，SecPE 在 **干净精度** 与 **鲁棒性** 上均优于基线，并保持高效。  

> **科普解释**：想象在一次投票中，每位选民的答案都被加密后送到服务器，服务器在加密状态下计算“多数票”并返回结果。SecPE 把这种“加密多数投票”技术用于多模型输出的聚合，从而既保密又防止恶意攻击。

### 8. 多智能体脚手架的安全风险与自我改进 —— AgentBreeder  

- **背景**：将 LLM 组装成多智能体系统（如协同规划、对话代理）能够提升复杂任务的解决能力，但脚手架（scaffolds）本身可能引入 **安全漏洞**。  
- **AgentBreeder**：  
  - **多目标进化搜索**：在大量可能的脚手架配置中， simultaneously 优化 **能力** 与 **安全** 两个目标。  
  - **蓝模式（Blue）**：突出
