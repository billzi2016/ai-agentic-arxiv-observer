# 2025-02-01 · cs.LG · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑01 cs.LG（机器学习）每日研究动态报告  

**文献规模**：58 篇（第 1/1 部分）  
**报告原则**：全部基于摘要信息，严格保留模型、数据集、方法名称的原文；不进行任何未在摘要出现的推断；面向非专业读者兼具科普性，力求信息密度高、结构清晰。

---

## 一、热点研究方向概览  

| 方向 | 主要议题 | 代表性论文（摘要关键词） |
|------|----------|--------------------------|
| **1️⃣ 高阶数值求解与加速生成模型** | 离散/连续扩散模型的高阶求解、采样加速、差分‑梯度机制 | 1（θ‑Trapezoidal 高阶求解）、27（随机插值+FBSDE 采样）、28（Representation‑Aligned Latent Space）、44（Weak‑to‑Strong Diffusion）、56（Tailored Preference Optimization） |
| **2️⃣ 大语言模型（LLM）效率与稀疏化** | 半结构化剪枝、稀疏梯度压缩、Token 过滤、KV‑Cache 量化、注意力函数改进 | 4（ProxSparse 半结构化掩码学习）、10（Sigmoid Self‑Attention）、17（Sparse Gradient Compression）、24（Centrifuge Token filtering）、49（PolarQuant KV‑Cache 量化） |
| **3️⃣ 多模态／视觉语言模型自动化** | 自动模型搜索、隐私保护的合成数据、模型融合对称性 | 2（Mordal 自动化 VLM 选型）、3（WASP 对比式私有数据合成）、5（Rotation Symmetry 模型融合） |
| **4️⃣ 数据混合、任务自适应与评估** | 训练数据混合的全局‑局部优化、未见任务反馈、AI 评估指标选择 | 6（DUET 基于未见任务反馈的数据混合）、21（BRIDGE 多示例 ICL 优化生成）、31（AI Assessor 度量选择） |
| **5️⃣ 组合与离散优化新框架** | 正则化 Langevin 动力学、硬约束学习、极端大规模稀疏矩阵感知 | 7（Regularized Langevin Dynamics CO）、16（HoP 硬约束优化）、40（Alternating Preconditioned Gradient Descent 矩阵感知） |
| **6️⃣ 半监督与不平衡学习** | 双重鲁棒估计、类别分布估计、长尾分布处理 | 8（Doubly‑Robust 估计用于 SSL） |
| **7️⃣ 频谱偏差与物理信息网络** | Wavelet‑KAN、NTK 频谱分析、PINN 结构改进、泛化‑记忆理论 | 9（Wavelet‑Based KAN 频谱分析）、18（PINNMamba 子序列学习）、22（DSM 随机特征理论）、45（Homotopy Dynamics 奇异扰动 PDE） |
| **8️⃣ 图神经网络与几何学习** | 长程依赖、混合曲率、层次共识、空间多模态特征 | 11（GraphMinNet 轻量长程依赖）、35（CUSP Spectro‑Riemannian GNN）、34（CoHiRF 层次共识聚类）、50（GMu‑SGCN 空间嵌入网络） |
| **9️⃣ 强化学习与策略扩散** | 在线 RL 中的扩散策略、连续控制价值分解、基于价值的自动回放 | 13（ARSQ 自回归软 Q‑学习）、29（Diffusion Policy Mirror Descent & SDAC）、42（EDELINE 扩散‑World Model） |
| **🔟 可信度、解释性与安全** | 不确定性量化、软最大置信度度量、量化振荡、宪法 AI 对齐 | 15（Evidential NN 风阵风 UQ）、39（Softmax 空间探索）、46（Quantization Oscillation 正则化）、58（Constitutional AI 小模型） |
| **其余** | 线性带宽估计、矩阵奇异值分解、工业预测、医学检测、聚类提升、物理感知传感器布局、等 | 14、20、30、33、41、43、54、55、57 等 |

---

## 二、代表性工作深度解读  

### 1. 高阶数值求解与生成模型加速  
| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Fast Solvers for Discrete Diffusion Models** | 首次将高阶数值求解（θ‑Trapezoidal）移植到离散扩散模型，实现二阶 KL 效率；理论证明二阶准确性。 | 在保持相同计算预算下，能够使用更大步长、误差更小；代码开源。 | 文字（GPT‑2 级）、数学推理（GSM8K 级）与 ImageNet‑级图像生成；模型规模 200 M–8 B。 |
| **[27] Sampling in High‑Dimensions using Stochastic Interpolants & FBSDE** | 将 **Stochastic Interpolants** 与 **Forward‑Backward SDE** 结合，直接为任意未归一化密度构造采样扩散过程。 | 通过求解 HJB PDE 的 FBSDE 形式，利用机器学习近似求解，适用于传统方法难以采样的分布。 | 高维合成实验，展示对比传统 MCMC/VI 的显著优势。 |
| **[28] Exploring Representation‑Aligned Latent Space** | 提出 **ReaLS**，在 VAE 潜空间中加入语义先验，使潜空间具备**语义对齐**，大幅提升后续扩散/Transformer 生成质量（FID 改进 15%）。 | 通过联合训练的语义约束，保持生成速度的同时提升感知质量；可直接迁移到 **DiT**、**SiT**。 | 图像/视频生成、分割、深度估计等下游任务的实验验证。 |
| **[44] Weak‑to‑Strong Diffusion with Reflection** | 引入 **Weak‑to‑Strong Diffusion (W2SD)**，利用弱模型与强模型的差分进行**反射**操作，引导采样轨迹向真实分布收敛。 | 兼容多种扩散框架（UNet、DiT、MoE），实现 **人类偏好、审美、Prompt 对齐** 的统一提升；仅少量计算开销。 | 在图像、视频基准上获得 SOTA 人类偏好评分（如 Juggernaut‑XL HPSv2 提升至 90%）。 |
| **[56] Refining Alignment Framework for Diffusion Models with Intermediate‑Step Preference Ranking** | 发现 **直接对中间噪声样本使用 DPO** 存在梯度方向与偏好顺序不一致的问题；提出 **TailorPO**：对每一步的噪声进行**分步奖励排序**，并融合扩散梯度指引。 | 通过一步步对噪声进行偏好排序，实现更精细的对齐；实验显示美学偏好显著提升。 | 采用人类偏好数据，对各种扩散模型进行微调，提升生成质量。 |

**趋势**：从**离散**到**连续**、从**单步**到**多步/子序列**的求解思路快速演进；理论层面（误差分析、NTK）与系统实现（反射、排序）同频共振，推动生成模型在质量、效率与可控制性上同步突破。

---

### 2. 大语言模型（LLM）效率、稀疏化与结构化剪枝  
| 论文 | 核心贡献 | 方法亮点 | 实验规模 |
|------|----------|----------|----------|
| **[4] ProxSparse** | 将 **半结构化稀疏掩码**的离散非可导选择转化为正则化的**可微优化**；无需在掩码确定后再更新权重。 | **Proximal** 步骤实现掩码的平滑探索，显著提升全局稀疏化效果；对 7 大公开模型均有提升。 | 规模 0.5 B–30 B，压缩率 2‑4×，性能提升 5‑10%。 |
| **[10] Sigmoid Self‑Attention** | 从 **Mixture‑of‑Experts** 视角证明 **Sigmoid** 版自注意力在样本复杂度上优于 **Softmax**。 | 通过消除 token 之间的竞争，降低所需训练样本量；提供理论解释。 | 在多任务基准上与 Softmax 对比，收敛更快、性能更稳。 |
| **[17] Sparse Gradient Compression (SGC)** | 通过 **稀疏梯度投影** 到与模型参数维度无关的低维子空间，压缩 optimizer 状态。 | 兼容所有 PEFT 方法，提供 **内存‑计算灵活权衡**；在数据/内存受限情形下仍保持或提升性能。 | 对 LLaMA‑7B、13B 等模型进行微调，优化器状态内存降低 40%‑60%。 |
| **[24] Centrifuge** | **算法‑系统协同**：在注意力 **反向**时过滤无贡献 token，随后把稀疏 GEMM 转换为 **维度压缩的 dense GEMM**，实现库层面的高效加速。 | 过滤 50% token，后向时间下降 49.9%，整体训练时间下降 34.7%；模型效用提升 26.6%。 | 1.1 B–40 B 模型，Token 过滤比例可调。 |
| **[49] PolarQuant** | 对 KV‑Cache 中的 **Key 向量**采用 **极坐标量化**，利用旋转位置嵌入产生的二维结构化模式。 | 将每对 2D 子向量分别量化为 **半径+角度**，同时实现 **查询‑键内积表查**，显著加速解码。 | 在 LLaMA‑13B、ChatGLM‑6B 上实现 2‑3×解码加速，生成质量几乎无损。 |
| **[58] How Effective Is Constitutional AI in Small LLMs?** | 对 7‑9 B 规模模型进行 **Constitutional AI** 自我批评实验，发现在不同模型架构/推理能力上功效差异显著。 | 揭示 CAI 对小模型 **安全性提升并非通用**，提示后续对齐方法需考虑模型容量与结构。 | DeepSeek‑R1‑8B、Gemma‑2‑9B、Llama 3.1‑8B、Qwen2.5‑7B。 |

**趋势**：  
- **从启发式掩码到可微学习**（ProxSparse）；  
- **从软竞争到非竞争注意力**（Sigmoid Self‑Attention）；  
- **稀疏梯度/激活与系统实现并行**（SGC、Centrifuge、PolarQuant），形成 **算法‑硬件协同** 的新生态。  

---

### 3. 多模态/视觉语言模型的自动化与隐私保护  
| 论文 | 核心贡献 | 方法亮点 | 评估 |
|------|----------|----------|------|
| **[2] Mordal** | **自动化 VLM 选型** 框架，显著降低搜索 GPU 费用（8.9×‑11.6×）并发现新 SOTA VLM。 | 通过 **候选集压缩** 与 **快速评估** 两大手段实现高效搜索；无需人工调参。 | 在医疗、机器人、无障碍等多任务上验证。 |
| **[3] WASP** | **对比式私有数据合成**：利用 **Top‑Q 投票** 估计私有分布，再通过 **加权多 PLM 融合** 生成对比噪声样本。 | 解决 **数据稀缺**、**生成噪声** 与 **预训练偏差** 三重难题；支持 6 个公开+3个私有 PLM。 | 在 6 大下游任务上提升模型表现，公开代码。 |
| **[5] Beyond Permutation Symmetry – Rotation Symmetry** | 引入 **旋转对称性**（连续旋转自注意力权重矩阵）来扩展 transformer 参数等价集合；提出 **最优参数匹配** 用于模型融合。 | 将离散的 **Permutation** 推广为 **Continuous Rotation**，显著提升 **模型融合** 效果。 | 在 NLP 与 Vision 多任务上对比传统融合方法表现更好。 |

**趋势**：从 **手工挑选 VLM** 向 **自动搜索+对称性理论** 迁移；在 **隐私保护合成** 方向，**多模型融合** 与 **对比学习** 成为提升数据质量的关键手段。

---

### 4. 数据混合、任务自适应与评估指标选择  
| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[6] DUET** | 在 **未见任务** 场景下，使用 **影响函数 + 贝叶斯优化** 动态调节训练数据混合比例。 | 通过 **全局‑局部** 交叉，理论上 **累计 regret** 收敛到最优混合；无需任务数据先验。 | 语言任务上超越所有已知数据混合/选择方法。 |
| **[21] BRIDGE** | 发现 **many‑shot ICL** 仍由少数**高影响示例**驱动；采用 **贝叶斯优化** 找到这些示例并生成新示例。 | **优化‑生成循环** 自动扩展示例集合，显著提升符号推理、数值推理、代码生成等多任务。 | 在 Gemini、Claude、Mistral 上实现显著提升。 |
| **[31] What should an AI assessor optimise for?** | 系统化实验比较 **不同损失/评分** 作为 AI 评估器的训练目标，发现 **并非始终最直接的目标最优**。 | 揭示 **单调/非单调映射** 对评估精度的影响，为 **评估器设计** 提供经验法则。 | 20+ 回归/分类任务实验。 |

**趋势**：**任务不可知** 的训练数据探索显露出 **全局‑局部协同** 与 **影响函数** 的价值；评
