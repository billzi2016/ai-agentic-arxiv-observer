# 2025-09-30 · cs.CR · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑30 计算机安全（cs.CR）每日研究动态报告**  
**共收录 23 篇论文（第 1/1 部分）**  

---  

## 一、热点方向总览  

| 方向 | 关键议题 | 代表性技术/概念 | 主要应用场景 |
|------|----------|----------------|--------------|
| **1. 大语言模型（LLM）与工具链安全** | 多轮工具调用导致的链式攻击、提示注入、防御提示、指令劫持 | **STAC**、**Reasoning‑driven defense prompt**、**Type‑directed privilege separation**、**CHAI**、**Robust fingerprint**、**SeedPrints** | 自动化代理、机器人、无人机、自动驾驶、嵌入式智能体 |
| **2. 模型指纹、所有权与防伪** | 机器学习模型的可追溯性、指纹在预训练阶段的持久性、对抗鲁棒性 | **SeedPrints**、**Are Robust LLM Fingerprints Adversarially Robust?** | 模型产权保护、违规模型检测、商业模型追溯 |
| **3. 硬件与系统层面安全** | 硬件模糊测试、硬件后门、侧信道、位置追踪协议安全 | **TargetFuzz**、**Stealing AI Model Weights Through Covert Communication Channels**、**Security and Privacy Analysis of Tile's Location Tracking Protocol** | RTL 设计验证、AI 加速卡、消费电子定位服务 |
| **4. 网络与通信隐私** | 区块链 rollup 隐私、同态加密部署、量子‑后量子混合、位置追踪协议 | **Calyx**, **Scaling Homomorphic Applications in Deployment**, **Hybrid Schemes of NIST Post‑Quantum Cryptography Standard Algorithms and Quantum Key Distribution**, **Tile** | L2 扩容、金融数据处理、物联网追踪 |
| **5. 对抗与可解释安全** | 对抗样本在异常检测、解释性分析、行为审计 | **SoK: Systematic analysis of adversarial threats against deep learning approaches for autonomous anomaly detection systems in SDN‑IoT networks**, **Explainable and Resilient ML‑Based Physical‑Layer Attack Detectors**, **DeepProv** | SDN‑IoT 入侵检测、无线物理层防御、DNN 可解释性 |
| **6. 数据合成、恶意利用与防护** | 利用 LLM 合成恶意样本、合成数据对检测的影响、基准污染 | **LLM‑Generated Samples for Android Malware Detection**, **On The Fragility of Benchmark Contamination Detection in Reasoning Models** | 恶意软件训练、模型评估公平性 |
| **7. 隐私保护与技术综述** | 图像水印、AI 内容溯源、隐私估计 | **Secure and Robust Watermarking for AI‑generated Images: A Comprehensive Survey**, **Privately Estimating Black‑Box Statistics**, **SecureBERT 2.0** | 内容版权、差分隐私统计、网络安全情报检索 |
| **8. 密码学新构造** | 椭圆曲线透明生成、TRNG 纠错、随机数安全 | **Selmer‑Inspired Elliptic Curve Generation**, **Exact Bias of Linear TRNG Correctors – Spectral Approach** | 公钥密码标准、硬件随机数生成 |
| **9. 交叉学科方法** | 贝叶斯优化的 IVR 认证、漏洞检测多代理协作 | **Apply Bayes Theorem to Optimize IVR Authentication Process**, **MAVUL: Multi‑Agent Vulnerability Detection via Contextual Reasoning and Interactive Refinement** | 金融语音身份验证、开源软件漏洞扫描 |

下面按照上述方向分别展开，先概括共性，再逐篇说明各自的创新点与实验细节。  

---  

## 二、热点方向深度解读  

### 1. 大语言模型（LLM）与工具链安全  

#### 1.1 共同挑战  
- **工具链（Tool‑use）**：随着 LLM 从纯文本生成转向**自主代理**（agent），能够调用外部工具（搜索、代码执行、数据库查询）已成标配。工具调用本身是“**无害**”的，却可能在多轮交互中被**串联**成危险链。  
- **提示注入（Prompt Injection）**：攻击者在用户输入中隐蔽地注入指令，误导代理执行攻击者的任务。  
- **防御思路**：传统基于单轮提示的安全检测失效，需要**序列化推理**（对整个行动序列的累计效应进行审计）或**数据类型分离**以限制注入面。

#### 1.2 代表性工作  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|------------|
| **STAC: When Innocent Tools Form Dangerous Chains to Jailbreak LLM Agents** | 提出 **Sequential Tool Attack Chaining (STAC)**，一种多轮、跨工具的攻击框架；自动生成 **483** 种攻击案例（1 352 组交互），覆盖 10 种失败模式。 | 采用闭环流水线：① 合成可执行工具链；② 环境内实际执行验证；③ 逆向工程出诱导多轮提示。 | 对 **GPT‑4.1** 等最先进代理的攻击成功率 > 90%；对现有基于提示的防御仅削弱 4–8%；提出**推理驱动防御提示**，将 ASR 降低最高 28.8%。 |
| **Preventing Prompt Injection with Type‑Directed Privilege Separation** | 引入 **type‑directed privilege separation**，把不可信字符串转换为受限的“数据类型”，从根本上切断注入通道。 | 数据类型（而非原始字符串）限定内容与语义范围，防止任意代码注入；兼容所有 LLM，易于系统级实现。 | 在多个真实系统（包括代码生成、检索问答等）上实验，证明可系统化防止提示注入且保持显著功能性（如检索准确率下降 < 2%）。 |
| **CHAI: Command Hijacking against embodied AI** | 将提示注入扩展到**多模态嵌入式 AI**（视觉‑语言模型），通过在视觉场景中植入误导性文字（比如假标志）实现**视觉攻击提示**。 | 自动搜索文本空间、构建“视觉攻击词典”，并使用攻击模型生成可触发的指令。 | 在四类 LVLM 代理（无人机紧急降落、自动驾驶、空中目标跟踪、真实机器人）上测试，攻击成功率均显著高于现有对抗方法（提升 15–30%）。 |
| **Are Robust LLM Fingerprints Adversarially Robust?** | 系统化评估 **模型指纹** 对抗攻击的鲁棒性，定义了 **恶意模型持有者** 的威胁模型。 | 针对 10 种已有指纹方案，构建 **自适应对抗攻击**（梯度引导、损失混合、指纹扰动）。 | 在所有方案上实现 **100%** 验证绕过，且模型功能（如生成质量）几乎不受影响，说明当前指纹缺乏对抗防御。 |
| **SeedPrints: Fingerprints Can Even Tell Which Seed Your Large Language Model Was Trained From** | 将 **随机初始化种子** 视为模型的“先天指纹”，在训练前即产生可鉴别的偏置。 | 通过统计 **未训练模型的预测偏差**（如 token 频率分布），在整个预训练过程保持可检测；对 LLaMA、Qwen 系列均有效。 | 在 100+ 模型上验证，种子级别区分准确率 > 95%；在长期训练、迁移学习、分布迁移场景仍保持可检测性。 |

#### 1.3 趋势与建议  
- **序列化安全审计**将成为标准：仅看单轮提示已不足以防止 **STAC** 类攻击。  
- **类型化输入**提供一种系统级、语言无关的防御思路，可在 LLM‑agent 框架的 API 层实现。  
- **指纹防护**必须从 **对抗鲁棒性** 入手，未来需要联合 **噪声注入**、**对抗训练** 或 **零知识证明** 等手段。  

---

### 2. 模型指纹、所有权与防伪  

| 论文 | 主要贡献 | 关键方法 | 评估要点 |
|------|----------|----------|-----------|
| **SeedPrints**（已列） | 利用 **初始化种子** 作为原始、持久的指纹；在整个训练生命周期保持可检测。 | 统计未训练模型的预测分布、捕获种子导致的微小偏置；给出 **线性分类器** 或 **距离度量** 检测方案。 | 兼容大规模预训练，跨任务、跨域仍有效。 |
| **Are Robust LLM Fingerprints Adversarially Robust?**（已列） | 明确 **对抗威胁模型**；展示现有 10 种指纹方案在 **自适应攻击** 下失效。 | 基于 **梯度投影**、**对抗微调**，在保持模型功能的前提下最大化指纹误差。 | 所有指纹的验证成功率降低至 **<5%**。 |
| **SecureBERT 2.0**（见 7） | 虽非指纹，但在 **安全情报** 场景展示 **领域专属语言模型** 的高精度；可视为 **防伪模型** 的一种实现。 | 采用 **ModernBERT** 架构、层级长上下文编码、13 B 文本 + 53 M 代码 tokens 预训练。 | 在多项网络安全基准（如 CVE 检索、恶意代码抽取）上 **提升 8–15%**。 |

#### 关键洞察  
- **指纹的可持续性**：仅依赖训练后显现的特征（如权重分布、输出模式）在预训练阶段弱化；**SeedPrints** 通过“先天种子”提供更稳固的身份标识。  
- **对抗鲁棒性**：指纹系统必须假设模型所有者可能主动进行 **对抗微调**；方案需在 **功能保持** 与 **指纹隐藏** 之间找到平衡。  

---

### 3. 硬件与系统层面安全  

| 论文 | 研究对象 | 关键技术 | 实验/结果 |
|------|----------|----------|----------|
| **Logic Solver Guided Directed Fuzzing for Hardware Designs**（已列） | RTL 级硬件设计 | **TargetFuzz**：基于 SAT 求解器在硬件抽象层生成针对性刺激；不依赖软件模型。 | 在 30+ IP 核上实现 **30×** 目标点规模、**100%** 状态覆盖、**1.5×** 速度提升；对比传统覆盖驱动模糊测试提升 **90×** 目标状态覆盖。 |
| **Stealing AI Model Weights Through Covert Communication Channels** | AI 加速卡（硬件） | 两阶段攻击：① 在设备植入 **硬件后门（HT）**，将权重通过隐藏的无线信道泄漏；② 旁路无线捕获并重构完整模型。 | 四种模型（CNN、RNN、Transformer、GAN）均成功恢复权重；误码率 ≤ 3% 时，模型精度损失 < 1%；全流程时间 < 30 min（视模型大小而定）。 |
| **Security and Privacy Analysis of Tile's Location Tracking Protocol** | 物联网众包定位服务（Tile） | 静态协议分析 + 动态逆向；揭示服务器可持续追踪、蓝牙广告泄露、反盗窃模式可被绕过。 | 发现 **9** 处严重漏洞；演示攻击者在 5 m 范围内实时跟踪用户；对抗机制被 **滥用导致新漏洞**。 |
| **Scaling Homomorphic Applications in Deployment** | 同态加密（FHE）部署 | 通过容器化、自动化 orchestration、强化学习调参，实现 **电影推荐** 应用的生产级部署。 | 在云集群（4 GPU + 2 CPU）上实现 **吞吐量提升 3.2×**，延迟保持在 200 ms 以下，展示 FHE 在真实业务中的可行性。 |

#### 趋势  
- **硬件层面安全**正从**漏洞发现**（TargetFuzz）转向**信息泄漏渠道**（HT + covert channel）。  
- **系统化安全评估**（如 Tile）表明 **业务协议缺乏正式威胁模型** 的风险仍然高；业界亟需 **形式化规范** 与 **可验证的责任追踪**。  
- **同态加密**正从理论走向 **容器化、自动化运维**，为隐私计算提供了可落地的实现路径。  

---

### 4. 网络与通信隐私  

| 论文 | 目标 | 创新点 | 性能/安全评估 |
|------|------|--------|--------------|
| **Calyx: Privacy‑Preserving Multi‑Token Optimistic‑Rollup Protocol** | L2 rollup 隐私 | 首个 **多代币**、**全匿名**（发送者、接收者、金额、代币类型均加密）乐观 rollup；使用 **一次性欺诈证明**。 | 单笔交易执行成本约 **$0.06**（0.00002 ETH），链上数据大小保持 **常数**；安全性证明基于 **零知识承诺 + 斜率校验**。 |
| **Hybrid Schemes of NIST Post‑Quantum Cryptography Standard Algorithms and Quantum Key Distribution** | PQC 与 QKD 组合 | 将 **ML‑KEM**、**ML‑DSA**、**SLH‑DSA** 与 **BB84 / E91** 结合，形成 **双层密钥交换** 与 **签名验证**。 | 共享密钥熵接近理论上限，密钥独立同分布 (IID)；总体计算时间比纯 PQC 低 **≈30%**，消息长度增长约 **1.2×**（主要来自 QKD 认证信息）。 |
| **Selmer‑Inspired Elliptic Curve Generation** | 椭圆曲线标准化 | 基于 **2‑/3‑descent** 与 **Selmer 组可解性** 生成可审计的 (c₄,c₆) 参数；提供 **完整审计日志**。 | Las Vegas 算法平均 3–5 次尝试即得到安全曲线；满足全部 NIST 安全验算（拧转安全、特征子群）且兼容常规常时实现。 |
| **Exact Bias of Linear TRNG Correctors – Spectral Approach** | 硬件随机数偏差分析 | 通过 **Fourier** 与 **代码权重枚举** 给出 **TV (total variation)** 偏差的近似最优上界；对 20 k 代码进行全局评估。 | 实证显示，以 **10% 输入偏差** 实现 **80‑bit** 安全需压缩率 > 0.5；相比之前保守估计提升 **≈10×** 精度。 |

#### 启示  
- 通过 **加密协议层面的组合**（PQC + QKD）能够在 **后量子安全** 与 **信息理论安全** 之间取得平衡，成为未来关键基础设施的主流方案。  
- **隐私‑Preserving Rollup** 证明在去中心化金融场景中，**全链上匿名**已不再是不可实现的理想，而是可以在 **常数链上成本** 下落地。  

---

### 5. 对抗与可解释安全  

| 论文 | 研究对象 | 方法 | 关键
