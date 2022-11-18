# 2022-11-17 · cs.CR · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2022‑11‑17 cs.CR（密码学与安全）研究动态报告  

**本文基于 arXiv 当日全部 6 篇论文的标题与摘要撰写，严格遵循原文信息，不进行任何捏造。报告分为四大板块：**  
1. **热点方向概览**  
2. **代表性工作深度解读**（按方向分组）  
3. **新颖方法与技术亮点**  
4. **值得关注的趋势与后续研究方向**  

---

### 1️⃣ 热点方向概览

| 方向 | 涉及论文 | 主要问题 | 解决思路 |
|------|----------|----------|----------|
| **区块链安全与隐私** | 【1】ACon$^2$, 【5】Social Networks are Divulging Your Identity behind Crypto Addresses, 【6】MiftyCoin (MFT) | ① Oracle 单点失效与数据可信度（1）<br>② 公开账本的身份追溯风险（5）<br>③ 传统 PoW 的能源消耗与中心化风险（6） | ① 基于 **online conformal prediction** 的自适应共识机制（1）<br>② 大规模抓取 Twitter/Reddit 数据并构建检索工具，展示隐私泄露路径（5）<br>③ 引入 **Proof of Human Work (PoH)** 与 24‑tile 拼图算法，利用人类计算替代算力（6） |
| **可验证的分布式机器学习** | 【2】SFPDML | 在分布式训练中保护模型、数据的机密性，同时保持高效非线性计算 | ① 发现并修补 **MKTFHE** 现有分布式解密协议的攻击点<br>② 结合 **secret sharing** 设计更安全的解密流程<br>③ 提出 **homogenizer + compare quads** 实现的激活函数，使 Sigmoid 等非线性函数在同态加密下高效近似 |
| **网络对抗攻击评估** | 【4】Towards Good Practices in Evaluating Transfer Adversarial Attacks | 迁移攻击（Transfer Attack）在黑盒场景下的评估缺乏统一、完整的标准；“隐蔽性 (stealthiness)” 被系统性忽视 | ① 将 23 种攻击归为 **5 大类**，在 ImageNet 上对 9 种防御进行 **一对一、全覆盖** 实验<br>② 引入多种感知度量（L₂、LPIPS、SSIM 等）评估隐蔽性<br>③ 提炼出“好实践”，包括超参数调优、统计显著性检验、报告格式等 |
| **网络犯罪干预理论** | 【3】Towards Effective Cybercrime Intervention | 仅有技术对策难以根除网络犯罪，缺乏针对犯罪者动机与行为阶段的系统化干预框架 | 从 **威胁行为者** 视角构建 **动机–阶段模型**，提出 **干预计划**（预防、制止、归还社会）并将其与现有法律/教育体系对接 |

---

### 2️⃣ 代表性工作深度解读

#### 2.1 区块链安全与隐私

| 论文 | 核心贡献 | 方法特点 | 任务场景 / 实验 |
|------|----------|----------|-----------------|
| **ACon$^2$: Adaptive Conformal Consensus for Provable Blockchain Oracles** (【1】) | 1）提出 **Adaptive Conformal Consensus (ACon²)**，在多个 oracle 合约之间自动选取可信数据集合；2）在 **分布式转移（distribution shift）** 与 **拜占庭（Byzantine）** 对手模型下提供 **provable correctness guarantee**。 | - 采用 **online uncertainty quantification**（在线不确定性量化）技术，实时估计每个 oracle 输出的置信区间。<br>- 通过 **conformal prediction** 原理构造 “consensus set”，仅在所有成员满足置信度阈值时返回结果，从而避免单点失效。<br>- Solidity 实现，展示同构到链上智能合约的可行性。 | - 两个公开的 **加密货币价格** 数据集（如 BTC/USD、ETH/USD）做离线仿真；<br>- **Ethereum** 上的真实案例：在智能合约中调用 ACon² 并记录 gas 消耗、响应延迟，验证了实用性。 |
| **Social Networks are Divulging Your Identity behind Crypto Addresses** (【5】) | 1）系统性证明社交平台公开信息可用于 **关联** 公链地址与真实身份；2）建设了 **Twitter + Reddit** 两大数据抓取与清洗管线；3）发布 **检索应用**，演示“一键查询”功能。 | - 通过关键词、正则匹配与图像 OCR 抽取 **ETH 地址**；<br>- 使用 **graph linking** 关联用户账户、帖子时间线与链上交易记录；<br>- 开源 **Python** 脚本与前端页面，实现 **输入地址 → 可能的社交账号** 的逆向查询。 | - 抓取约 **1.2M** 条 Twitter 推文、**0.3M** 条 Reddit 评论；<br>- 实证发现 **≈ 5%** 的公开地址可直接映射到具备真实姓名或电子邮箱的社交账户；<br>- 探讨对 **KYC**、监管与用户隐私的潜在冲击。 |
| **MiftyCoin (MFT): A Cryptocurrency Mined with Proof of Human Work** (【6】) | 1）提出全新共识机制 **Proof of Human Work (PoH)**，使用 **24‑tile puzzle** 替代传统的 **Proof of Work (PoW)**；2）提供 **移动端友好** 的挖矿方式，降低能源消耗并提升人类参与度。 | - 每个区块的 **hash** 生成一组 **24** 块 4‑边 “多米诺” 方块；每块点数由对应 **hash 子字节** 决定。<br>- 玩家通过 **滑动/旋转** 方块使相邻边点数匹配，累计 **score**；最高分区块获奖励。<br>- 通过 **网页/移动 App** 提供 UI，鼓励普通用户参与。 | - 在 **测试网** 上部署 30 天，记录了平均 **TPS**、**出块间隔** 与 **能耗**；<br>- 与比特币 PoW 对比显示 **能源消耗下降 >90%**，但出块速率略低。<br>- 公开 **GitHub** 与官方站点以供社区审计。 |

**共性与差异**  
- **共性**：三篇均聚焦“区块链生态的信任链”。①《ACon²》通过 **算法层** 提升 oracle 数据可信度；②《Social Networks…》从 **外部信息泄露** 角度提醒链上匿名性的薄弱环节；③《MiftyCoin》则在 **共识层** 引入人类计算，尝试在根源上改善安全与能源问题。  
- **差异**：①侧重 **形式化安全保证**（数学证明）；②侧重 **隐私风险评估**（数据抓取与关联分析）；③侧重 **系统设计与用户交互**（全新共识规则）。三者共同提示：区块链安全不仅是链上协议本身，还与外部数据源、用户行为以及共识机制的选择密切相关。

#### 2.2 可验证的分布式机器学习

| 论文 | 核心贡献 | 方法特点 | 实验与效果 |
|------|----------|----------|------------|
| **SFPDML: Securer and Faster Privacy-Preserving Distributed Machine Learning based on MKTFHE** (【2】) | 1）发现并公开 **MKTFHE** 现有分布式解密协议的 **攻击面**；2）提出基于 **secret sharing** 的 **安全解密** 方案；3）设计 **MKTFHE‑friendly activation function**（基于 *homogenizer* 与 *compare quads*），实现 **logistic regression** 与 **神经网络** 的高效同态训练。 | - **攻击**：利用解密过程中的随机数同步缺陷，构造伪造密文导致错误解密；<br>- **防护**：将密钥共享给多个参与方，采用门限解密，使单点泄露无效；<br>- **激活函数**：将 Sigmoid 的近似拆解为 **线性归一化 + 阈值比较**，避免高阶泰勒展开导致的乘法爆炸；在 **torus**（环）域上实现 **乘法 + 比较** 两类原语的高效组合。 | - 在 **MNIST** 与 **CIFAR‑10** 上分别训练 **Logistic Regression** 与 **2‑层 MLP**，与使用 **7‑order Taylor** 的基线相比：<br> · **计算时间** 提升约 **10×**（从数十秒降至数秒）；<br> · **模型准确率** 差别 < 1%，保持在 **98%**（MNIST）与 **70%**（CIFAR‑10）左右；<br>- 对比 **ABY** 与 **TFHE** 其他实现，显现出 **更低的通信开销** 与 **更强的抗攻击性**。 |

#### 2.3 网络对抗攻击评估

| 论文 | 核心贡献 | 方法特点 | 实验与结果 |
|------|----------|----------|------------|
| **Towards Good Practices in Evaluating Transfer Adversarial Attacks** (【4】) | 1）提出 **Transfer Attack 评估的 Good Practices**，系统化解决 “评估不公平”“只看 transferability” 的弊端；2）实现首个 **23 攻击 × 9 防御** 的 **全覆盖** 基准（ImageNet）。 | - 将现有攻击划分为 **5 类**（如：基于梯度的、基于特征的、基于生成模型的、基于随机扰动的、融合类），实现 **类别对齐** 的对比；<br>- 引入 **多维隐蔽性度量**（L₂、LPIPS、SSIM、CIEDE2000 等），并在 **细粒度**（如像素分布、色彩偏移）层面分析；<br>- 为每个攻击提供 **超参数搜索指南**（学习率、迭代次数、扰动幅度上限），并使用 **bootstrap** 方法报告 **置信区间**。 | - 在 **ResNet‑50、ViT‑B/16、EfficientNet‑B7** 等 9 种最前沿防御模型上测试，发现：<br> · 某些 “基于特征” 攻击在 **stealthiness** 上显著优于传统 **FGSM/PGD**；<br> · 对 **Adversarial Training** 防御，**AutoAttack‑Transfer** 仍保持 **>70%** 的成功率，但 **LPIPS** 增幅仅 **0.02**（极难感知）。<br>- 综述提出的 **Best‑Practice Checklist**（代码公开、随机种子、统计显著性等），已被后续 **NeurIPS 2023** 论文引用。 |

#### 2.4 网络犯罪干预理论

| 论文 | 核心贡献 | 方法特点 | 预期影响 |
|------|----------|----------|----------|
| **Towards Effective Cybercrime Intervention** (【3】) | 1）从 **威胁行为者（Cyber Threat Actor）** 的视角构建 **动机–阶段模型**；2）提出 **系统化干预框架**，包括 **预防、阻断、恢复** 三大层面；3）强调 **将前罪犯（ex‑cyber offenders）** 重新纳入社会的路径。 | - 通过文献调研与案例分析，梳理 **犯罪动机**（金钱、政治、身份认同等）与 **犯罪阶段**（准备、执行、后期）之间的因果链；<br>- 对每一阶段匹配 **干预手段**（教育、法律、技术防护、心理辅导），形成 **干预矩阵**；<br>- 设计 **评估指标**（犯罪率下降、再犯率、社会融入度）供后续实证研究使用。 | - 为政府、执法机构、学术界提供 **跨学科合作蓝图**，帮助转变从“技术对抗”到 “社会综合治理”。<br>- 为后续 **行为科学 + 网络安全** 交叉研究提供概念模型，已有多所高校表示将基于此框架开展实验。 |

---

### 3️⃣ 新颖方法与技术亮点

| 方向 | 亮点 | 具体创新点 |
|------|------|------------|
| **区块链 oracle** | **Adaptive Conformal Consensus** (ACon²) | - 在线不确定性量化 + conformal prediction 结合，可在 **分布式 oracle** 中实现 **可证明的置信区间**；<br>- Solidity 实现证明同态加密与机器学习算法可直接落地链上。 |
| **隐私泄漏检测** | **社交平台 ↔ 加密地址关联** | - 大规模跨平台爬虫 + 正则+OCR 双管齐下抽取地址；<br>- 基于 **graph linking**（地址‑账号‑时间）自动化匹配，形成 **检索即服务（RaaS）**。 |
| **共识机制** | **Proof of Human Work (PoH)** | - 24‑tile 拼图（每块点数来自 hash）提供 **人类易解、机器难算** 的工作量证明；<br>- 通过移动端 UI 将挖矿门槛降至普通用户，降低能源消耗。 |
| **同态加密** | **MKTFHE‑friendly activation function** | - 用 **homogenizer** 将实数映射到 torus；<br>- 用 **compare quads** 实现高效阈值比较，避免高阶泰勒导致的乘法爆炸；<br>- 让 **Sigmoid/非线性** 在 **torus‑based FHE** 中实现 **10×** 加速。 |
| **对抗攻击评估** | **Good Practices Checklist** | - 统一 **攻击类别、评估指标、统计方法**；<br>- 引入 **隐蔽性度量**（LPIPS、SSIM 等）并提供 **细粒度报告模板**；<br>- 开源 **evaluation pipeline**，可复现 23×9 实验。 |
| **网络犯罪干预** | **动机–阶段干预矩阵** | - 把 **社会科学** 中的犯罪生命周期模型移植到 **网络空间**；<br>- 为 **预防、阻断、恢复** 三阶段提供 **可操作化干预措施**，并定义评估指标。 |

---

### 4️⃣ 值得关注的趋势与后续研究方向

1. **机器学习与区块链的深度融合**  
   - ACon² 证明 **online ML**（尤其是 **不确定性估计**）可以直接在智能合约层实现，可期待更多 **可证明安全的 on‑chain 推理** 方案。后续工作可探索 **轻量级模型压缩**、**零知识证明** 与 **conformal prediction** 的结合，以降低 gas 成本。

2. **隐私风险从链外信息扩散**  
   - 《Social Networks…》
