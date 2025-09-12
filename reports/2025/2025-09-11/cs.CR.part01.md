# 2025-09-11 · cs.CR · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑11 cs.CR（计算与信息安全）当日研究动态报告**  
（共 24 篇论文，按研究主题进行归类、概括与评析）

---

## Ⅰ 报告概览

本日提交的 24 篇论文集中展现了**四大热点**：

1. **隐私保护与安全推理** – 通过硬件可信执行环境（TEE）、差分隐私（DP）、同态加密（HE）以及零知识证明（ZKP）等技术，在大模型、图神经网络、分布式学习与物联网通信中实现“数据不泄漏、模型仍可用”。  
2. **大语言模型（LLM）安全、版权与攻击** – 研究 LLM 水印的脆弱性、提示/种子窃取的攻击链路，并给出相应的防御或评估工具。  
3. **自动化渗透测试、漏洞挖掘与攻击面评估** – 包括面向 IoT 设备的协议模糊测试、真实世界渗透测试基准、以及对常见协议实现（SSH、BLE）的安全审计。  
4. **数据集、可视化与研究伦理** – 提供新型数据收集、标注与评估方法；推出安全可视化平台；并对计算安全研究的伦理实践进行系统回顾。

每个方向下面均给出**代表性工作**的核心贡献、技术要点、实验对象以及对未来研究的启示。以下内容力求在不自行推断的前提下，最大限度提炼摘要信息，并兼顾非专业读者的可理解性。

---

## Ⅱ 热点一：隐私保护与安全推理  

### 1. 代表性工作概览  

| 编号 | 论文标题 | 关键技术 | 主要贡献 |
|------|-----------|----------|----------|
| **[1]** | *Beyond Tag Collision: Cluster‑based Memory Management for Tag‑based Sanitizers* | ClusterTag（基于簇的内存分配器）+ 堆随机化 | 通过把内存对象划分为独立簇、在簇间引入随机地址间隔，显著降低 tag‑collision（标签冲突）导致的误报/漏报，且对 HWASan 等 tag‑based sanitizer 的性能影响 < 1%。 |
| **[2]** | *Towards Confidential and Efficient LLM Inference with Dual Privacy Protection* | TEE（CPU 可信执行环境）+ Differential Privacy（DP）+ Report‑Noisy‑Max | 将模型的嵌入层放在客户端 TEE，后续层在 GPU 上执行；改进 DP 机制在保护输入隐私的同时仅轻微降低 LLM 生成质量。 |
| **[3]** | *DP‑FedLoRA: Privacy‑Enhanced Federated Fine‑Tuning for On‑Device Large Language Models* | LoRA（低秩适配）+ DP（高斯噪声）+ 联邦学习 | 在每个设备上对 LoRA 参数进行梯度裁剪 & 加噪，实现 ($\epsilon$, $\delta$)‑DP；提供无偏估计与方差上界的理论分析，实验显示在多个基准上兼具性能与强隐私。 |
| **[4]** | *AgriSentinel: Privacy‑Enhanced Embedded‑LLM Crop Disease Alerting System* | 差分隐私 + 轻量化 CNN 分类模型 + On‑device LLM | 在移动端完成作物病害图像分类并通过 DP 保护图片隐私；嵌入微调 LLM 为农户提供基于知识库的可执行建议，兼顾准确率与实用性。 |
| **[5]** | *CryptGNN: Enabling Secure Inference for Graph Neural Networks* | SMPC（多方安全计算）+ 任意 P‑方安全模型 | 对 GNN 的消息传递与特征变换层使用分布式 SMPC，兼容任意数量的参与方且不依赖可信服务器；在 P‑1 方共谋时仍可保密。 |
| **[14]** | *ENSI: Efficient Non‑Interactive Secure Inference for Large Language Models* | 同态加密（CKKS）+ BitNet（轻量 LLM）+ RMSNorm + Sigmoid‑Attention | 通过编码优化将 CKKS 与 BitNet 融合，实现非交互式加密推理；提出在 HE 下使用 sigmoid‑attention 替代 softmax，并把 bootstrapping 融入 RMSNorm，矩阵乘 8×加速、softmax 2.6×加速。 |
| **[19]** | *ZORRO: Zero‑Knowledge Robustness and Privacy for Split Learning* | 零知识证明（ZKP）+ 频域模型检查 | 客户端在本地执行防御算法并生成 ZKP，以证明所提交的中间梯度/模型片段未被篡改；在多种攻击下将攻击成功率压至 < 6%，额外开销 < 10 s。 |
| **[24]** | *Multi‑channel secure communication framework for wireless IoT (MCSC‑WoT)* | 动态信道跳变 + 高效密码协议（AES/ECIES） | 将多信道跳变与轻量化密码协议深度耦合，提升 IoT/WoT 环境下的包投递率、时延与能效；相较于传统 FHSS 与单信道 AES，错误率更低、抗 MITM、jamming、重放能力更强。 |

### 2. 关键技术趋势解读  

| 趋势 | 解释（面向非专业读者） |
|------|------------------------|
| **硬件‑TEE + 差分隐私双保险** | 通过把最敏感的模型参数（如嵌入层）放在本地安全芯片执行，防止 GPU 端的侧信道泄露；再在数据上加入噪声（DP）确保即使攻击者获取了模型输出，也难以逆推出原始输入。 |
| **轻量化模型 + 同态加密协同设计** | 同态加密允许在密文上直接做加法/乘法运算，但运算量巨大。作者们把 **轻量 LLM（BitNet）** 与 **CKKS** 编码方式共同优化，使得加密推理在 CPU 上可接受；同时用 **sigmoid‑attention** 取代 **softmax**（后者在 HE 下极难实现），以保持自然语言模型的预测质量。 |
| **差分隐私在联邦微调的细粒度落地** | LoRA 只调节少量矩阵，使得每轮上传的模型差分化后噪声幅度可以控制在可接受范围；论文提供了 **无偏估计** 与 **方差上界** 的理论保障，让业界对隐私预算的选取更有依据。 |
| **零知识证明用于分布式学习防御** | 在 Split Learning 场景，客户端往往是最薄弱的环节。ZORRO 让每个客户端在本地执行防御（如梯度裁剪、异常检测），并通过 **交互式 ZKP** 向服务器证明其“干净”。这相当于让服务器在不信任客户端的情况下，仍能验证其行为合规。 |
| **多信道 + 轻量密码降低 IoT 能耗** | 传统的单信道加密要么消耗太多能量，要么安全性不足。MCSC‑WoT 通过 **动态信道跳变**（即时切换无线频段）并配合 **AES/ECIES**，在保证加密强度的同时，显著降低同步开销，使得资源受限的传感器节点也能安全通信。 |
| **内存 tag‑collision 的系统级解决方案** | Tag‑based sanitizer 通过在指针上贴“小标签”来检测内存错误，但标签空间有限导致冲突。ClusterTag 把对象分簇、在簇间加入随机间隔，既降低冲突概率，又不让系统性能受影响。 |

### 3. 对未来研究的启示  

* **协同设计**：安全协议不再是事后叠加，而是和模型架构、硬件特性同步设计（如 ENSI、ZORRO）。  
* **性能‑安全平衡的可量化指标**：ClusterTag 用 **最小/平均/不可预测性** 三个距离度量 tag‑collision；ENSI 报告 **矩阵乘 8×、softmax 2.6×** 加速；这类细粒度评估将成为论文标准。  
* **端到端隐私链路**：从数据采集（AgriSentinel）→模型训练（DP‑FedLoRA）→推理部署（CMIF、ENSI）形成闭环，提示业界需要统一的 **隐私预算管理** 与 **安全审计框架**。  

---

## Ⅲ 热点二：LLM 安全、版权与攻击  

### 1. 代表性工作概览  

| 编号 | 论文标题 | 研究对象 | 攻击/防御核心 | 评价与实验 |
|------|-----------|----------|---------------|------------|
| **[6]** | *Character‑Level Perturbations Disrupt LLM Watermarks* | LLM 水印（文本） | 利用字符层面的 **typos、swap、homoglyph** 等扰动破坏分词，进而削弱水印检测；提出基于 **遗传算法 (GA)** 的导向攻击 | 在最严格的“有限查询”威胁模型下，GA 能显著提升水印去除率；证明任何固定防御均可被特制扰动规避。 |
| **[21]** | *MarkDiffusion: An Open‑Source Toolkit for Generative Watermarking of Latent Diffusion Models* | 扩散模型（图像） | 提供统一的 **watermark embedding / extraction** 框架，包含 24 种检测工具的评估管线 | 开源工具旨在降低研究者实现水印的门槛，促进 “可检测、可视化、可评估” 三位一体的水印生态。 |
| **[23]** | *The Coding Limits of Robust Watermarking for Generative Models* | 理论层面的 **zero‑bit tamper‑detection code**（通用水印抽象） | 给出 **1‑q⁻¹** 的符号篡改上限（如二进制模型超过 50% 改动即不可检测），并提供信息论构造实现该上限 | 实验在 ICLR 2025 的图像水印上验证：裁剪/缩放可轻易破坏约半数的隐藏位，证实理论界限在真实系统中可达。 |
| **[15]** | *Prompt Pirates Need a Map: Stealing Seeds helps Stealing Prompts* | Diffusion 模型的 **prompt + seed**（生成图像的种子） | 发现 PyTorch 在 CPU 上的种子空间仅 $2^{32}$，可 **暴力枚举**；开发 **SeedSnitch** 快速恢复种子；基于恢复的 seed，使用 **遗传算法 (PromptPirate)** 攻击提示，提升 LPIPS 相似度 8‑11% | 同时提供 **不使用 seed 的防御**（如限制种子范围或使用随机噪声源），展示了从底层实现漏洞到高级攻击的完整链路。 |

### 2. 核心技术与安全发现  

| 技术点 | 说明 |
|--------|------|
| **字符层扰动的高效性** | 相较于直接修改 token，字符级改动会改变 **分词器的输出**，一次编辑可能影响多个 token，导致水印检测器失效。 |
| **遗传算法 (GA) 引导的攻击** | 通过把水印检测器的输出作为适应度函数，GA 在黑盒查询限制下仍能搜索到高破坏性的字符扰动组合。 |
| **水印理论极限** | 对任意字母表大小 $q$，若攻击者能修改 > $1-1/q$ 的符号，**无论算法多复杂**都无法保证检测到篡改；这为设计 “可容错” 水印提供了上限参考。 |
| **种子空间泄露** | PyTorch 限制种子为 32 位整数，使得**暴力搜索**在数小时内即可完成，进一步说明 **实现细节**（如随机数生成器）也是版权安全的薄弱环节。 |
| **开源评估工具** | MarkDiffusion 为水印研究提供了 **统一的实现、可视化、自动评估** 环境，降低了重复实验的成本，也方便对新攻击/防御进行标准化比较。 |

### 3. 趋势与未来方向  

* **从“检测”转向“可证伪”**：水印仅在检测时有效，若攻击者能够在生成阶段就破坏水印（如字符扰动、种子恢复），检测失效。因此，需要 **可验证不被篡改的标记**（例如基于密码学的不可伪造签名、零知识证明）而非单纯的信号嵌入。  
* **实现层安全审计**：本次发现的 **种子限制** 与 **
