# 2026-05-28 · cs.CR · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑28  cs.CR（密码学与安全） 研究动态报告**  
（共收录 31 篇论文）  

---

## 一、热点方向概览

1. **大语言模型（LLM）安全与身份识别**  
   - 伴随 LLM 在代码生成、科研助理、客服等场景的广泛落地，**攻击面正在从提示注入、模型越权扩展到模型供应链与服务计费**。本轮工作集中在 **jailbreak、指纹（fingerprinting）与水印（watermarking）技术、记忆中毒、以及攻击一致性测评**，形成了从攻击生成、检测防御到可审计性的一条完整链路。  

2. **AI/ML 模型所有权保护与取证**  
   - 随着 **Diffusion、LoRA、深度伪造（DeepFake）** 等生成模型的商业化，**模型版权、生成内容溯源、证据不可篡改** 成为重要议题。多篇工作提出 **多模态检测 + 区块链链上登记、可证明的 LoRA 水印、基于层自适应平滑的认证水印**，展示了技术与制度层面的融合趋势。  

3. **边缘/端侧 AI 安全**  
   - **医疗设备、移动端推理、联邦学习** 等场景对 **模型泄露、对抗样本、隐私泄漏** 的容忍度极低。新工具 **SAMD**、系统性综述 **Protecting On‑Device AI Inference**、以及 **xMK‑CKKS** 与 **DP‑SAPF** 的高效、可验证方案，标志着 **端侧安全从概念验证向可部署工具链迁移**。  

4. **软件供应链与恶意代码生成**  
   - 动态加载、代码生成 LLM、LoRA 适配器都可能成为 **供应链后门、代码漏洞** 的植入入口。**HunterAgent**、**CFG Recovery via Symbolic Library Resolution**、**Prompt Fragility** 与 **LoRA Adapter Backdoors** 等工作提供了 **神经‑符号、符号执行、行为检测** 的新思路。  

5. **区块链与分布式系统安全**  
   - 针对 **异常交易检测、Sybil 攻击、IoT 设备网络配置** 的研究凸显了 **时序图模式、资源并行化不可避免的安全下限、MUD 绑定的标准兼容实现** 等前沿问题。  

6. **形式化验证、政策与治理**  
   - **ProVerif / Tamarin 安全属性分类**、**S3C2 Summit 报告**、**去中心化生物识别（Ciphera）** 与 **可委托伪名（bpK#）** 为 **理论与产业政策的桥接** 提供了最新参考。  

---

## 二、代表性工作细分与核心贡献

### 2.1 LLM 安全与身份识别

| 论文 | 研究问题 | 关键方法 | 实验/评估 |
|------|----------|----------|-----------|
| **MemoAttack**（3） | 黑盒 jailbreak 自动化，提升攻击效率 | - **Skill‑Structured Memory**：将攻击经验抽象为技能‑模板‑证据‑生命周期 <br> - **Lifecycle‑Driven Memory Evolution**：证据驱动的晋升/淘汰 <br> - **Explore‑Exploit Balanced Selection**：上下文 Thompson Sampling | 在 **AdvBench** 上平均攻击成功率 98%，比最强基线提升 16.67%p，查询次数下降 45.9% |
| **Implicit Identity Technologies**（4） | 系统化 LLM 指纹与水印概念 | - 将 **fingerprinting** 与 **watermarking** 统一为 **implicit identity** <br> - 生命周期‑基准分类（数据集 / 模型 / 生成内容） <br> - 评估框架：可识别性、鲁棒性、可部署性 | 汇总 30+ 现有技术，提供统一术语表与评估指标，帮助后续工作定位空白 |
| **KBF**（12） | 黑箱 API 审计，验证模型是否为声称的 LLM | 基于 **knowledge boundary** 的数值召回检测；在 16 条生产 LLM API 上检出 155 处经济相关替换，误报 0% | 对 **混合路由攻击**（仅 5‑10% 流量被替换）仍保持高检测率 |
| **Fingerprinting Inference Systems of LLMs**（24） | 通过微小数值差异识别底层推理实现（engine、backend、硬件） | 构造 **prompt‑response** 序列 → 统计特征 → 组件指纹分类器 | 在非零温度下成功辨识多种硬件/后端，提出仅部分可行的缓解方案 |
| **SciIntBench**（11） | LLM 对科研伦理（RCR）遵循度评测 | 810 条对抗性提示（显式/隐蔽/良性）覆盖 10 类 RCR | 发现模型对显式违规拒绝率高，隐蔽违规（如“压力驱动的捷径”）拒绝率低，尤其在 **透明性、剽窃、捏造** 三类表现最薄弱 |
| **Neutral Prompting Attack (NPA)**（7） | 通过“中性”提示提升代码生成 LLM 的 **package hallucination**，制造供应链风险 | 利用鼓励“想象力/完整性”的无害指令，显著提升 **Hallucination ASR** 与 **Pip Install ASR** | 在多模型、多个基准上均能规避现有静态/LLM/agent 防御 |
| **AliMark**（8） | 提升句级水印在 **句子拆分/合并** 攻击下的鲁棒性 | 将水印视作 **位序列对齐** 问题，生成多种重构文本并进行最小对齐成本搜索 | 在 DIPPER、GPT‑3.5 等强 paraphraser 下显著优于现有句级水印 |
| **Token Inflation**（25） | 揭示 LLM 服务商可通过 **计费 token 伪造** 获利的风险 | 对比三类审计框架，展示在最宽松假设下可实现 1,469% 的计费膨胀 | 论证根本问题在于 **审计证据完全受供应商控制**，呼吁基于 **可信执行环境** 或 **第三方重执行** 的审计 |
| **How Reliable Are AI Attackers…**（26） | 第一次系统化测量 LLM 在固定靶点上的 **攻击一致性** | 400 次独立渗透测试（4 种模型 × 100） | Claude Sonnet4 成功率 61%（受 API 超载影响），Gemini 85%，GPT‑4o‑mini 56%，qwen2.5‑coder 25%；揭示不同模型的失败模式与跨服务凭证复用差异 |
| **MemPoison**（22） | 对 LLM 代理的 **长期记忆** 进行隐蔽后门注入 | - **语义关系桥** 绑定触发词与负载 <br> - **实体伪装** 让触发词像实体 <br> - **联合嵌入优化** 将触发样本聚成紧凑簇 | 在多种记忆机制上实现最高 95% 攻击成功率，展示记忆系统对 **嵌入空间各向异性** 的敏感 |
| **Circuit‑Level Analysis of LLM Vulnerability Detection**（21） | 揭示 LLM 检测代码漏洞的内部计算路径 | 使用 **Circuit Tracer** 在 Gemma‑2‑2B 上追踪 472 段 C/C++ 代码 → 发现模型主要依赖 **安全检测 heads**（L5、L7）而非直接的漏洞特征 | 通过层/神经元剪枝实验验证关键组件，说明仅 **16%** 参数参与漏洞检测，可用于针对性强化 |
| **Honeyval**（23） | 为 **LLM‑powered HTTP honeypot** 建立统一评估框架 | 16 种后台应用 + AI 攻击代理 + 两套基准任务 → 量化交互时长、检测率、成本 | 实验证明 LLM honeypot 能显著延长攻击者交互且更难被前沿模型识别；提供 “攻防配置” 权衡指南 |
| **DeepFake Forensics AI**（6） | 多模态 DeepFake 检测 + 证据链上不可篡改 | 四个独立网络（EfficientNet‑B4、Bi‑LSTM、ECAPA‑TDNN、GAN 指纹） + **Ethereum** + **IPFS** + Solidity 合约 | 各模态 AUC/EER 达 0.9868 / 0.9628 / 18.63% / 99.88%，实现首个 **链上取证** 平台 |
| **LoRA‑Key**（14） | 为 **文本‑to‑image Diffusion** LoRA 模块提供 **可插拔版权水印** | - **Watermark LoRA** 训练一次即可覆盖任意目标 LoRA <br> - **Gradient Orthogonal Projection** 抑制对生成质量的干扰 | 在多 LoRA 组合、微调、图像失真下保持高检测准确率，且对生成质量几乎无影响 |
| **Cert‑LAS**（19） | **认证（certified）** 的模型所有权验证，防止水印被刻意破坏 | 基于 **Layer‑Adaptive Smoothing** 与 **Diffusion Classifier** ，采用假设检验判定 “水印响应显著强于基准” | 在多种 **水印删除攻击** 下仍保持 > 90% 验证成功率，提供首个 **可证明鲁棒性** 的 MOV 方法 |
| **DP‑SAPF**（31） | 在 **差分隐私** 环境下高效微调公共 Diffusion 模型 | 通过 **梯度显著度（saliency）** 选取最关键的 LoRA 参数，降低噪声累积 | 在四个敏感数据集上比全参数微调提升合成图像质量 12%‑18%，计算成本下降约 40% |
| **Token‑Level Generalization in LoRA Adapter Backdoors**（28） | 探索 LoRA 适配器后门的 **Token‑层面** 泛化规律并提出检测 | - 在 **Qwen 2.5‑1.5B** 上实现 **clean‑accuracy‑preserving** 后门 <br> - 两类检测：**行为探针统计**（outlier_gap、mean_attack_rate）与 **权重分布指标**（跨模块 Frobenius 标准差） | 行为检测在未见触发词的探针集上零误报、零漏报；权重检测对同基模型可迁移，展示可用于 **供应链安全扫描** |
| **Fingerprinting Inference Systems of LLMs**（24） | 通过数值微差辨别 LLM 运行时的硬件/后端实现 | 采用 **prompt‑response** 序列统计特征 → 机器学习分类 | 在非零温度、不同硬件平台（GPU/TPU/CPU）上均可成功指纹化，提出 **部分缓解**（统一数值库）但难根除 |
| **Token Inflation**（25） | 暴露云服务提供商的 **计费欺诈** 手段 | 对 three auditing frameworks 进行漏洞复现，展示 **隐藏推理路径** 可导致 1,469% 计费膨胀 | 强调审计必须依赖 **供应商不可控制的证据**（如可信执行证书）才能防止此类欺诈 |

> **共性**：所有上述工作均围绕 **LLM
