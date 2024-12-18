# 2024-12-17 · cs.CV · Part 1/1

> 论文数：114 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑17 **Computer Vision（cs.CV）** 研究动态报告  
**总览：** 本日共收录 114 篇论文，覆盖 **大模型与自监督、跨模态感知、医学/遥感分割、生成与扩散模型、事件摄像与脉冲网络、OOD 与开放世界学习、增量/连续学习、3D 点云与几何重建、视频理解与多模态对话、模型压缩与加速** 等多个热点方向。以下报告先按主题归纳共性、后对每篇论文逐条给出核心贡献、方法要点、实验场景与主要结果，力求信息完整、易于非专业读者理解。

---

## 1. 热点方向概览

| 方向 | 关键技术/方法 | 代表性工作（本日） | 主要突破/趋势 |
|------|--------------|-------------------|----------------|
| **1. 大模型驱动的视觉任务** | Vision Foundation Models、Prompt‑learning、跨模态初始化 | *Three Things to Know about Deep Metric Learning*、*Faster Vision Mamba…*、*SAModified*、*SEG‑SAM*、*FastVision Mamba*、*GIRAFFE* | ① 通过**大型预训练视觉编码器**（如 CLIP、SAM、Mamba）提升少样本/零样本效果；② **Mix‑up、可微代理损失**等训练技巧让大模型在公开基准几乎“解题”；③ **轻量化改造**（token 合并、快速再训练）实现秒级压缩。 |
| **2. 跨模态感知（相机＋LiDAR/雷达）** | Prompt‑learning、Query‑based Fusion、轻量化多模态蒸馏 | *PromptDet*、*RaCFormer*、*RCTrans*、*PromptDet*、*PromptDet*、*Radar‑Camera Transformer*（RCTrans） | ① **Prompt‑style的少量可训练参数**实现相机‑LiDAR 融合，保持原生相机速度；② **Query‑based/对齐‑mask 融合**提升深度估计（RADAR‑CAM）精度；③ **多模态的蒸馏/知识迁移**仍是提升效率的核心手段。 |
| **3. 医学/遥感图像分割 & 语义理解** | Vision‑Language 双向监督、Domain‑aware 剪枝、嵌入式噪声对齐 | *DuSSS*、*SAModified*、*SEG‑SAM*、*RemoteTrimmer*、*Adaptive Prototype Replay*、*MD‑FG‑SCL*、*OpenViewer* | ① **VLM（如 SAM、CLIP）**被用于 **噪声标签纠正** 与 **跨模态监督**；② **结构化剪枝**针对遥感高分辨率图像保持精度；③ **双语义相似性监督**（DuSSS）在半监督医学分割上实现 80%+ Dice。 |
| **4. 扩散模型与生成技术的创新** | 低成本多尺度融合、可逆编辑、隐式语义对齐、跨模态提示 | *Pattern Analogies*、*Invisible Watermarks*、*Consistent Diffusion*、*ChatDiT*、*Guided & Variance‑Corrected Fusion*、*CoMPaSS*、*ArtAug*、*FreeEdit* | ① **可控编辑**（Pattern Analogy、FreeEdit）通过 **语义类比** 或 **网格/纹理化** 实现程序化编辑；② **鲁棒水印**与 **局部模糊攻击**提升生成内容的可追溯性；③ **跨模态记忆检索、Prototype 学习**（RA‑SGG）帮助模型在稀疏/长尾分布下保持性能。 |
| **5. 事件相机 & 脉冲神经网络（SNN）** | Spike‑driven 学习、时空聚合、全脉冲管线 | *CREST*、*SLTNet*、*ALADE‑SNN*、*CREST*、*SLTNet*、*SLTNet* | ① **Conjoint‑learning 规则** + **多尺度时空积分器 (MESTOR)** 大幅降低能耗（≈100×）并提升检测精度；② **Spike‑Transformer**（SLTNet）实现 100 FPS、低功耗实时分割。 |
| **6. OOD 检测 & 开放世界学习** | Instance‑aware 参数剪枝、层级空间评估、对抗式未知样本生成 | *ITP*、*ShiftedBronzes*、*SPHERE*、*Open‑World Panoptic (Con2MAV)*、*OpenViewer* | ① **细粒度**与 **全局** 参数剪枝结合（ITP）提升 OOD 可靠性；② **细粒度空间评估**（SPHERE）揭露视觉语言模型在距离、方向推理上的盲点；③ **Open‑Set 多视图训练**（OpenViewer）通过**伪未知样本生成**兼顾解释性和泛化。 |
| **7. 增量 / 连续学习** | 类别‑感知 logit 适配、动态结构扩展、原型自适应 | *CALA*、*Adaptive Prototype Replay*、*ALADE‑SNN*、*Dynamic Prototype Replay*、*A‑LADE‑SNN* | ① **Logit Adapter**（CALA）在少样本增量学习中通过 **类‑间相似度** 动态平衡日志；② **原型自适应**解决 CISS 中原型漂移；③ **可扩展脉冲网络**（ALADE‑SNN）实现增量学习的能耗优势。 |
| **8. 3D 点云、几何重建与新视图合成** | 点云偏移预测、光谱‑混合、Gaussian Splatting、全局 3D‑GS | *PO3AD*、*SAAO*、*HyperGS*、*GaussTR*、*CATSplat*、*Gaussian Billboards* | ① **点偏移学习**（PO3AD）在点云异常检测上取得显著 AUC 提升；② **光谱‑mixing + GFT**（SAAO）提升黑盒攻击转移率；③ **Gaussian Splatting** 系列（HyperGS、Gaussian Billboards）在高维（光谱、纹理）渲染上实现 **10‑14 dB** 质量提升。 |
| **9. 视频理解 & 多模态对话** | 时空关系恢复、OCR‑aware 提示、跨模态过滤、长视频检索 | *Track the Answer (TEA)*、*FocusChat*、*ShotVL*、*Tell Me What to Track*、*Video‑Text VQA (TEA)*、*FocusChat* | ① **时空线索补全**（TEA）显著提升 Video‑TextVQA 召回率；② **语言引导的目标追踪**（Tell Me What to Track）通过**新目标检测平衡**提升 3.4% mAP；③ **长视频 LLM** 采用 **空间‑时间过滤**（FocusChat）在视觉噪声抑制方面达到 10× Token 规模下降。 |
| **10. 模型压缩、加速与高效推理** | Token 合并再训练、层级稀疏、混合视觉‑语言加速 | *Faster Vision Mamba*、*R‑MeeTo*、*FastVLM*、*Feather*、*CompactFlowNet*、*R‑MeeTo* | ① **快速再训练**（R‑MeeTo）在 5‑17 min 内恢复 Vision‑Mamba 的准确率；② **FastViTHD** 与 **Feather** 通过 **多阶段均匀采样** 与 **视觉 token 剪枝** 解决高分辨率 VLM 的吞吐瓶颈；③ **移动端光流**（CompactFlowNet）实现 iPhone 8 实时 60 FPS。 |

> **整体趋势**：  
> - **大模型+轻量化** 成为主流：在保持大模型性能的同时，用 **Token‑merge+快速微调**、**Prompt‑style 参数**实现秒级部署。  
> - **跨模态融合** 趋向 **Prompt‑learning**、**Query‑based** 设计，以极少额外参数实现相机‑LiDAR / Radar‑Camera 融合。  
> - **生成模型** 正从“高质量图像生成”向 **可编辑、可追踪、可审计**（水印、编辑、合成‑审计）转变。  
> - **事件相机 & 脉冲网络** 通过 **全脉冲端到端** 实现 **超低功耗**、**高帧率** 推理，适配嵌入式机器人。  
> - **OOD / 开放世界** 评测框架（SPHERE、ShiftedBronzes、OpenViewer）不断细化空间/语义盲点，为安全部署提供更细粒度的基准。  
> - **自监督 & 生成式数据增强**（DDPM vs PGGAN、Consistent Diffusion）在小样本、医学影像领域的效果日渐明显。  

---

## 2. 代表性工作与细节拆解

以下按每篇论文的 **核心贡献、技术要点、任务场景、实验结果** 逐条列出，便于快速查阅。所有专有名词保持原英文。

### 1️⃣ 深度度量学习（Deep Metric Learning）

| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验/数据 |
|----|------|----------|----------|------------|
| 1 | **Three Things to Know about Deep Metric Learning** | ① 提出 **可微分代理损失** 近似整个训练集的检索指标 Recall@k；② **Pairwise‑mixup** 在相似度层面实现批量大小倍增；③ 通过 **基础模型初始化**（大规模预训练视觉编码器）提升开放集检索效果。 | - 代理损失在 **大批次**（≈全训练集）上计算，GPU‑内存突破通过 **分块累加**；- Mixup 在标量相似度上直接混合，避免图像级混合导致语义漂移。 | 在 **Stanford Online Products、In-Shop Clothes、VehicleID** 等主流基准上，使用 **Mamba‑Large** + 代理损失几乎 **解锁**（Recall@1 > 90%）。 |

### 2️⃣ 多模态 3D 检测（PromptDet）

| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验/数据 |
|----|------|----------|----------|------------|
| 2 | **PromptDet: A Lightweight 3D Object Detection Framework with LiDAR Prompts** | 将 **LiDAR 信息** 以 **Prompt** 形式注入相机‑only 检测网络，额外参数 < 2%。 | - **Prompt‑like 设计**：可在推理时选择关闭 LiDAR，仅使用相机；- **轻量化融合**：在 BEVDet/BEVDepth 基础上添加少量可学习的 LiDAR‑prompt 参数。 | 在 **nuScenes** 上：mAP 提升 **22.8%**，NDS 提升 **21.1%**；关闭 LiDAR 时仍有 **2.4%/4.0%** 的增益，推理时几乎无延迟。 |

### 3️⃣ 程序化图案编辑（Pattern Analogies）

| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验/数据 |
|----|------|----------|----------|------------|
| 3 | **Pattern Analogies: Learning to Perform Programmatic Image Edits by Analogy** | 首次用 **“图案类比”(pattern analogy)** 来实现 **程序化编辑**（结构化、可编程的图案修改）。 | - 引入 **DSL SplitWeave** 生成高质量合成类比数据；<br>- **TriFuser**（基于 Latent Diffusion Model）解决 LDM 在图案编辑时的 **模式崩塌**。 | 在真实艺术家提供的 500+ 图案上，编辑保真度 ≥ 92%，对未见风格的 **零样本泛化** 仍保持结构一致性。 |

### 4️⃣ 双语义相似监督（DuSSS）

| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验/数据 |
|----|------|----------|----------|------------|
| 4 | **DuSSS: Dual Semantic Similarity‑Supervised Vision‑Language Model for Semi‑Supervised Medical Image Segmentation** | 将 **VLM** 用于 **伪标签提升**，并通过 **双重对比学习 (Dual Contrastive Learning, DCL)** 消除跨模态噪声。 | - **Semantic Similarity‑Supervision (SSS)**：依据 **分布式不确定性** 进行语义相似度监督；<br>- VLM‑guided 伪标签生成用于 **一致性正则化**。 | 在 **QaTa‑COV19、BM‑Seg、MoNuSeg** 三数据集上 Dice 分别达到 **82.5% / 74.6% / 78.0%**，显著超越传统半监督基线（≈5‑10%）。 |

### 5️⃣ Vision Mamba 加速（Faster Vision Mamba）

| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验/数据 |
|----|------|----------|----------|------------|
| 5 | **Faster Vision Mamba is Rebuilt in Minutes via Merged Token Re‑training** | 提出 **R‑MeeTo** 框架：**Token‑merge + 快速再训练**（几分钟）恢复模型压缩后的精度。 | - 与 **剪枝** 不同，**合并** 保留更多信息；<br>- **3 epoch** 即可提升 **35.9%** 精度；<br>- **Vim‑Ti / Vim‑S / Vim‑B** 分别在 **5/7/17 min** 完成再训练，推理加速 1.2‑1.5×，精度下降 ≤ 1.3%。 | 在 **ImageNet‑1K** Top‑1 下降 ≤ 0.9%（原始 79.1% → 78.2%），验证了 **快速恢复** 的可行性。 |

### 6️⃣ 视频 TextVQA（TEA）

| 编号 | 论文 | 关键贡献 | 方法亮点 | 实验/数据 |
|----|------|----------|----------|------------|
| 6 | **Track the Answer: Extending TextVQA from Image to Video with Spatio‑Temporal Clues** | 设计 **TEA** 框架恢复 **时空关系**，并加入 **OCR‑aware** 线索提升问答质量。 | - **补全时空关系**：通过 **时间轨迹匹配** 融合多帧；<br>- **OCR‑aware clue** 引入文本检测的位置信息做辅助。 | 在 **MSRVTT‑TextVQA、ST‑VQA** 等公开数据集上，**整体准确率提升 12‑18%**，对长文本问题尤为显著。 |

### 7️⃣ 图像
