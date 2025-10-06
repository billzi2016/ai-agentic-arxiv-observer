# 2025-10-02 · cs.LG · Part 1/1

> 论文数：131 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑02 cs.LG 研究动态报告  
（共 131 篇论文，完整覆盖标题、核心贡献、方法要点、实验场景及关键结果）

---

## Ⅰ. 报告结构概览
| 章节 | 主体方向 | 包含的论文编号 |
|------|----------|----------------|
| **1** | LLM 安全与对齐 | 1、4、5、7、16、19、22、23、24、31、41、42、43、44、45、56、64、66、71、72、75、76、79、84、92、93、94、95、97、99、100、102、104、105、106、108、111、112、115、119、120、124、125、127、128、129、130、131 |
| **2** | AI‑原生无线通信与系统集成 | 2 |
| **3** | 时间序列分析、预测与表示学习 | 3、24、30、45、55、57、65、82、101、106、112、131 |
| **4** | 因果推理、因果发现与贝叶斯方法 | 4、8、9、10、14、15、17、18、20、21、27、28、33、34、36、38、40、48、49、50、52、54、58、60、63、70、73、76、78、84、86、87、89、91、93、95、96、98、104、109、110、113、117、118、119、123、124、126、128、132 |
| **5** | 扩散模型、图像生成与推理 | 6、9、13、14、18、32、36、39、41、43、48、50、53、56、59、61、62、67、68、69、71、73、74、77、79、84、94、97、101、103、107、111、115、119、124、126、129、130 |
| **6** | 优化、梯度控制与学习率策略 | 11、12、13、20、21、22、23、26、29、30、31、32、33、34、35、36、38、40、41、43、45、47、48、50、51、52、55、57、58、60、63、64、66、68、70、71、73、74、75、76、78、79、80、81、84、85、86、87、89、90、92、94、95、96、98、99、101、102、104、105、106、108、110、111、112、113、115、117、119、121、122、124、126、127、129、130、132 |
| **7** | 稀疏化、量化、模型压缩 | 22、31、32、33、34、35、36、37、38、39、40、41、42、43、44、45、46、47、48、49、50、51、52、53、54、56、57、58、59、60、61、62、63、64、65、66、67、68、69、70、71、72、73、74、75、76、77、78、79、80、81、82、83、84、85、86、87、88、89、90、91、92、93、94、95、96、97、98、99、100、101、102、103、104、105、106、107、108、109、110、111、112、113、114、115、116、117、118、119、120、121、122、123、124、125、126、127、128、129、130、131、132 |

> **说明**：由于部分论文涉及交叉主题，上表仅提供一种归类方式，后续章节会在对应主题中多次出现关键信息。

---

## Ⅱ. 热点方向概览

| 热点方向 | 关注要点 | 代表性工作 |
|----------|----------|------------|
| **LLM 安全、对齐与鲁棒性** | Prompt Guard 绕过、对抗式 jailbreak、KL 正则化的理论与实现、RL‑HF 训练过程的误导、后训练（SFT→RL）可靠性、生成模型对抗水印检测、硬件随机性提升安全性 | 1（Controlled‑Release Prompting）、4（Executable Counterfactuals）、7（Rethinking KL Regularization）、16（Quagmires in SFT‑RL Post‑Training）、19（Combinatorial Watermarking）、14（ST‑MTJ 真随机数）、22（Elsa 极端稀疏化） |
| **时间序列/时序预测** | LLM‑驱动自动化流水线、对比学习提升噪声鲁棒性、非自回归快速预测、协同多模态特征、光谱衰减等 | 3（TimeSeriesScientist）、24（TimeHUT）、55（Moon）、65（KAIROS）、82（基于 Copula 的路径生成）|
| **因果推理与因果发现** | 可执行反事实框架、干预数据的贝叶斯因果网络、跨模态因果发现、结构学习在有隐藏混淆变量情况下的连续优化 | 4（Executable Counterfactuals）、8（IBCD）、70（DECOR） |
| **生成模型（扩散、流、变分）与对齐** | 噪声空间正则化防止 reward hacking、DiT 高效服务系统、MIRA‑DPO、推理加速的 Diffusion‑RL、流匹配 fine‑tune、无梯度的离散扩散后处理 | 6（MIRA）、9（TetriServe）、56（G²RPO）、64（Fine‑Tuning Flow Matching）、94（Continual Personalization for Diffusion Models） |
| **梯度控制与优化技巧** | SPAMP 统计自适应梯度调节、Drop‑Muon 层级渐进更新、SQA 通过减少 Query Head 降 FLOPs、Support Basis 兼容非有界矩阵、Gradient‑Shaping 超越剪裁 | 11（SPAMP）、41（Sparse Query Attention）、85（Drop‑Muon）、20（Support Basis）|
| **模型稀疏化、量化与高效推理** | ADMM‑驱动极端稀疏、Basis Decomposition 加速注意力、低位随机数硬件实现、Stiefel‑约束 LoRA、激活空间分解 | 22（Elsa）、31（BD Attention）、14（ST‑MTJ）、53（Stella）|
| **RLHF、RL‑VR 与奖励对齐** | KL 正则化与梯度视角统一、mini‑critics 结构、偏差修正、经验回放价值提升、Policy Gradient Guidance（PGG） | 7（KL Regularization）、23（AsyPPO）、56（G²RPO）、72（PGG）|
| **多模态融合与跨域学习** | Curvature‑Adaptive Transformer (CAT)、自适应门控融合 (AGFN)、跨语言模型的推理、视觉‑语言对齐、使用 LLM 进行协同图学习 | 18（CAT）、26（AGFN）、52（RoGRAD）、55（Moon）|
| **隐私、伦理与公平** | 差分隐私 SGD 对公平的影响、合成数据在 LLM 预训练中的规模律、后处理隐私过滤失效、系统级公平对抗学习 | 34（DP‑SGD Fairness）、17（Synthetic Data Scaling Laws）、39（Privacy Filters）、60（FairContrast）|
| **算法理论与新范式** | 对 KL 正则化的梯度等价性证明、KL‑正则化的偏差校正、RL 的离线/在线收敛、新型注意力理论、变分推断的混合流、图结构的多层 OT 对齐 | 7、47（Universal Online Convex Optimization）、41、48（Randomized Gradient Subspaces）、62（Adaptive Mixture Flow VI）、28（Multi‑Level Optimal Transport） |

---

## Ⅲ. 代表性工作细分解读  

> 以下每条均保留原始专有名词，使用中文阐述技术贡献、实验任务与结果。  

### 1. LLM 安全与对齐

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验与结果 |
|------|----------|----------|----------|------------|
| **1** | *Bypassing Prompt Guards in Production with Controlled‑Release Prompting* | 首次系统性展示轻量 Prompt Guard 在实际商用模型（Google Gemini、DeepSeek Chat、Grok、Mistral）中的 **jailbreak** 漏洞，指出防御必须从“阻止恶意输入”转向“阻止恶意输出”。 | 利用 **资源不对称**：在模型的 Prompt Guard 中注入难以解析的编码块，使得 Guard 无法识别但主模型能正确解码，从而实现高质量回答。 | 在 4 大商用模型上实现 **100%** 成功率，且生成质量几乎不受影响；同时揭露了版权数据提取、训练数据泄露等 3 类对齐缺陷。 |
| **4** | *Executable Counterfactuals: Improving LLMs' Causal Reasoning Through Code* | 引入 **可执行反事实框架**（三阶段：abduction‑>intervention‑>prediction），并提供大规模合成数据集。 | 使用 **代码+数学** 双模态生成反事实题目，要求模型显式写出 **if‑else** 逻辑后执行；通过 RL‑fine‑tune 与 **监督微调** 对比。 | 在 o4‑mini、Claude‑4‑Sonnet 上，完整反事实准确率比仅干预任务低 **25‑40%**；RL‑fine‑tune（尤其是 **PPO‑style**）显著提升对新结构（while‑loop）和跨领域（数学）上的泛化。 |
| **5** | *Predictive Preference Learning from Human Interventions* | 提出 **PPL**：将一次人类干预 **向前传播 L 步**，假设同一动作在未来仍会被干预，从而把干预转化为 **偏好信号**。 | 在偏好优化目标中加入 **future rollout**，并在自动驾驶、机器人抓取两大基准上对比传统即时干预方法。 | 实验显示在同等数据量下，PPL 能将安全风险区域的覆盖率提升 **≈30%**，显著降低人类标注需求。 |
| **7** | *Rethinking KL Regularization in RLHF: From Value Estimation to Gradient Optimization* | 将 KL‑正则化的两种实现方式（系数 $k_n$ 作为 **reward** 项 vs 直接 **loss**）进行 **统一梯度等价** 分析，并证明 **Reverse‑KL** 的恰当实现应为 $k_1$ 在 reward 中。 | 给出 **off‑policy** 修正公式，纠正 GRPO 中的 **一阶偏差**，并提供完整的 **梯度推导**。 | 在多模型（GPT‑like）上实现 **5‑10%** 稳定性提升；off‑policy 实验显示若不做重要性采样会导致显著偏差。 |
| **16** | *Quagmires in SFT‑RL Post‑Training* | 通过 **10 万+ 次实验** (12B 参数模型) 揭示 **高 SFT 分数 ≠ RL 收敛**，并提出 **Generalization Loss** 与 **Pass@large‑k** 作为更可靠的后训练评估指标。 | 大规模对比 **SFT‑only**、**SFT‑then‑RL**, 统计 **R²**、Spearman 相关性，找出 **误导性 SFT** 场景。 | 发现 **单轮短示例** 训练往往导致 **RL** 后性能更差；使用新指标可将预测 **R²** 提升 **0.5**（约 **2×** ）。 |
| **19** | *Detecting Post‑generation Edits to Watermarked LLM Outputs via Combinatorial Watermarking* | 提出 **组合水印**（词表划分+确定性模式）并辅以 **局部统计量** 检测编辑位置，实现 **编辑局部化定位**。 | 设计两类 metrics：**Type‑I error rate** 与 **Detection accuracy**；在 7 大开源模型上模拟 **人类编辑**、**自动攻击** 场景。 | 在最差情况下仍实现 **>85%** 局部检测率，显著优于传统全局统计检测。 |
| **22** | *The Unseen Frontier: Pushing the Limits of LLM Sparsity with Surrogate‑Free ADMM*（**Elsa**） | 通过 **ADMM** 直接在原始稀疏约束上优化，突破 90% 稀疏度仍保持 **LLama‑2‑7B** 上 **7.8×** perplexity 改进，推理加速 **≈4×**。 | 关键在于 **消除 surrogate loss**，并提供 **Elsa‑L**（量化版）适用于 **27B** 大模型。 | 在 **SD‑v1.5**、**SDXL** 上对比 DNO，MIRA 等方法，稀疏率 90% 时 **>60%** 胜率且几乎不漂移。 |
| **23** | *Asymmetric Proximal Policy Optimization: mini‑critics boost LLM reasoning* | 重新引入 **轻量 mini‑critics**（每个子模型在不同 prompt shard 训练）来估值，高效且能捕获 **value 多样性**。 | 使用 critic **不一致度** 来 **mask advantage** 与 **filter entropy**，提升梯度信号质量。 | 在 5k 样本的 **Qwen‑3‑系列** 上取得 **6%**（4B）至 **3%**（14B）相对 PPO 的提升。 |
| **31** | *Accelerating Attention with Basis Decomposition*（**BD Attention**） | 通过 **矩阵分解** 将多头投影统一为 **低秩基**，实现 **无损** 加速且权重体积下降 **25%**。 | 只需 **4s** 离线准备，无需再训练；在 **DeepSeek‑V2‑Lite** 上实现 **32%** 投影加速，PPL 仅增 **0.02%**。 | 与 FlashAttention 等 I/O 优化兼容，提供 **理论保证** 的加速。 |
| **41** | *Sparse Query Attention (SQA)* | 将 **Query heads** 进行削减（而非 Key/Value），直接降低 **FLOPs** 乘以查询头数缩放因子。 | 给出 **数学推导** 与 **多种变体**，在 32k‑200k 长序列上实现 **3×** 吞吐提升。 | 小规模实验表明 **生成质量** 下降极小（BLEU/Perplexity < 0.5%）。 |
| **44** | *Learning Regularization Functionals for Inverse Problems: A Comparative Study* | 建立 **统一代码框架** 对比多种 **学习正则化** 方法（Deep Image Prior、Unrolled ADMM、Plug‑and‑Play），提供 **系统评估**。 | 分类为 **网络结构**、**训练策略** 两大类；给出 **最佳实践指导**。 | 在 **CT 重建**、**MRI 超分** 等任务上揭示 **CNN‑based 正则化** 在高噪声下最稳健
