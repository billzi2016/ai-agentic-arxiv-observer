# 2024-07-16 · cs.CV · Part 1/1

> 论文数：120 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑07‑16 计算机视觉（cs.CV）当日研究动态报告**  
（共 120 篇最新 arXiv 论文，全文依据摘要撰写，未添加任何未出现的信息）

---

## 1️⃣ 本日热点概览

| 方向 | 代表性技术/概念 | 关键突破 | 主要应用场景 |
|------|----------------|----------|--------------|
| 医学影像分割 & 参数高效微调 | LoRA‑PT、MAGIC、Any2Seg、SI‑AB、MAMMI、Spectral‑Transfer | 采用低秩适配、统一模态聚合、知识蒸馏、频谱分析等手段，在保持或提升分割精度的同时将可训练参数量降低 30%‑90% | 脑结构（海马体）分割、全景多模态语义分割、病灶检测、模型解释 |
| 大规模视觉‑语言模型（LVLM）驱动的情感/指令/推理 | Large Vision‑Language Models as Emotion Recognizers、VISA、REVERIE、Turbo、SDPT、Reflective Instruction Tuning、CIC‑BART‑SSA | 通过少样本、零样本、Chain‑of‑Thought、反思式指令微调等，使 LVLM 在情感识别、视频对象分割、可控制生成、加速推理等任务上达到或超越专用模型 | 医疗情感认知、视频交互、可控图像生成、跨模态检索 |
| Transformer 与注意力的高效替代 | PADRe、Token Clustering Transformer (TCFormer)、Relation‑DETR、SGIFormer、DiT‑MoE、AFIDAF、AFIDAF、AFIDAF…… | 通过多项式注意力、动态 token 聚类、显式位置关系先验、稀疏专家路由等手段，将自注意力的 **O(N²)** 计算削减至 **O(N)** 甚至线性，并在分类、检测、分割、3D 实例分割等任务上保持/提升精度 | 通用视觉识别、目标检测、3D 点云分割、超大规模生成模型 |
| 3D 重建、Gaussian Splatting 与动态场景 | Gaussian Splatting Lucas‑Kane、Ev‑GS、I²‑SLAM、DreamCatalyst、Animate3D、TeethDreamer、MergeNet、MVG‑Splatting、SLF Auto‑Labeler、Click‑Gaussian | 引入运动约束、事件相机、逆向成像、扩散逆过程、视图扩散、边缘预测等多种创新，实现**高动态、少相机移动**的稀疏视角 3D 重建，且训练/推理成本大幅下降 | 虚拟现实、机器人导航、牙科远程监测、实时 3D 场景编辑 |
| 城市/地图生成与规划预测 | COHO、UP‑Diff、UrbanWorld、MapDistill、UP‑Diff、UrbanWorld、UP‑Diff | 采用图‑自动编码器、跨模态扩散、知识蒸馏、文本‑到‑3D 生成等，能够在数千座美国城市或真实遥感图像上生成结构合理、风格多样的城市布局与未来变化 | 城市规划、遥感分析、智能交通、AR/VR 城市建模 |
| 多模态感知与协同感知 | MAGIC、Any2Seg、MAGIC、ParCon、SFPNet、SFPNet、Fused‑modality‑agnostic Seg、Multimodal‑centric CVPR‑style | 通过模态聚合、任意模态选择、并行模块、稀疏焦点点等方式，解决 **模态失效/不对称**、传感器噪声、跨模态对齐等痛点，实现鲁棒且高效的多模态语义分割、点云分割 | 自动驾驶、夜视/灾害场景、多传感器融合 |
| 视频/时序建模与长程预测 | PADRe 3D‑Object Detection、Mask‑VD、Temporal Consistency Stereo、Gated Temporal Diffusion、Progressive Pretext Task Learning (PPT)、QVD、Mask‑VD | 引入**时序注意力、帧间差异掩码、双空间迭代、跨帧图一致性**，显著提升视频目标检测、光流/光谱一致性、长程动作预测的鲁棒性与计算效率 | 视频检索、自动驾驶、机器人行为预测 |
| 隐私/安全 & 生成模型攻击 | Diff‑MI、TGIF、Self‑Guided Minority Sample、Model‑Inversion Attack、Reflection‑Instruction Tuning (防止幻觉) | 利用条件扩散、专用数据集、对抗样本引导、统计特征约束等，对抗模型反演或提升检测鲁棒性 | 医疗数据保护、数字媒体取证、合成媒体鉴别 |
| 评测、工具链与基础设施 | VLMEvalKit、FIRE、FIRE‑Bench、CIC‑BART‑SSA 数据增强、QVD 量化、Beta Sampling、Turbo 信息度加速、Clip‑guided Stage‑1Auto‑Labeler | 开源统一评测框架、跨模型数据集、训练/推理加速策略、量化/采样优化，降低复现成本，加速模型迭代 | 研究复现、行业落地、模型压缩、跨模态 benchmark |
| 其它创新探索 | Affective Behavior Analysis、AU‑vMAE、CIC‑Ctrl‑CIC、CIC‑BART‑SSA、Nu‑Eye Online Retrieval、FoodMem、Siamese Transformer Networks、NeuroSurfEmb、Radiance‑field Poisoning (IPA‑NeRF) 等 | 从 **情感行为分析、图像金字塔微调、少样本 FAU 检测、跨模态指令生成、实时饮食分割** 到 **对神经辐射场的后门攻击**，展示了计算机视觉在医学、娱乐、工业、AI 安全等多元化的前沿探索 | 细分应用、跨学科创新、AI 安全 |

> **核心趋势**：  
> 1. **参数高效微调（PEFT）** 与 **模态‑无关特征学习** 成为医学与多模态视觉的主流手段。  
> 2. **大模型的少/零样本能力** 成熟，配合 **Chain‑of‑Thought**、**反思式指令** 等技术，可在不大规模标注的情况下完成复杂推理任务。  
> 3. **自注意力的高效替代**（多项式注意力、专家路由、token 聚类）在提升速度的同时保持甚至超越传统 Self‑Attention。  
> 4. **Gaussian Splatting 与扩散逆过程** 成为 **稀疏视角 3D 重建** 的新范式，结合光流、事件相机等新型感知融合效果显著。  
> 5. **城市/地图生成** 与 **遥感‑到‑3D** 的跨模态扩散模型正快速发展，为智能规划提供数据‑驱动的“预测‑编辑”能力。  
> 6. **安全与隐私** 的对抗/防御研究同步在生成模型、模型逆向与视觉‑语言系统中展开，多数据集和新评测框架正在形成。

---

## 2️⃣ 细分方向深度解读

### 2.1 医学影像分割 & 参数高效微调（PEFT）

| 编号 | 题目 / 方法 | 核心贡献 | 关键技术 | 实验/数据 |
|------|-------------|----------|----------|-----------|
| **[1]** | **LoRA‑PT** – Low‑Rank Adapting UNETR for Hippocampus Segmentation | 首次在 UNETR 上使用 **tensor‑SVD** 将 Transformer 参数划分为低秩/残差两部分，仅更新低秩张量，实现 **参数更新量大幅削减** 的同时在三个公开海马体数据集上超越所有 SOTA PEFT | 参数矩阵三阶张量分解 → 仅更新主奇异值/向量 | BraTS2021→海马体迁移，中等‑高分割精度 |
| **[12]** | **I$^2$‑SLAM** – Inverting Imaging Process for Robust Photorealistic Dense SLAM | 将 **线性 HDR 辐射图** 融入 SLAM，显式建模运动模糊、曝光、白平衡等成像过程，提升手持视频 SLAM 的鲁棒性 | 多姿态图像融合 + 成像模型联合优化 | 可直接用于 NeRF / Gaussian Splatting 作为前端 |
| **[15]** | **The Devil is in the Statistics** – Statistics‑aware Semi‑supervised Medical Segmentation | 发现 **域间统计差异** 导致伪标签质量下降，并提出 **多统计分支 + 统计聚合分支**；同时通过直方图匹配与随机 BN 生成多样化统计，模拟未见域 | 多统计‑Individual 与 Aggregated 双支路 | 在三大医学数据集上显著提升 SOTA |
| **[16]** | **Mask‑Free Medical Model Interpretation (MAMMI)** | 利用 **Vision‑Language Model** 替代像素级标注进行 **神经元概念标注**，实现无掩码的医学网络解释 | VLM 语义映射 → 神经元概念 | 在 NIH Chest X‑Ray 上验证，效果优于传统解释方法 |
| **[17]** | **Exploring connections of spectral analysis and transfer learning in medical imaging** | 用 **功率谱密度** 分析预训练/细调模型对频谱快捷方式的敏感性，提出 **数据编辑** 以改变模型抗 Shortcut 学习能力 | 频谱分析 + 源数据编辑 | 对自然图像 vs 医学图像预训练模型进行对比 |
| **[14]** | **Learning Modality‑agnostic Representation for Semantic Segmentation from Any Modalities** (Any2Seg) | 通过 **语言‑引导语义关联蒸馏 (LSCD)** 与 **模态‑无关特征融合 (MFF)**，实现任意模态组合下的稳健语义分割 | LSCD (LanguageBind) + MFF | 在四模态基准上 SOTA，尤其在模态缺失情况下 +19.79 mIoU |
| **[11]** | **Centering the Value of Every Modality** (MAGIC) | 提出 **多模态聚合模块** + **任意模态选择模块**，实现 **模态中心化**，在多模态设置下参数削减 60% 且在新模态‑agnostic 场景提升 19.41 mIoU | Plug‑and‑play 2‑模块 | 在公开多模态分割基准上突破 SOTA |
| **[13]** | **Flatfish Lesion Detection** | 首次构建 **FlatIMG** 平面鱼类病变数据集，并使用 **GAN‑生成** 与 **部位分割专线** 提升 12% 检测精度 | GAN 影像增强 + 部位专属检测器 | 兼容 Salmon 病变数据集验证 |
| **[18]** | **NAMER** – Non‑Autoregressive Modeling for Handwritten Mathematical Expression Recognition | 将 **视觉感知分词 (VAT)** 与 **并行图解码 (PGD)** 融合，显著提升解码速度（13.7×）和整体 FPS，且在 CROHME 等数据集上取得 0.6%‑2% AP 提升 | 非自回归、并行图解码 | 统一识别产出 + 大幅加速 |
| **[52]** | **Probing the Efficacy of Federated Parameter‑Efficient Fine‑Tuning of Vision Transformers for Medical Image Classification** | 系统评估 **LoRA、VPT、低秩视觉提示、块式注意力微调等** 在 **联邦学习** 场景下的 trade‑off，发现 **每降低 10× 参数交换** 会导致约 4% 精度下降，推荐在医学域采用 **医学基础模型** 而非通用 ViT | 联邦 PEFT 基准 | 多数据中心、非 IID、OOD 实验 |
| **[56]** | **DiNO‑Diffusion** – Scaling Medical Diffusion via Self‑Supervised Pre‑Training | 采用 **自监督** 训练的大规模 **Latent Diffusion**（DiNO 条件）在 868k 未标注 CXR 上实现 FID 4.7；下游可用于 **数据增广**（+20% AUC）与 **零样本分割**（84.4 % Dice） | 大规模无标签自监督 + LDM | 跨 CXR、CT、MRI 迁移实验 |
| **[57]** | **MergeNet** – Explicit Mesh Reconstruction from Sparse Point Clouds via Edge Prediction | 将网格重建转化为 **局部边缘连接预测**，通过 **距离回归过滤** 生成高质量三角网格，显著优于同类显式方法 | Edge‑distance 回归 + 局部特征网络 | 合成与真实扫描数据集均取得 SOTA |
| **[63]** | **CCVA‑FL** – Cross‑Client Variations Adaptive Federated Learning for Medical Imaging | 通过 **DiT‑based 生成
