# 2026-05-08 · cs.CR · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑08  cs.CR 研究动态报告**  
（共 35 篇论文，覆盖 AI 隐私、供应链安全、硬件根信任、网络欺诈检测、大模型安全评估、合规审计、可信执行等多个细分方向）

---

## 1. 当日热点概览

| 热点方向 | 涉及论文（篇号） | 关键议题 |
|----------|-------------------|----------|
| **① AI 模型隐私与对抗安全** | 1、4、11、13、24、28 | ① Vision‑Language‑Action（VLA）模型的成员推断攻击<br>② 音频数字签名与水印（APC）<br>③ LLM 输出水印破坏（Vaporizer）<br>④ 跨模态后门（MLLM）<br>⑤ 采样层后门（SeedHijack）与 QRNG 防御<br>⑥ 基于不确定性的恶意软件检测（MAGMA） |
| **② 软件供应链与 CI/CD 安全** | 2、14、19、26、27 | ① GitHub Actions 中的 Agentic Workflow Injection（AWI）<br>② LLM 驱动的安全政策合规评估（PROPARAG）<br>③ 安全 DSL 与代码分析器映射（SecLan）<br>④ 可证明构建系统 Kettle<br>⑤ 提示优化的 LLM 代码安全审计（SecureForge） |
| **③ 硬件根信任、PUF 与边缘安全** | 3、6、12、15、30 | ① TENNOR：双盲稀疏训练 + LSH 检索<br>② 开放集合 PUF 认证框架（OpenGAN）<br>③ Chiplet 间侧信道攻击<br>④ IEC 61850 Sampled‑Values 伪造攻击与防御<br>⑤ 全二进制静态翻译（Elevator） |
| **④ 网络与平台组织性欺诈检测** | 7、16、18、31 | ① 弱信号结构放大（Fraudster’s Trilemma）<br>② GESR：基于局部结构的边语义重构<br>③ GRASP：自监督图异常检测<br>④ 持久内存攻击防御层次分析 |
| **⑤ 大模型安全评估、后门、偏差、Jailbreak** | 10、20、22、23、35 | ① 多代理仿真 Insider 检测（HBEE）<br>② LLM 攻击偏差基准（CyBiasBench）<br>③ 多示例 Jailbreak 缓解（SafeEnd）<br>④ 浏览器代理中期劫持（WebTrap）<br>⑤ 子代理继承攻击模型 |
| **⑥ 自动化合规、审计与标准** | 14、25、33 | ① PROPARAG 自动化政策‑控制映射<br>② 安全警报筛选与疲劳缓解 Survey<br>③ SL5 AI 安全级别标准草案 |
| **⑦ 可信执行、跨平台移植、实时加密** | 17、34 | ① CCX：在 Arm CCA 上运行未修改 SGX 应用<br>② HEART：基于混沌加密的 ECG 实时传输 |
| **⑧ 多模态、视频与媒体取证** | 8、9、29 | ① Wi‑Fi 安全训练靶场架构<br>② Honeywell 视频文件系统取证<br>③ Telegram 视频盗版生态系统与检测框架（Anti‑RIP） |

> **总体趋势**：从单纯的模型层安全向“系统‑平台‑供应链”整体安全迁移；隐私攻击从语言模型扩展到视觉‑语言‑动作、音频、水印、采样等多模态；防御从“检测‑阻断”逐步加入硬件根信任、量子随机数、结构化图模型等跨层手段；科研社区愈发重视 **可复现基准、开源工具、自动化评估**（如 TaintAWI、PROPARAG、SecureForge、Anti‑RIP、CYBiasBench 等）。

---

## 2. 代表性工作分主题详细解读

### 2.1 AI 模型隐私与对抗安全

| 篇号 | 论文标题 | 核心贡献 | 方法亮点 | 实验场景/数据集 | 关键结果 |
|------|----------|----------|----------|----------------|----------|
| 1 | **Membership Inference Attacks on Vision‑Language‑Action Models** | 首次系统化研究 VLA 模型的成员推断攻击。提出样本级与轨迹级两种推断设定。 | 利用 token likelihood、可观察的动作错误、时序运动模式；覆盖黑盒、半黑盒、多访问模式。 | 多个 VLA 基准（如 ALFRED、Mini‑Behave）以及代表性 VLA 网络。 | 黑盒仅基于生成动作即可实现强推断，暴露真实部署机器人系统的严重隐私风险。 |
| 4 | **Asymmetric Phase Coding Audio Watermarking** | 设计 **APC**：训练‑免费、紧凑、可盲提取的音频数字签名。将 Ed25519、Reed‑Solomon、伪随机 STFT 相位选择、QIM 结合。 | 采用 64‑byte Ed25519 签名 + 纠错 + 结构化 QIM，支持多种压缩/低采样攻击。 | LibriSpeech 1000 条 10 s 片段，8 种常见音频压缩/剪切/重采样攻击。 | 7‑8 % 失真（PESQ≈3.02）下验证率 97.5%–98.3%，CPU 延迟仅数十毫秒。 |
| 11 | **Vaporizer: Breaking Watermarking Schemes for Large Language Model Outputs** | 系统评估当前主流 LLM 水印方案在 **语义保持攻击**（词汇替换、机器翻译、神经改写）下的可破坏性。 | 多种攻击链 + 语义保持指标（BERTScore、Flesch‑Reading‑Ease 等）。 | 对比多种公开水印实现（包括 OpenAI、Anthropic 等）；5000+ 条生成文本。 | 大多数水印均可在“合理努力”下被移除，提示现有水印仍缺乏坚实安全保障。 |
| 13 | **Cross‑Modal Backdoors in Multimodal Large Language Models** | 揭示 **connector**（轻量跨模态对齐层）成为跨模态后门入口。仅在单一模态上植入少量种子，即可在其他模态触发高成功率的后门。 | 将后门潜伏在 **latent region**，利用输入侧优化将任意模态输入推向该潜伏点；保持权重余弦相似度 ≥ 0.97。 | 实验使用 PandaGPT、NExT‑GPT 等主流 MLLM，攻击成功率在同模态 99.9%，跨模态 ≥ 95%。 | 现有防御（蒸馏、微调）均难以检测，强调模块化设计的安全盲点。 |
| 24 | **Seed Hijack: ... Quantum Random Number Defense** | 发现在 LLM **采样阶段**可通过控制 PRNG 种子实现后门注入，完全不改动 logits。 | 利用 deterministic PRNG 特性，直接控制 token 生成顺序；在 GPT‑2、对齐模型（RLHF）上均实现 99.6%–100% 注入成功。 | 540 次实验，9 种采样配置（Top‑k、Top‑p、温度等）。 | 提出基于 **硬件量子随机数生成器**（QRNG）的采样替代，防御开销极小（+0.6% 延迟、+7.7 MiB 内存），可在实际部署中即插即用。 |
| 28 | **MAGMA: Stochastic Consensus Multi‑Agent RAG for Robust Malware Detection** | 将检索增强生成（RAG）与 **不确定性度量** 结合，实现对结构化规避的鲁棒检测。 | 双流嵌入（汇编 + 伪码），提取 Decision‑Critical Functions；多实例随机一致性集成 → 计算 **Function Evidence Strength (FES)** 与 **Evidence Conflict Score (ECS)**。 | 大型恶意软件数据集（约 30k 样本），对比传统单流检测器。 | 检测率 98.4%，ECS 高时自动 “reject”，显著提升对新型混淆样本的容错能力。 |

**整体解读**  
- **攻击面多元化**：从传统的 logits、梯度信息扩展到 **动作轨迹**、**音频相位**、**采样序列**、**跨模态 latent** 等。  
- **防御向硬件根信任迁移**：如 QRNG、可信执行（见第 3 节），显示仅靠模型层防御不足。  
- **评估基准趋向公开**：VAPORIZER、APC、MAGMA 均提供完整代码、键、数据，促进复现与后续改进。

### 2.2 软件供应链、CI/CD 与自动化合规

| 篇号 | 论文标题 | 核心贡献 | 方法亮点 | 实验对象 | 关键结果 |
|------|----------|----------|----------|----------|----------|
| 2 | **Demystifying and Detecting Agentic Workflow Injection Vulnerabilities in GitHub Actions** | 首次定义 **Agentic Workflow Injection (AWI)**，并在实际 GitHub 仓库中量化。 | 抽象出 **Prompt‑to‑Agent (P2A)** 与 **Prompt‑to‑Script (P2S)** 两大路径；构建 **TaintAWI** 静态污点分析工具。 | 13 392 条真实 agentic workflow（10 792 仓库），共 1 033 种 AI‑assisted Action。 | 检测出 519 处潜在 AWI，其中 496 为可利用（精度 95.6%），并成功推动 24 项修复。 |
| 14 | **PROPARAG** | 自动化评估组织安全政策对 **NIST SP 800‑53** 控件的符合度。 | 对每条控制进行检索‑匹配 → 生成缺口、解释与建议；支持闭源与开源 LLM（如 GPT‑4、LLaMA‑2）。 | 两家真实组织（OrgA、OrgB）合计 1 007 条控制。 | F1 分别 88.54（OrgA）与 82.31（OrgB），并自动给出可操作的整改建议。 |
| 19 | **Can I Check What I Designed? Mapping Security Design DSLs to Code Analyzers** | 首次系统化分析 **安全设计 DSL** 与 **代码分析器** 之间的映射关系。 | 采集 66 种设计 DSL、559 条检查 → 建立 **SecLan** 统一模型并经 22 位专家验证。 | 定性访谈 9 位安全专家 + 量化匹配度评估。 | 发现设计层与实现层概念匹配度极低，提出首批“桥接”概念供后续工具使用。 |
| 26 | **Kettle: Attested builds for verifiable software provenance** | 在 TEE（机密 VM）内部完成 **可验证构建**，生成硬件签名的 provenance 文档。 | 通过测量 CVM 启动镜像 + 将 provenance 哈希写入 TEE attestation report‑data，实现“单签名即可信”。 | 公开源码项目的完整 CI 流程（C++、Rust）。 | 验证仅需一次签名检查，无需重新构建，显著降低供应链信任成本。 |
| 27 | **SecureForge** | 通过 **提示优化** 降低 LLM 生成代码的安全漏洞率。 | ① 发现易产生漏洞的 benign prompt → ② Markov‑采样生成大量变体 → ③ 基于审计反馈迭代优化系统 prompt。 | 250 条 benign coding prompts、前沿模型（GPT‑4、Claude 2 等）。 | 漏洞率下降最高 48%，单元测试成功率不降反升，且可 zero‑shot 迁移至真实用户 prompt。 |

**整体解读**  
- **AI‑赋能的工作流安全** 正在从 **模型层** 向 **CI/CD
