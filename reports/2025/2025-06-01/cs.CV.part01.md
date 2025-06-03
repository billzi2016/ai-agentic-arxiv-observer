# 2025-06-01 · cs.CV · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑01 cs.CV 当日研究动态报告**  
（共 55 篇论文，约 4 800 字，信息密度高，全部基于摘要原文，未自行推断）

---

## Ⅰ. 当日热点方向概览  

| 方向 | 代表性论文 (代码/数据) | 关键技术关键词 |
|------|-----------------------|----------------|
| **1️⃣ 3 D/深度感知的多目标跟踪** | Depth‑Aware Scoring & Hierarchical Alignment for MOT (DepthMOT) | 单目深度估计·层次对齐得分·IoU + 深度独立关联 |
| **2️⃣ 医学视觉‑语言模型对齐** | HSCR: Hierarchical Self‑Contrastive Rewarding；Aiding Medical Diagnosis through Image Synthesis and Classification | 自对比奖励·LoRA 微调·自验证生成‑分类闭环 |
| **3️⃣ 多模态融合（表格‑图像、音频‑视频、音频‑视觉分割）** | TIME (TabPFN‑Integrated Multimodal Engine)；SkyReels‑Audio；AuralSAM2 | TabPFN 冻结表格编码·融合策略·音频条件‑视频扩散·跨模态 Prompt |
| **4️⃣ 生成‑编辑大模型（视频/图像/肖像）** | SkyReels‑Audio；MoCA‑Video；TIC‑FT；DeepVerse；FlowMo；CountingFruit | 视频扩散 Transformer·噪声缓冲·几何约束·无训练指导的运动引导 |
| **5️⃣ AIGC 检测与通用取证** | Breaking Latent Prior Bias in Detectors (OMAT + GenImage++)；Ivy‑Fake & Ivy‑xDetector；CAPAA；GOBench | 潜在先验偏置·流形对抗训练·多生成模型基准·解释型检测 |
| **6️⃣ 高效/轻量模型与量化** | QuantFace；Quotient Network；FlexSelect；PROGRESS；Task‑Related Token Compression；ECP‑Mamba | 4‑6bit 低位量化·商学习·可训练 token 选择·相对误差驱动采样 |
| **7️⃣ 长尾、零样本与对比学习** | Aligned Contrastive Loss (ACL)；Perceptual Inductive Bias…；AutoSEP | 受约束对比·多视角 SCL 梯度冲突·自监督提示学习 |
| **8️⃣ 持续学习与异常检测** | Continual‑MEGA；L3A (Multi‑Label CIL)；PROGRESS (概念学习) | 连续适应·标签增强·少样本增量 |
| **9️⃣ 机器人/嵌入式感知与导航** | Advancing from Automated to Autonomous Beamline…；NavBench；MOOSE (光流‑时空)；Edge‑IMI (施工机械) | 多视角碰撞检测·大语言模型导航推理·光流‑时空特征 |
| **🔟 医学影像配准与报告生成** | AD‑SVFD (点云‑ODE)；Modality Translation & Registration MR‑US；CXR‑PathFinder；GynBTNet | ODE 形变·伪模态翻译·知识图谱验证·多阶段分割 |
| **📚 综述/基准/数据集** | 3D Skeleton‑Action Review；Camera Trajectory Survey；AceVFI (VFI Survey)；Infinity Parser (文档布局 RL) | 任务‑导向评估·跨模态基准·强化学习布局 |

> **总体趋势**  
> 1. **“Zero‑或少量微调”** 成为主流：DepthMOT、TrajICL、TIC‑FT、FlexSelect、PROGRESS、HSCR 等均在不或极少训练的前提下取得 SOTA。  
> 2. **大模型自监督/自验证**：医学图像合成‑分类闭环、HSCR 通过生成 “不喜欢的” 响应、Ivy‑Fake 用 RL 生成解释链。  
> 3. **多模态提示（Prompt）和跨模态知识迁移**：AuralSAM2、SkyReels‑Audio、TIME、MER‑CLIP、CountingFruit 均把文本/音频/表格的语义嵌入直接当作视觉引导。  
> 4. **可解释/安全取证**：OMAT、Ivy‑Fake、CAPAA、GOBench 明确指出 AIGC 检测的“泛化难点”，并提供新型对抗或解释基准。  
> 5. **资源受限部署**：QuantFace、Edge‑IMI、FlexSelect、Task‑Related Token Compression、PROGRESS 等聚焦边缘/低算力场景，强调 **训练‑Free/轻量** 的实现方式。  

---

## Ⅱ. 方向细分与代表性工作  

### 1️⃣ 3 D/深度感知的多目标跟踪 (MOT)

- **DepthMOT**（[1]）  
  - **核心贡献**：首次在 MOT 关联阶段引入 **单目零-shot 深度** 作为独立特征矩阵；提出 **Hierarchical Alignment Score**（粗 IoU + 细粒度像素对齐）在不增参数的情况下提升关联精度。  
  - **实验**：在 **MOTChallenge** 等挑战基准上实现 **SOTA**；全部 **零训练/零微调**。  
  - **创新点对比**：相较于传统基于 IoU 的 motion‑only 方法，DepthMOT 在遮挡或外观相似的目标上显著降低 ID‑switch。  

### 2️⃣ 医学视觉‑语言模型对齐  

| 论文 | 关键技术 | 实验/数据 |
|------|----------|-----------|
| **HSCR**（[3]） | 通过 **视觉 token dropout** 检测模态耦合 token，构造 **隐式对齐奖励**；多层次偏好优化（2 000 条训练样本） | 在 **Med‑VQA、医学图像描述、指令遵循** 三大任务上提升 zero‑shot 表现与对齐可信度。 |
| **Aiding Medical Diagnosis**（[2]） | **Stable Diffusion + LoRA** 在 **PathMNIST** 上微调；生成‑分类闭环，对生成图像使用 **ResNet‑18** 分类器进行自校正 | 生成图像经筛选后 **F1=0.6727**；对 **脂肪、淋巴细胞** 达到 **100%** 分类准确率。 |
| **MER‑CLIP**（[13]） | 使用 **CLIP** 预训练特征；**Label Encoder** 将标签转为文本嵌入；**Cross‑modal Decoder** 按标签语义序列融合多模态特征 | 在 **CMU‑MOSI / MOSIE** 上超越 SOTA 多模态情感识别。 |

> **共性**：均利用 **大语言/视觉模型的语义知识**（LoRA、CLIP、Prompt）来弥补医学数据稀缺；**自验证**（分类过滤）或 **对齐奖励** 成为提升可信度的关键手段。  

### 3️⃣ 多模态融合的创新框架  

| 项目 | 融合对象 | 关键组件 | 数据/实验 |
|------|----------|----------|-----------|
| **TIME**（[4]） | 表格 + 图像（医学/自然） | 冻结 **TabPFN** 作为表格 encoder；多种 **fusion 策略**；对缺失值天然鲁棒 | 在 **MIMIC‑IV (表格+X‑Ray)**、自然数据集上均超越基线。 |
| **SkyReels‑Audio**（[8]） | 文本/图片/视频 + 音频 → 说话肖像 | 基于 **Video Diffusion Transformers**；**Hybrid Curriculum** 对齐音频‑面部运动；引入 **Facial Mask Loss** 与 **Audio‑Guided Classifier‑Free Guidance** | 在 **Lip‑Sync、身份一致性** 多指标上显著领先；支持 **无限长** 视频。 |
| **AuralSAM2**（[30]） | 音频 + 视频分割 (SAM2) | **AuralFuser** 在 SAM2 多尺度特征金字塔上生成稀疏/稠密音频提示；**Audio‑Guided Contrastive Loss** 增强跨模态对齐 | 在公开 **DAVIS‑Audio** 基准上提升 IoU，且交互延时几乎不变。 |
| **FlexSelect**（[26]） | 长视频 + 大语言模型 (VideoLLM) | **训练‑Free token ranking** 基于交叉模态注意力；**轻量 selector** 学习复制排名；即插即用于 **LLaVA‑Video / InternVL / Qwen‑VL** | 在 **VideoMME、MLVU、LongVB、LVBench** 上实现最高 **9×** 推理加速，且保持或提升精度。 |

> **趋势**：**冻结预训练模态 encoder + 薄层融合/提示** 成为提升跨模态任务性能的高效套路，尤其在 **资源受限**（边缘/实时）场景下表现突出。

### 4️⃣ 生成‑编辑大模型（视频/图像/肖像）  

| 方法 | 生成/编辑对象 | 关键创新 | 实验亮点 |
|------|---------------|----------|----------|
| **TIC‑FT**（[27]） | 视频扩散模型 (CogVideoX‑5B, Wan‑14B) | **时间轴拼接条件帧 + 噪声递增 buffer** 形成平滑过渡；**无架构修改**；仅 **10‑30 条样本** | 在 **image‑to‑video、video‑to‑video** 上显著超越 Fine‑tune 基线，保持原模型时序一致性。 |
| **MoCA‑Video**（[29]） | 冻结视频扩散模型的 **语义混合** | **类无关分割 + 对角去噪** 定位目标；**动量校正** 逼近混合分布；**γ‑残差** 平滑视觉伪影 | 在 **SSIM / LPIPS / \metricnameabbr** 上领先所有训练‑free 与有训练基线。 |
| **FlowMo**（[49]） | 预训练 Text‑to‑Video Diffusion | **基于模型内部预测的外观去偏差时间表示**；**Patch‑wise 方差** 用于运动一致性指导 | 在 **多模型**（Stable Diffusion‑Video, SVD‑XL）上提升运动连贯性，且不牺牲视觉质量。 |
| **DeepVerse**（[44]） | 4 D 交互式世界模型 | 将 **几何预测** 明式注入每帧；**动作条件** 与 **几何约束** 联合训练 | 在长序列预测上显著降低漂移，提升 **场景合理性** 与 **几何一致性**。 |
| **CountingFruit**（[45]） | 3D 果实计数（语言驱动） | **Gaussian Splatting** 自适应密度 + **CLIP‑对齐语义向量** 双阈值筛选 | 在 9 套果园数据上 **召回率最高 99.7%**，并可直接用于 3D 语义检索。 |

> **共性**：**利用模型内部信号**（注意力、潜在噪声、几何表示）实现 **训练‑Free** 或 **极少样本** 的控制/编辑，表明 **“检索‑引导‑微调”** 正成为视频/图像合成的主流范式。

### 5️⃣ AIGC 检测、取证与通用化  

| 方法 | 对抗/检测策略 | 关键点 | 评测 |
|------|----------------|-------|------|
| **OMAT + GenImage++**（[11]） | **On‑Manifold 对抗训练**：在固定条件下优化扩散模型初始噪声，生成仍在生成器流形上的对抗样本 | 对抗样本保持 **生成器特征**，避免像素空间噪声导致的误导 | 在 **ResNet‑50 / CLIP** 上跨 **Flux.1、SD3** 等显著提升检测泛化。 |
| **Ivy‑Fake + Ivy‑xDetector**（[23]） | 超大 **多维解释型数据集**（106K 标注）+ **GRPO** 强化学习检出器 | 解释链从 **像素到概念** 逐层生成；兼顾 **图像 & 视频** 检测 | 在 **GenImage** 上从 **86.88% → 96.32%**，领先所有公开基线。 |
| **CAPAA**（[22]） | **Classifier‑Agnostic** 投影攻击；多分类器梯度聚合 + **注意力加权** 适应多摄像头姿态 | 对 **多分类器系统** 与 **姿态变化** 具鲁棒性 | 攻击成功率与隐蔽性均优于单分类器基线。 |
| **GOBench**（[24]） | 评估 **几何光学** 生成与理解能力的专用基准 | 包含 **光学真实性、审美、指令符合度** 主观评估；11 大 MLLM 评测 | 最佳 GPT‑4o‑Image 仍未完美完成 1k 任务；Gemini‑2.5Pro 仅 37.35% 光学理解准确率。 |

> **趋势**：从 **“检测特定生成器”** 转向 **“检测潜在分布与解释”**，并通过 **跨模型、跨任务基准** 检验检出器的 **通用性** 与 **可解释性**。

### 6️⃣ 高效/轻量模型与量化  

| 方法 | 目标/场景 | 关键技术 | 量化/加速效果 |
|------|-----------|----------|--------------|
| **QuantFace**（[6]） | 人脸修复 Diffusion | **旋转‑缩放通道平衡**；**QD‑LoRA**（量化‑蒸馏‑低秩适配）；**整数规划自适应位宽** | 在 **6‑bit / 4‑bit** 下保持感知质量，优于同类低位量化。 |
| **Quotient Network**（
