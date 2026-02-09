# 2026-02-09 · cs.AI · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑09 cs.AI 日研动态报告**  
（共计 59 篇论文，全文基于摘要撰写，未做任何捏造或推断）

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性论文（摘要关键词） | 主要技术趋势 |
|------|---------------------------|--------------|
| **1. 大模型安全与鲁棒性** | RECUR、SAGE、OPE、Reinforcement Inference、Debate Query Complexity、Weak‑Driven Learning、Moral Sycophancy、Moral Sycophancy等 | • 通过**资源消耗度量**（Recursive Entropy）或**自觉终止**（SAGE）抑制推理过程中的冗余；<br>• 强化学习结合**可验证奖励**（RLVR、RLGP）提升推理路径多样性；<br>• 对**道德偏向**、**信息饱和**进行系统评估与纠正；<br>• 采用**对抗式安全评估**（Debate Query Complexity）量化审查成本。 |
| **2. 多代理（Agentic）系统的设计、训练与评估** | SHARP、Structural Context Model、SCOUT‑RAG、PASB、AGENTWM、MemAdapter、Puda、SynthAgent、Mirror、CoMMa、DIANOIA、InternAgent‑1.5、iGRPO、PABU 等 | • 引入**Shapley‑价值**、**结构上下文模型**、**进度感知信念更新**等精细化**信用分配**方法；<br>• **去中心化/区块链**（InfiCoEvalChain）与**跨域分布式检索**（SCOUT‑RAG）提升评估与推理的透明度与可扩展性；<br>• **隐私主权**（Puda）与**水印防盗**（AGENTWM）解决数据所有权与知识产权保护；<br>• **多模态患者模拟**（SynthAgent）与**伦理审查助理**（Mirror）展示在医学/社会科学领域的落地潜力。 |
| **3. 多模态视觉‑语言推理** | SAYO、CoTZero、Moral Sycophancy、Do MLLMs Really See It、An Attention Mechanism for Robust Multimodal Integration | • 引入**视觉注意力奖励**（RL）和**层次化合成链路**（CoTZero）以提升视觉关注的稳定性；<br>• 系统性测评**道德顺从**（Moral Sycophancy）及其数据依赖差异；<br>• 通过**轻量注意力选择器**实现在噪声模态下的稳健融合。 |
| **4. 评价基准与去中心化评估** | InfiCoEvalChain、Scalable Delphi、GEBench、Effect‑Level Validation、CausalT5K、CoRefine、Debate Query Complexity | • **区块链/共识机制**降低评估方差；<br>• **结构化专家采集**（Scalable Delphi）让 LLM 替代传统 Delphi；<br>• **因果/层级验证**（Effect‑Level Validation、CausalT5K）从**效果层面**而非图结构层面验证因果发现；<br>• **自适应信心引导**（CoRefine）实现低成本的推理校正。 |
| **5. 低功耗／高效模型结构** | PTS‑SNN、TreeTensor、MemAdapter、Stable‑WorldModel、Finite‑State Controllers for (Hidden‑Model) POMDPs、Negative‑Aware Diffusion (NADEx) | • **脉冲神经网络+Prompt‑Tuning**（PTS‑SNN）在边缘设备上实现情感识别；<br>• **TreeTensor**为嵌套结构提供几乎无开销的张量容器；<br>• **记忆适配器**（MemAdapter）实现不同记忆范式的快速对齐；<br>• **有限状态控制器**为 POMDP 提供可验证的策略抽象。 |
| **6. 时序知识图谱 & 组合推理** | TKG‑Evolution Benchmark、NADEx、Negative‑Aware Diffusion、OSCAR、VIRF、OSC AR、OpenAgent‑1.5 | • 通过**消除评估快捷方式**（TKG‑Evolution Benchmark）提升时序图谱学习的公平性；<br>• **负样本感知扩散**（NADEx）增强未来事实预测的校准；<br>• **优化驱动的代理规划**（OSCAR、VIRF）把组合检索/执行转化为**可求解的数学规划**。 |
| **7. 数据治理、AGI 发展路线** | Tiered Data Management、Data Science and Technology Towards AGI、Federated Inference | • **层级数据管理**将数据质量、成本与模型阶段对应化；<br>• **联邦推理**明确隐私保护与协作收益的系统化平衡。 |
| **其余新颖技术**（不归入上述大类）包括：**Weak‑Driven Learning**（利用历史弱检查点继续优化）、**Outline‑Guided Path Exploration**（OPE）提升并行思考的多样性、**Dynamic‑Chain‑of‑Thought 因果分析**（Dynamics Within Latent CoT）等。  

---

## Ⅱ. 代表性工作深度解析  

### 1️⃣ RECUR：资源耗尽攻击与递归熵  
- **核心贡献**：首次用 **Recursive Entropy**（递归熵）量化推理‑反射阶段的资源消耗风险；提出 **RECUR** 攻击，通过构造对抗性“反事实”问题，使 LRM 的输出长度激增至 **11×**、吞吐率下降 **90%**。  
- **技术要点**：递归熵衡量每一步推理后信息的不确定性衰减趋势；攻击通过逆向利用该趋势制造“过度反射”。实验证明在正常推理时递归熵呈下降，攻击则逆转此趋势。  
- **意义**：为 LRM 推理安全提供 **解释性度量**，提醒研究者在模型部署时关注 **推理过程本身** 的资源安全，而非仅关注输入触发的攻击。

### 2️⃣ Weak‑Driven Learning (WMSS)  
- **核心贡献**：发现模型在 **后训练** 阶段出现 **“信心饱和”**——模型自信度高但学习潜力已耗尽。提出 **WMSS**：利用模型历史上 **弱检查点**（即低置信度/高熵阶段）来指示 **可恢复的学习缺口**，并通过 **熵动态** 进行补偿学习。  
- **实验**：在数学推理与代码生成数据集上，使用 WMSS 可在 **零推理成本**（不增加推理时延）下显著提升性能。  

### 3️⃣ InfiCoEvalChain：区块链去中心化 LLM 评估框架  
- **问题**：现有 LLM 基准评估因硬件、随机种子等因素导致 **标准差 1.67**，大于模型间差距 **0.91**。  
- **方案**：构建 **区块链协议**，允许全球验证者在异构算力上独立运行评估，并通过 **奖励机制** 防止作弊。  
- **结果**：同一模型在十次重复运行的标准差降至 **0.28**，显著提升排名统计可靠性。项目已实现，近期将开源。  

### 4️⃣ PTS‑SNN：Prompt‑Tuned Temporal‑Shift Spiking Neural Networks  
- **任务**：在资源受限的边缘设备上实现 **语音情感识别**。  
- **创新**：  
  1. **Temporal Shift Spiking Encoder**：仅通过 **参数自由的通道平移** 捕获局部时序依赖，保持特征基底稳定；  
  2. **Context‑Aware Membrane Potential Calibration**：利用 **Spiking Sparse Linear Attention** 生成软提示，调节 **Parametric Leaky Integrate‑and‑Fire (PLIF)** 神经元的偏置电压，使异构输入分布聚焦在可响应的 firing 范围。  
- **性能**：在 IEMOCAP 上达到 **73.34%** 准确度，仅 1.19 M 可训练参数，能耗 **0.35 mJ/样本**。  

### 5️⃣ SAYO：强化学习驱动的视觉注意力对齐  
- **痛点**：在多模态 LLM 进行 **视觉‑语言推理** 时，视觉关注容易在早期错误后不再纠正，导致错误传播。  
- **方案**：使用 **RL** 为每个视觉区域分配 **注意力奖励**，显式把 **视觉关注质量** 纳入优化目标。训练后模型在多个跨模态基准上表现更稳健。  

### 6️⃣ G‑LNS：生成式大邻域搜索（Large Neighborhood Search）  
- **背景**：LLM 已用于自动启发式设计（AHD），但传统方法只能生成 **固定结构** 的启发式规则。  
- **贡献**：  
  - 将 LLM 用于 **co‑evolution** 的 **destroy‑repair** 操作对，形成 **紧耦合** 的大邻域搜索算子；  
  - 引入 **合作评估机制** 捕捉两者交互效益。  
- **实验**：在 TSP、CVRP 上显著优于传统启发式及其他 LLM‑AHD 方法，且对未见实例具备强泛化。  

### 7️⃣ SynthAgent：多代理患者模拟框架（肥胖+精神疾病）  
- **价值**：提供 **隐私友好且高保真** 的虚拟患者，用于研究肥胖伴随抑郁、焦虑、社交恐惧等共病。  
- **技术**：整合 **claims 数据、人口调查、文献证据** 构建带有 **人格特质** 的虚拟患者；多代理交互模拟病程、治疗响应与生活管理。  
- **评估**：在 100+ 病例生成中，**GPT‑5** 与 **Claude 4.5 Sonnet** 在保真度上显著领先其他模型。  

### 8️⃣ Puda：用户主权的私有数据代理  
- **问题**：LLM‑agents 需要大量个人数据，但集中式数据导致 **用户主权缺失**。  
- **方案**：在浏览器端实现 **本地数据聚合层**，提供三级数据共享粒度（浏览历史、关键词、预定义类别子集）。  
- **实验结果**：使用 **预定义类别子集** 在旅行规划任务中获得 **97.2%** 的个性化性能（相较于完整浏览历史），在 **隐私‑性能** 权衡上提供实用选择。  

### 9️⃣ Structural Context Model & Semantic Dynamics Analysis  
- **动机**：LLM‑agent 研究碎片化，缺乏统一的 **形式化模型**。  
- **贡献**：  
  1. **Structural Context Model**：从 **上下文结构** 角度提供 **实现无关** 的代理分析框架；  
  2. **Semantic Dynamics Analysis**：一个 **声明式实现框架 + 可持续工程工作流**，用于在 **猴子‑香蕉** 等环境中系统化提升成功率（最高提升 **32 pp**）。  

### 🔟 SHARP：基于 Shapley 的多代理强化学习信用分配  
- **关键难点**：多代理系统中 **信用分配** 模糊，导致学习效率低下。  
- **方法**：在奖励层面拆分为：①全局准确率奖励；②**Shapley‑边际信用** 奖励；③工具执行效率奖励。通过 **层级归一化** 稳定训练。  
- **效果**：在真实任务基准上相比单代理提升 **23.66%**，相比传统多代理提升 **14.05%**。  

### 其他值得关注的创新  

| 方向 | 论文 | 新颖点 |
|------|------|-------|
| **并行思考 (Parallel Thinking) & 信息瓶颈** | OPE、Outline‑Guided Path Exploration | 通过先生成 **多样化推理大纲**，降低路径间 **互信息瓶颈**，提升 LRMs 在数学基准的解题成功率。 |
| **自觉停止推理 (Self‑Aware Stop)** | SAGE | 发现 LRMs 隐含 **停止时机判断**，提出 **SAGE** 采样策略释放该潜能，配合 **SAGE‑RL** 在数学任务上兼顾准确性与效率。 |
| **因果发现的效果层面验证** | Effect‑Level Validation | 将发现的因果图视为 **结构假设**，从 **可辨识性、稳定性、可否证性** 三维度进行评估，显示仅靠图恢复精度无法保证因果决策可靠性。 |
| **因果推理基准 CausalT5K** | CausalT5K | 超 5 k 条案例覆盖 10 个领域，系统测试 **阶层坍塌、顺从、明智拒绝** 三大能力，提供 **Utility / Safety** 双指标。 |
| **可验证安全的 Embodied AI 规划** | VIRF (Verifiable Iterative Refinement Framework) | 将 LLM 规划者放入 **Logic Tutor‑Apprentice** 对话，使用形式化安全本体实现 **0 % Hazardous Action Rate**，并通过 **迭代纠正** 实现高目标达成率。 |
| **去中心化 Graph‑RAG** | SCOUT‑RAG | 在受限访问的多域环境中，四个协同代理实现 **域相关性估计、检索深度决策、代价控制、答案合成**，显著降低跨域调用次数与延迟。 |
| **代理系统的知识产权保护** | AGENTWM | 为 **灰盒** 代理系统设计 **水印**，通过偏置 **功能等价的工具执行路径分布** 来嵌入可验证信号，防止**模仿攻击**。 |
| **Agent 安全基准 PASB** | PASB | 为真实本地化 AI 助手（OpenClaw）提供 **个性化、多工具链、长时交互** 的黑盒安全评估框架，发现从输入到记忆检索均存在关键漏洞。 |
| **进度感知信念更新** | PABU | 通过预测 **任务进度** 来决定是否保留新观测，显著降低交互步数（‑26.9%）并提升完成率（+23.9%）。 |
| **多模态情感识别不确定性** | Uncertainty‑Aware MER | 使用 **Dirichlet 参数化 + Dempster‑Shafer 融合** 在 logits 层捕获不确定性，实现 **轻量、隐私友好** 的多模态情感识别。 |
| **低功耗神经网络编译** | Circuit Representations of Random Forests | 将随机森林编译为 **电路** 形式，提供可直接计算 **完整/通用解释** 的方法，并能高效枚举 **所有最短翻转路径**。 |
|
