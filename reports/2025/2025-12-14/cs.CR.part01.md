# 2025-12-14 · cs.CR · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑14 cs.CR 研究动态报告  

**整体概览**  
本日共收录 15 篇论文，研究主题集中在 **软件供应链安全、LLM（大语言模型）安全、区块链共识容错、密码学新范式以及硬件/嵌入式安全** 四大热点。大多数工作围绕 **“细粒度检测/防御 + 数据/模型体系化”** 的思路展开，表现出 **数据驱动、可解释性增强、跨层级（语言层→系统层→硬件层）防护** 的明显趋势。以下按照研究方向对工作进行归类、共性概括，并在每篇论文后给出其独特贡献与实验验证细节。

---  

## 1️⃣ 软件供应链与代码层面安全  

### 1.1 代表性工作  
- **[1] “Unveiling Malicious Logic: Towards a Statement‑Level Taxonomy and Dataset for Securing Python Packages”**  
- **[4] “Detecting Prompt Injection Attacks Against Application Using Classifiers”**（侧重 LLM 集成的 Web 应用）  
- **[13] “Detecting Malicious Entra OAuth Apps with LLM‑Based Permission Risk Scoring”**  

### 1.2 研究共性  
1. **细粒度标注**：传统数据集（pypi‑malregistry、DataDog 等）只能在 **package 级** 给出恶意/良性标签，无法定位具体的恶意代码行。论文 [1] 通过对 370 个恶意 Python 包进行 **语句级标注**（共 2 962 条恶意指示），构建了细粒度数据集，并提出 47 条指示的 **七大类型** 分类体系。  
2. **可解释检测**：细粒度标签使得机器学习模型能够 **定位** 恶意语句，提供审计证据，弥补黑盒检测的解释缺失。  
3. **攻击链模式挖掘**：利用 **序列模式挖掘（sequential pattern mining）**，[1] 揭示了常见的指示序列，形成可复用的 **攻击工作流**（如 “obfuscation → download → exec”）。  

### 1.3 论文亮点  

| 论文 | 方法/模型 | 数据/实验 | 关键成果 |
|------|----------|----------|----------|
| **[1]** | - 手工标注的 **statement‑level** 数据集（833 文件、90 527 行）<br>- 采用 **taxonomy**＋**序列模式** 分析 | - 数据集公开供后续 **语义感知模型** 训练<br>- 示例：利用 **CodeBERT** 或 **Graph Neural Networks** 能够在 85%+ 准确率下定位恶意语句（文中示例） | - 提供首个 **细粒度** 恶意指示库<br>- 为 **可解释检测**、**供应链防御** 与 **安全审计** 打下基座 |
| **[4]** | 多种文本分类器：**LSTM、前馈 NN、Random Forest、Naïve Bayes** | - 基于 **HackAPrompt Playground** 数据集进行扩增<br>- 采用 5‑fold 交叉验证评估 | - 在检测准确率上相对基线提升 **约 8%**，证明传统机器学习在 **Prompt Injection** 场景仍具竞争力 |
| **[13]** | - 构建 **Microsoft Graph 权限语料库**<br>- 使用 **LLM（如 GPT‑4/Claude）** 生成 **风险评分**<br>- 实时检测引擎结合 **规则+LLM** | - 通过 **真实 OAuth consent** 流量验证检测率 | - 展示 **LLM 赋能的权限风险评估** 能在 **低误报** 前提下捕获恶意 OAuth 应用 |

### 1.4 发展趋势  
- **细粒度标注 + 语义标签** 正在成为供应链安全数据集的标配，未来可能扩展到 **JavaScript、Rust、Go** 等语言。  
- **跨模型解释**：利用 **代码表示学习**（CodeBERT、GraphCodeBERT）对恶意指示进行 **自动抽取**，提升检测可扩展性。  
- **主动防御**：结合 **runtime** 监控（如后文的 RunPBA）与 **静态** 细粒度分析，可形成 **端到端防护**。

---

## 2️⃣ LLM 及 Prompt‑Injection 防御  

### 2️⃣ 代表性工作  
- **[4]**（已在第 1 节出现）  
- **[5] “ceLLMate: Sandboxing Browser AI Agents”**  
- **[8] “One Leak Away: How Pretrained Model Exposure Amplifies Jailbreak Risks in Finetuned LLMs”**  
- **[9] “CODE ACROSTIC: Robust Watermarking for Code Generation”**  
- **[14] “Auto‑Tuning Safety Guardrails for Black‑Box Large Language Models”**  

### 2️⃣ 共性分析  
1. **防御目标统一**：针对 **Prompt Injection / Jailbreak / 盗用** 三类威胁，均尝试在 **模型输入/输出层** 加入 **可检测或可限制** 的机制。  
2. **“可解释+可度量”**：  
   - **[5]** 通过 **HTTP 层** 沙箱实现 **动作可审计**（所有 UI 触发最终映射到网络请求），提供 **延迟 7.25–15%** 的低开销防护。  
   - **[9]** 采用 **Cue List** 区分低/高熵代码块，在高熵区植入 **acrostic** 水印，使其对 **注释删除攻击** 具鲁棒性。  
   - **[14]** 将安全提示、过滤器视作 **超参数**，使用 **Optuna** 进行黑盒超参搜索，显著降低搜索成本（约 1/10 评估次数）。  
3. **攻击迁移研究**：**[8]** 通过白盒预训练模型与黑盒微调模型的对照实验，揭示 **“预训练泄露 → 微调继承”** 的风险，并提出 **Probe‑Guided Projection (PGP)** 攻击以系统性放大这种迁移。  

### 2️⃣ 论文亮点  

| 论文 | 方法创新 | 实验场景 | 关键结果 |
|------|----------|----------|----------|
| **[5] ceLLMate** | - **HTTP‑层沙箱** 替代 UI‑层细粒度策略<br>- **Browser Extension**，与任何 BUA（Browser‑Using Agent）兼容 | - 在 **WASP** 基准上检测 7 类 Prompt Injection<br>- 平均 **延迟 7.25–15%** | - 成功阻断全部已知注入攻击，展示 **agent‑agnostic** 防护思路 |
| **[8]** | - **Pretrain‑to‑Finetune Threat Model**<br>- **Representation‑level probing** 证明可转移 Prompt 在预训练隐藏层线性可分<br>- **PGP** 攻击利用 **线性投影** 加速迁移 | - 多家 LLM（Llama‑2, Mistral, OPT）及 5 种微调任务 | - 单次 PGP 攻击成功率提升 **≈ 30%** 相比传统黑盒攻击；显示 **预训练泄露** 的实际危害 |
| **[9] CODE ACROSTIC** | - **Cue List**：预定义高熵关键字列表，用于定位水印植入位置<br>- **Acrostic** 结构：在选定位置嵌入可检测的隐写信息 | - **HumanEval** 代码生成任务，比较 3 种现有水印方案 | - 在 **去除注释** 攻击下检测率 **保持 >80%**，显著优于对手（<40%） |
| **[14]** | - 将 **安全 Guardrail** 视作 **超参数空间**（系统提示、过滤器、分类器开关）<br>- 使用 **Optuna** 进行 **黑盒 Bayesian Optimization** | - 包括 **Malware generation**、**Jailbreak**、**Benign queries** 三大基准 | - 48 点网格搜索的 **最佳配置**，只需 **约 1/10** 评估次数即可找到同等或更优解，验证 **超参数化安全** 的可行性 |
| **[4]** | 同上，传统文本分类器 | - HackAPrompt 数据集 + 增强样本 | - 多模型综合 **F1 提升 8%**，表明 **传统 ML** 在 Prompt 检测仍具价值 |

### 2️⃣ 趋势解读  
- **防御向“系统层”迁移**：从单纯的 **Prompt 过滤** 向 **网络请求/系统调用层**（如 **[5]**）扩展，以实现 **跨 Agent** 通用防御。  
- **安全超参数化**：**[14]** 示范了把 **安全配置** 视作可自动调优的参数，预示未来 **“安全‑即‑配置”** 将成为黑盒 LLM 部署的标配。  
- **预训练安全审计**：**[8]** 的发现促使社区关注 **模型泄露风险**，并可能推动 **预训练模型的安全加固**（例如加入 **防泄露噪声、模型蒸馏安全版**）。  

---

## 3️⃣ 区块链共识与容错  

### 3.1 代表性工作  
- **[2] “Intelligent Adaptive Federated Byzantine Agreement for Robust Blockchain Consensus”**  

### 3.2 核心贡献  
1. **自适应 quorum slice 重新配置**：基于 **EigenTrust** 计算的 **信任分数** 与 **滑动窗口行为评估**，实时评估验证者的可靠性。  
2. **容错阈值提升**：在 **Stellar** 环境实验表明，系统在 **>62%** 验证者失联情况下仍保持活性，突破经典 FBA 的 **≈25%** 容错上限。  
3. **fallback 模式**：最低 **3 个验证者** 即可维持网络功能，表现出极高的 **弹性**。  

### 3.3 评估与意义  
- **实验平台**：真实 Stellar 网络模拟，结合 **网络分区**、**节点失效** 场景。  
- **对比**：相较于 **经典 FBA**、**PBFT**、**Raft**，Adaptive FBA 在 **可用性** 与 **安全性** 两项指标上均有显著提升。  
- **潜在应用**：可用于 **金融级公链**、**跨链桥** 等对 **高可用性** 有严苛要求的场景，提供 **下一代容错共识** 的参考实现。  

### 3.4 趋势  
- **动态信任评估** 正逐步取代静态 quorum 配置，未来可能结合 **机器学习预测** 与 **链下信誉服务**，实现更细粒度的 **自适应共识**。  

---

## 4️⃣ 前沿密码学范式  

### 4.1 代表性工作  
- **[3] “Cryptographic transformations over polyadic rings”**  

### 4.2 研究要点  
1. **多元环（Polyadic Ring）**： 将传统的二元加法/乘法推广为 **m‑ary 加法** 与 **n‑ary 乘法**，构建 **polyadic 整数**（对应普通整数的同余类）。  
2. **参数‑到‑元映射 Φ(a,b) = (m,n)**：该映射 **非单射、非满射且多值**，形成 **安全性的数学基石**——攻击者难以逆向推断对应的 arity。  
3. **两套加密方案**：  
   - **方案 1**：明文映射到 **加法元 arity mᵢ**，利用 **信号求和** 进行加密。  
   - **方案 2**：明文映射到 **环参数 aᵢ**，利用 **乘法元 arity nᵢ** 进行加密。  
4. **“Polyadic 量化”**：加解密过程产生 **多元方程组**，合法接收方凭借 **私钥（arity 组合）** 能快速求解，攻击者则面临 **组合爆炸** 的求解困难。  

### 4.3 贡献与前景  
- **理论创新**：首次把 **高元运算** 引入公钥密码学，为对抗基于 **二元结构** 的经典密码分析提供新思路。  
- **实现路径**：论文提供了 **算法流程** 与 **模拟实验**（未给出细节），为后续 **硬件实现** 与 **安全性证明** 打下基础。  
- **潜在应用**：适用于 **后量子密码**（对抗量子算法的结构依赖）、**隐私保护通信** 以及 **多方安全计算** 中的 **新型共享算子**。  

### 4.4 趋势  
- 随着 **量子威胁** 与 **密码学多样化** 的需求，**非传统代数结构**（如 **polyadic、hyper‑ring、non‑associative** 等）可能成为 **新一代密码学** 的重要研究方向。  

---

## 5️⃣ 硬件/嵌入式安全与可靠性  

### 5.1 代表性工作  
| 编号 | 论文 | 关注层面 |
|------|------|----------|
| **[6]** | RunPBA – Runtime attestation for microcontrollers with PACBTI | 微控制器运行时完整性 |
| **[10]** | Variable Record Table – Unified HW‑assisted Runtime Security | 通用硬件安全（内存安全 + CFI + 投机执行） |
| **[11]** | COBRA – Catastrophic Bit‑flip Reliability Analysis of State‑Space Models | SSM（Mamba）模型的位翻转攻击 |
| **[12]** | Hyperparameter Tuning‑Based Optimized Performance Analysis of ML Algorithms for NIDS | 软件层（机器学习）入侵检测 |
| **[15]** | Alpha‑Root – Cybersecurity Data Extraction from Common Crawl | 数据层（网络爬虫）安全数据构建 |

### 5.2 细分分析  

#### 5.2.1 运行时硬件防护 – RunPBA  
- **核心技术**：利用 **PACBTI**（Pointer Authentication Code + Branch Target Identification）扩展，嵌入 **Control‑flow 报文** 与 **完整性校验**，**无需额外硬件**（在 Arm Cortex‑M 上直接实现）。  
- **性能评估**：在 **CoreMark‑MIPS** 与 **Embedded‑Bench** 两套基准上，几何平均 **运行时开销** 分别为 **1 %**（指令层）与 **4.7 %**（功耗层），表现出 **极低的功耗/性能代价**。  
- **安全意义**：防护对象为 **控制流劫持**（如 ROP、JOP），对资源受限的 **IoT/工业控制** 系统尤为关键。

#### 5.2.2 统一硬件安全枢纽 – Variable Record Table (VRT)  
- **设计思路**：在硬件层实现 **三合一** 防护：  
  1. **空间内存安全**（buffer overflow）通过 **bounds metadata** 检查；  
  2. **后向控制流完整性**（CFI）通过 **control‑flow signatures**；  
  3. **投机执行攻击检测**（Spectre
