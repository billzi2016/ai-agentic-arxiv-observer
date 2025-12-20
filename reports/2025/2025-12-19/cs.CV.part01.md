# 2025-12-19 · cs.CV · Part 1/1

> 论文数：105 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑19 cs.CV 当日研究动态报告  

**总览**  
本日 cs.CV 版块共收录 105 篇论文，涉及 **医学影像重建/分割、扩散生成、跨模态大语言模型 (MLLM/VLM)、通用/基础模型、三维重建与渲染、遥感与多模态地理信息、视觉定位与几何推理、病理学/数字病理、人体姿态与三维人体模型、目标检测与异常检测** 等多个细分方向。  

下面按 **研究热点** 进行归类，首先概述每个热点的整体趋势，再在 **代表性工作** 中挑选最具创新性的论文进行深度阐述，随后列出 **新颖方法**（技术点）并给出 **值得关注的趋势**（未来可能的研究热点），最后罗列 **全部 105 篇论文的核心贡献**（按主题顺序的简要摘要），确保每篇均被覆盖。  

---

## 一、热点方向概览  

| 序号 | 热点方向 | 关键技术/概念 | 主要应用场景 |
|------|----------|--------------|--------------|
| 1 | **医学影像重建 & 通用重建模型** | 深度解卷 (Unrolled) 框架、可扩展的深度模型、跨协议/跨模态统一重建 | MRI、CMR、fastMRI、超声、CT、胸片、全身超声等 |
| 2 | **医学图像分割 & 零样本/合成数据** | 合成数据 + domain randomization、条件化分割、跨投影通用 | 心脏 MRI、胸片器官分割、超声乳腺肿瘤、FLAIR 病灶、全身解剖分割 |
| 3 | **跨模态大语言模型（MLLM/VLM）** | 属性绑定、对比解码、知识图一致性奖励、可插拔 Prompt/LoRA、低资源适配 | 医学 VQA、文档理解、视觉问答、可解释推理、零样本分类 |
| 4 | **扩散模型的加速、控制与多模态** | 单步扩散蒸馏、特征缓存、层级指导（EMA‑G、EMAG）、可编辑背景生成 | 图像融合（全色、全景融合、遥感）、视频对象插入、文档背景、AIGC 细粒度控制 |
| 5 | **通用/基础模型（Foundation Models）** | 多谱段 token 化、跨尺度 patch 嵌入、可伸缩的 RS‑FM、Universal Conditioning、参数可扩展的 UNet‑like 结构 | 光学遥感、全波段卫星影像、跨传感器、跨分辨率、全景式 MRI |
| 6 | **三维重建、3D‑Gaussian、NeRF‑类** | 3D Gaussian Splatting、几何一致性正则、可微分 4‑DoF 优化、从单图到多模态 3D 场景 | 游戏/CG 场景、虚拟数字孪生、AR/VR、机器人交互、动漫角色 |
| 7 | **遥感与大尺度视觉理解** | 超高分辨率 RS‑MLLM 基准、跨视角检索、跨模态海拔/光谱对齐、全球洪水分割 | 城市热岛、植被指数、灾害监测、舰船/航空遥感、跨国生态监测 |
| 8 | **视觉定位、姿态、构图估计** | 仿射对应全局优化、几何一致的全局描述子、实时立体增强、稀疏时序立体 | 自动驾驶、机器人 SLAM、AR/VR 相机标定、动态场景定位 |
| 9 | **视觉/语言模型的鲁棒性与公平性** | 对抗鲁棒性、数据集公平性审计、视觉遮挡/解释加速、跨模型可解释性 | 医疗 AI 合规、自动驾驶安全、AI 监管、偏见检测 |
|10 | **行为与交互建模（视频、HOI、机器人）** | 递归记忆、跨模态 LLM 生成、Diffusion‑驱动视频推理、元学习策略 | 视频问答、机器人模仿学习、交互式虚拟人物、异常检测 |

---

## 二、代表性工作（每个方向挑选 1‑2 篇）

### 1️⃣ 医学影像：**SDUM – Scalable Deep Unrolled Model**  
- **核心贡献**：首个 **全协议、全模式** 的 MRI 重建框架，使用 **Restormer** 作为图像重建器、learnable coil sensitivity estimator (CSME)、采样感知加权数据一致性 (SWDC)、以及 **Universal Conditioning (UC)** 对 cascade 索引和协议元信息进行调制。  
- **方法亮点**：模型深度与 PSNR 近似对数关系（r=0.986），可预测性能增益；一次训练即可覆盖 **CMRxRecon2025 四大赛道**，无需任务微调，整体提升 0.5‑1.0 dB。  
- **实验对象**：多中心、多疾病、5 T、儿科 MRI 数据集；在 CMRxRecon2024 超越 PromptMR+ 0.55 dB；在 fastMRI brain 超 1.8 dB。  

### 2️⃣ 医学分割：**AnyCXR – 任意姿态胸片解剖分割**  
- **核心贡献**：仅用 **多阶段域随机化合成数据**（>100k 语义精准的 CT → X‑ray 投影）与 **Conditional Joint Annotation Regularization (CAR)**，实现 **54** 解剖结构在 **PA / Lateral / Oblique** 任意投影角度的零样本分割。  
- **方法亮点**：CAR 通过潜空间解剖一致性约束弱/不完整标注；模型一次训练即可在真实多中心数据上实现 **>90%** 的 DSC，支持心胸比例、脊柱曲度、疾病分类等下游任务。  

### 3️⃣ MLLM 体系：**ABE‑CLIP – Training‑Free Attribute Binding Enhancement**  
- **核心贡献**：在 **CLIP** 基础上通过 **Semantic Refinement Mechanism** 重写属性/对象 token，随后利用 **Local Token‑Patch Alignment** 计算局部相似度并聚合，显著提升属性‑对象绑定（在多个属性数据集上超过需要 10‑倍数据的有监督方法）。  
- **创新点**：完全 **training‑free**，只需对输入文本做一次轻量后处理，即可在 **Compositional Image‑Text Matching** 任务上突破全局表示的瓶颈。  

### 4️⃣ 扩散模型加速：**ProCache – Constraint‑Aware Feature Caching**  
- **核心贡献**：针对 **Diffusion Transformers (DiTs)**，提出 **非均匀缓存策略**（依据特征变化率动态生成）与 **Selective Computation**（只在关键深层块和重要 token 上重新计算），实现 **2.9×** 推理加速，几乎不损失图像质量。  
- **实验验证**：在 **PixArt‑α** 与 **DiT‑b/2** 上的 ImageNet‑512、LSUN‑Bedroom 生成任务均展示品质‑速度的最佳折中。  

### 5️⃣ 通用遥感模型：**Any‑Optical‑Model (AOM)**  
- **核心贡献**：首个 **任意波段/分辨率** 的光学遥感基础模型。引入 **Spectrum‑Independent Tokenizer** 为每个光谱通道分配独立嵌入，配合 **Multi‑Scale Adaptive Patch Embedding** 与 **Channel‑wise Self‑Supervised Masking**，实现对 **缺失波段、跨传感器、跨尺度** 场景的鲁棒推理。  
- **实验**：在 Sentinel‑2 / Landsat / HLS 等 10+ 数据集上，对 **Band‑Missing / Cross‑Sensor / Cross‑Resolution** 三类挑战均获得 **SOTA**。  

### 6️⃣ 3D‑Gaussian 与新颖渲染：**G3Splat – Geometrically Consistent Generalizable Gaussian Splatting**  
- **核心贡献**：突破仅靠视图合成的局限，加入 **几何先验约束**（相机‑不变的姿态正则、深度一致性）与 **自监督遮挡掩码**，在 **RE10K** 上实现 **几何一致性、姿态估计、Novel‑View Synthesis** 三方面的 SOTA，且对 **ScanNet** 零样本迁移表现优异。  

### 7️⃣ 超高分辨率遥感 MLLM：**RSHR‑Bench**  
- **核心贡献**：建立 **4 k‑至 30 k 像素** 超大分辨率遥感图像基准（5 329 张），覆盖 **VQA、Open‑ended VQA、Caption、Single‑image Eval** 四类任务。通过 **对抗过滤 + 人工核验** 大幅降低语言偏置，使得 **文本‑Only LLM** 的性能远低于视觉模型，真实检验了视觉理解能力。  

### 8️⃣ 可解释性与公平性：**Medical‑VLM Hallucination Mitigation (ARCD / CheXPO‑v2)**  
- **ARCD**：基于 **Anatomical Region‑Guided Contrastive Decoding**，在 token、attention、logits 三层动态 re‑weight，实现对胸片、CT、脑 MRI、眼部超声等多模态医学 VLM 的 **区域化抗幻觉**。  
- **CheXPO‑v2**：引入 **Knowledge‑Graph Consistency Reward**（Disease‑Relation‑Anatomy 三元组），配合 **hard‑example mining**，在 **MIMIC‑CXR‑VQA** 上仅用 5 k 样本即达最新 SOTA。  

### 9️⃣ 行为/视频推理：**VideoDetective**  
- **核心贡献**：针对 **Long‑Video QA**（≥ 1 h，3600 帧）提出 **question‑aware memory token** 与 **分段递归压缩** 机制，仅用 32 k 上下文即可在 **2 min、37 GB** GPU 里完成推理，显著降低记忆与计算瓶颈。  

### 10️⃣ 医疗大模型公平性审计：**Medical Imaging AI Competitions Lack Fairness**  
- **核心贡献**：系统分析 241 场医学影像竞赛（458 任务），从 **数据代表性** 与 **FAIR 可复用性** 两大维度发现 **地域/模态偏差** 与 **许可证/文档缺失** 严重，提示当前基准难以直接转化为临床可用。  

---

## 三、新颖方法一览（技术关键词）

| 编号 | 方法名称 | 关键技术点 | 适用场景 |
|------|----------|-----------|----------|
| 1 | **Restormer‑based Unrolled MRI** (SDUM) | Restormer + CSME + SWDC + UC | 多协议 MRI 重建 |
| 2 | **Canonical UV‑Map + Multi‑image Fine‑tuning** (Pro‑Pose) | UV 空间解耦、姿态再定位、跨服装 Occlusion 建模 | 人像重构、虚拟试穿 |
| 3 | **Latent Masking + Automated Readability Optimization (ARO)** (Text‑Conditioned Background) | 软遮挡、WCAG‑2.2 对比度自适应、页面层次分离 | 文档生成、自动化排版 |
| 4 | **Physics‑Informed World Model (PhysFire‑WM)** | 结构化物理先验 + Cross‑task Collaborative Training (CC‑Train) | 火灾蔓延预测 |
| 5 | **LG‑CLIP** (Synthetic prototypes) | LLM‑驱动 Prompt → Diffusion 生成类原型图 → 单视觉编码器对齐 | 零样本分类、轻量 VLM |
| 6 | **ABE‑CLIP** | Semantic Refinement + Local Token‑Patch Alignment | 属性‑对象匹配 |
| 7 | **SWDC** (in SDUM) | 采样感知加权数据一致性 | MRI 重建噪声抑制 |
| 8 | **Affine‑Correspondence Global Solver** | 两多项式闭式求解、已知垂直方向 | 多摄像头姿态估计 |
| 9 | **ARCD** | 解剖掩码驱动的三层 Contrastive Decoding (token/attention/logits) | 医学 VLM 抗幻觉 |
|10 | **Fose**
