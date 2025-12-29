# 2025-12-27 · cs.CV · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑27 计算机视觉（cs.CV）日度研究动态报告  

**数据来源**：本日共收录 34 篇 arXiv 预印本文献（标题 + 摘要），全部来自 cs.CV 类别。以下报告严格依据论文摘要撰写，未进行任何捏造或推断，仅在保证信息真实性的前提下对内容进行组织、解读和归纳。

---

## 1. 当日热点概览  

| 序号 | 研究热点 | 关键关键词 | 涉及论文 |
|------|----------|------------|----------|
| ① | **大规模基础模型（Foundation Model）在细分领域的迁移与微调** | 4B 参数、Native Sparse Attention、Mixture‑of‑Experts、SAM、CLAdapter、Radiomics、Transformer backbone| 【1】Bright‑4B、【2】FluenceFormer、【8】SAM 3D、【12】Scalpel‑SAM、【18】ReFRM3D、【22】Dream‑VL/VLA、【28】CLAdapter |
| ② | **多模态融合与缺失模态鲁棒性** | 光学‑SAR 融合、质量感知动态融合、认知适配器、目标‑图像约束、跨模态对齐 | 【6】QDFNet、【14】SCAFusion、【24】Envision、【22】Dream‑VL/VLA、【30】CritiFusion |
| ③ | **三维感知、点云重建与真实感渲染** | LiDAR 图注意网络、BEV‑Fusion、KV 缓存、三维资产插入、Gaussian Splat | 【4】SuperiorGAT、【14】SCAFusion、【19】KV‑Tracker、【33】SCPainter、【8】SAM 3D |
| ④ | **可控生成与编辑（情感、涂鸦、动作、视频）** | 情感图像生成、scribble‑based 编辑、文本‑动作对齐、视频一致性、可解释动作码 | 【3】EmoCtrl、【15】DreamOmni3、【10】PGR²M、【16】CoAgent、【30】CritiFusion |
| ⑤ | **自监督、概率建模与自动回归** | Video‑GMAE、VAR Depth、自动回归流匹配、视觉自回归先验 | 【13】Video‑GMAE、【26】VAR‑Depth、【31】ARFM、【32】Neural‑ODE Registration |
| ⑥ | **医学/科学影像专用模型与评估** | 3D Brightfield 显微、放射治疗 Fluence、心脏超声、脑胶质瘤、眼部病理、心功能 ejection fraction、事件相机校准 | 【1】Bright‑4B、【2】FluenceFormer、【27】Echo‑Net、【18】ReFRM3D、【29】INTERACT‑CMIL、【5】LECalib、【11】Shock‑wave Event, 【34】CAMUS 基准 |
| ⑦ | **弱监督／半监督与小样本学习** | 半监督 SAM、稀疏差分 Transformer、细粒度奖励模型、强化学习‑人类反馈 | 【12】Scalpel‑SAM、【21】SDT、【25】FinPercep‑RM、【17】SR‑MCR |
| ⑧ | **实际应用与交互系统** | 视觉辅助盲人、子站组件检测、红外小目标检测、3D 说话人动画、面部聚类、机器人视觉规划 | 【7】SonoVision、【9】Substation Mapping、【13】Video‑GMAE (tracking)、【20】PTalker、【23】SAM‑Tracking Memory、【24】Envision、【33】SCPainter |

> **总体趋势**：  
> - **Foundation Model** 成为跨任务迁移的核心工具；从 **Bright‑4B** 的显微镜体积分割到 **SAM 3D** 的遥感建筑重建，4 B‑10 B 参数规模的通用模型正快速渗透到医学、遥感、红外等细分场景。  
> - **多模态融合** 正在从“把两模态拼在一起”向“感知模态质量、动态加权”进化，**QDFNet**、**SCAFusion**、**Envision** 展示了基于质量评估或目标‑图像约束的鲁棒融合策略。  
> - **3D 感知** 与 **点云重建** 通过图注意、缓存 KV、以及与 **Gaussian Splat** 结合的渲染管线，实现了在算力受限环境（车载、航天）下的高效、细粒度重建。  
> - **可控生成** 与 **可解释编辑** 正从“单一文字提示”扩展到 **情感、涂鸦、姿态、视频连贯性** 多维控制，实现了更符合人类交互需求的生成系统。  
> - **自监督 / 概率建模** 继续探索 **autoregressive** 与 **diffusion** 之外的生成先验（如 **Video‑GMAE**、**VAR‑Depth**），为高效表示学习提供新思路。  

---

## 2. 代表性工作详解  

### 2.1 大规模基础模型迁移  

| 论文 | 主要创新 | 方法关键要素 | 任务/数据 | 结果亮点 |
|------|----------|--------------|-----------|----------|
| **Bright‑4B** (【1】) | 首个 4 B 参数 **hyperspherical** 基础模型，用于 **无标记 3D Brightfield 显微** 的细胞器分割 | - **Native Sparse Attention**（局部、粗糙、全局混合）<br>- **Depth‑Width residual HyperConnections**<br>- **软 Mixture‑of‑Experts**<br>- **各向异性 Patch Embed**（兼容光学 PSF 与轴向压缩） | 3D Brightfield 细胞体积数据（核、线粒体等） | 在多个共聚焦数据集上显著超越 CNN 与传统 Transformer，保留细粒度结构，且无需荧光或后处理 |
| **FluenceFormer** (【2】) | 将 **Transformer** 融入 **放射治疗 Fluence map** 直接回归，实现几何感知的两阶段预测 | - **Stage 1**：全局剂量先验预测<br>- **Stage 2**：结合束几何回归 **Fluence‑Aware Regression (FAR)** 损失（体素保真、梯度平滑、结构一致、束能守恒） | 前列腺 IMRT 数据集，使用 Swin UNETR、UNETR、nnFormer、MedFormer 等不同 backbone | Swin UNETR + FluenceFormer 将能量误差降至 **4.5 %**，结构保真显著提升（p < 0.05） |
| **SAM 3D** (【8】) | 首次系统评估 **Segment Anything Model 3D** 在 **单目遥感建筑** 重建中的通用能力 | - 直接使用 SAM 3D 的 **image‑to‑3D** 基础模型<br>- **segment‑reconstruct‑compose** 流水线扩展到城市场景 | NYC Urban Dataset（建筑） | 与专门的 TRELLIS 相比，屋顶几何更连贯、边界更锐利；展示了 foundation model 在大规模 3D 重建的可行性 |
| **Scalpel‑SAM** (【12】) | **半监督** 框架，使 **SAM** 能在 **红外小目标** 检测上克服数据稀缺 | - **Hierarchical MoE Adapter**（四个白盒算子）<br>- **Prior‑Guided Knowledge Distillation**（10 % 标注数据）<br>- **伪标签生成**用于轻量下游模型 | 红外小目标数据集 | 在几乎无标注的情况下，后端模型的性能可匹配或超越全监督基线，首次展示 SAM 可通过 knowledge distillation 适配 IR 场景 |
| **CLAdapter** (【28】) | **Cluster Attention Adapter** 统一适配层，帮助 **Vision Foundation Models**（ViT、ConvNeXt）在 **10 大数据受限科学领域** 中迁移 | - 引入 **cluster centers** 与 **attention 机制** 对预训练特征进行分布相关的微调<br>- 与 CNN 与 Transformer 均兼容（2D/3D） | 生物、医学、工业、农业、材料等 10 类数据集 | 在所有任务上均刷新 SOTA，证明 “大模型+轻量适配层” 可高效跨域迁移 |

### 2.2 多模态融合与缺失模态鲁棒性  

| 论文 | 主要创新 | 融合策略 | 场景/数据 | 关键结果 |
|------|----------|----------|-----------|----------|
| **QDFNet** (【6】) | **Quality‑Aware Dynamic Fusion**：用 **learnable reference tokens** 动态评估各模态质量，针对缺失/劣化的 **Optical‑SAR** 对进行自适应加权 | - **DMQA**（动态质量评估）<br>- **OCNF**（正交约束归一化融合） | SpaceNet6‑OTD、OGSOD‑2.0 数据集（部分模态被遮蔽或噪声） | 在缺模态或质量受损情况下仍能保持检测精准度，显著领先现有方法 |
| **SCAFusion** (【14】) | 针对 **月球表面小目标** 的 **多模态 3D 检测**（LiDAR + 相机） | - **Cognitive Adapter**（轻量相机 backbone 调整）<br>- **Contrastive Alignment Module**（相机‑LiDAR 特征一致性）<br>- **Section aware Coordinate Attention**（加强小目标检测） | 基于 **Isaac Sim** 的月球环境模拟 + nuScenes 验证 | mAP 提升至 **69.7 %**（+5 %），在模拟月球场景中 mAP 达 **90.93 %**（+11.5 %） |
| **Envision** (【24】) | **Goal‑Imagery Video Diffusion**：显式对 **目标图像** 进行约束，实现 **目标驱动的视觉计划** | - **Goal Imagery Model**（区域感知交叉注意）<br>- **Env‑Goal Video Model**（首尾帧条件的 FL2V） | 机器人操控、图像编辑基准 | 达到更高的目标对齐度和空间一致性，生成的视觉计划可直接用于机器人控制 |
| **Dream‑VL / Dream‑VLA** (【22】) | **扩散语言模型**（dLLM）作为 **Vision‑Language** 与 **Vision‑Language‑Action** 的核心 backbone，克服自回归 VLM 的顺序瓶颈 | - **Dream‑VL**：在开放数据上训练，实现 SOTA dVLM 性能<br>- **Dream‑VLA**：在机器人数据上连续预训练，实现 97.2 % 成功率（LIBERO） | 多模态视觉规划、机器人任务 | 证明 diffusion-based LLM 天然具备双向推理、并行生成优势，显著加速下游微调 |
| **CritiFusion** (【30】) | **Inference‑time 语义批评 + 频谱对齐**：利用视‑语言模型和大语言模型生成 **高层语义反馈**，并在频域融合中注入结构信息 | - **CritiCore**（多模型语义批评）<br>- **SpecFusion**（频域合成） | 标准文本‑图像生成基准 | 人类偏好与美学评分均显著提升，可直接作为后处理插件使用 |

### 2.3 三维感知、点云重建与渲染  

| 论文 | 创新点 | 关键技术 | 实验平台/数据 | 成效 |
|------|--------|----------|----------------|------|
| **SuperiorGAT** (【4】) | 通过 **图注意网络** 重建受垂直束下降影响的 **稀疏 LiDAR** 点云 | - **Beam‑aware 图结构**<br>- **Gated Residual Fusion** + **Feed‑forward Refinement** | KITTI 多场景（Person / Road / Campus / City）模拟每四束缺失 | 在保持网络浅层的前提下显著降低重建误差，结构一致性优于 PointNet 与深层 GAT |
| **KV‑Tracker** (【19】) | 将 **多视几何网络** 的 **KV 缓存** 作为唯一场景表征，实现 **实时 6‑DoF 位姿追踪** | - 关键帧选择 + 双向注意力<br>- 缓存 KV 对，实现 **15×** 推理加速 | TUM‑RGB‑D、7‑Scenes、Arctic、OnePose
