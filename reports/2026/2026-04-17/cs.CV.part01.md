# 2026-04-17 · cs.CV · Part 1/1

> 论文数：105 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑17 计算机视觉（cs.CV）学术舆情动态报告**  
（共 105 篇论文，覆盖生成模型、基础模型、跨模态检索、医学影像、三维视觉、鲁棒性、增量学习、评测基准以及行业落地等多条前沿热点）

---

## Ⅰ. 热点概览

| 序号 | 主题方向 | 代表性工作 | 关键技术 | 主要任务/应用 |
|------|----------|-----------|----------|----------------|
| 1 | 医学影像生成与重建 | **CLIMB**、**Diffusion Auto‑Encoder for Handheld Fundus**, **SPLIT**, **Noisier2Inverse**, **PolarMAE** | 状态空间 (State‑Space) 扩散、Gaussian‑aligned AE、无监督自监督、极化坐标掩码 | 脑 MRI 长期演化合成、手持眼底图像去伪、非线性层析自监督重建、光声去卷积、胎儿超声预训练 |
| 2 | 基础模型高效推理 / 适配 | **AdaVFM**, **Aligning What VLMs See and Perceive**, **Hero‑Mamba**, **MambaBack**, **SSMamba**, **HyCal**, **AHS**, **IA‑CLAHE** | LLM‑引导运行时自适应、信息流调控、Mamba‑SSM、混合局部‑全局模块、原型校准、头部合成、动态直方图均衡 | 边缘设备视觉基础模型、跨域细粒度分类、海底图像增强、Whole‑Slide图像分析、路径学图像分类、少样本增量学习、头部换脸、对比度自适应 |
| 3 | 开放词汇 / 跨模态检索 | **SIMMER**, **OVRSISBenchV2 / Pi‑Seg**, **SENSE**, **PLAF**, **STBIR**, **Co‑Edit**, **UniEditBench**, **RefereeBench**, **Mind’s Eye**, **Chain‑of‑Thought Degrades Spatial Reasoning** | MLLM 单体编码、正激励噪声、立体几何约束、像素‑语言对齐、草图‑文本协同、任务重构、多人评测、视觉抽象基准、CoT 失效分析 | 食谱图像‑文本检索、遥感开放词汇分割、立体视觉分割、3D 场景语言对齐、细粒度草图‑文本检索、图像/视频编辑评估、体育裁判智能化、视觉认知能力评估 |
| 4 | 高分辨率 / 超高清图像恢复 | **ERR**（Zero‑to‑Detail）、**LSUHDIR**、**Saturation‑Aware Blind Deblurring**, **AeroDeshadow**, **Shadow Removal Challenge**, **Vision‑Guided CLAHE** | 逐频谱分解 (ZFE/LFR/HFR)、FW‑KAN、空间‑频域混合、光照‑阴影物理建模、饱和度感知去模糊、空间‑几何引导增强 | UHD 图像增亮、阴影去除、去饱和模糊、遥感影像去阴影、局部对比度自适应 |
| 5 | 三维视觉、渲染与大规模稀疏表示 | **MambaBack**, **Splats in Splats++**, **Neural Gabor Splatting**, **CLOTH‑HUGS**, **LaviGen**, **3D‑ARD+**, **C‑GenReg**, **LOD‑Net**, **IK‑GAT**, **MambaKick**, **Tri‑Modal UAV Detection**, **CollideNet**, **FA‑GS**（未列出但提及） | Hilbert 采样、局部‑全局混合、SH‑系数加密、Gabor‑MLP、双层高斯、自动回归扩散、跨视图几何生成、局部‑全局注意力、图注意力逆运动学、状态空间动作预测、三模态融合、层次 Transformer 预测 | Whole‑Slide 组织分析、隐写、细纹理渲染、服装三维重建、三维布局生成、点云配准、3D 目标检测、实时姿态控制、体育动作预测、无人机检测、碰撞时间预测 |
| 6 | 自监督 / 无监督学习（非医学） | **Causal Bootstrapped Alignment** (视频 VI‑ReID), **LP²DH**, **SPLIT** (非线性层析), **PGUR**, **PI‑Seg**, **Co‑Edit** (任务重构), **AVRT**, **MambaKick** (动作意图), **MambaBack** (WSI) | 因果干预、原型引导、像素差哈希、跨模态自监督、任务驱动的动态重构、跨模态知识蒸馏 | 跨模态身份对齐、动态纹理分类、无监督层析、视频 ReID、开放词汇遥感、视频编辑、音视推理、体育动作预测 |
| 7 | 鲁棒性、对抗防御、可信 AI | **APC**, **AIFIND**, **DINOv3 Image Forensics**, **XAI Ranking for HNC**, **SNR‑t Bias Correction**, **Concept‑wise Attention for CBM**, **MoIR**, **Info‑Flow Alignment** | 点云对抗扰动、伪造特征锚定、冻结 ViT‑L 取证、解释性排名、频谱偏置校正、概念对齐、信息路由、信息流调控 | 3D 点云防御、增量伪造检测、图像取证、癌症预后解释、扩散模型生成质量、概念瓶颈解释、模态优势平衡 |
| 8 | 增量 / 跨域少样本学习 | **HyCal**, **P³T**, **CoAt‑CBM**, **HyCal**, **SPLIT** (自监督), **MTL/Prompt‑Tuning**（如 P³T） | 训练‑无原型校准、原型‑对齐、概念注意力、混合度量、层次抽样自监督 | 跨学科少样本类增量、3D 视觉语言微调、细粒概念瓶颈、非线性层析自监督 |
| 9 | 大规模基准与数据集建设 | **OVRSISBenchV2**, **DRSeg**, **RefereeBench**, **Mind’s Eye**, **TableSeq**, **DenTab**, **GAViD**, **AeroDeshadow (synthetic dataset)**, **DS‑TS (TST100K)**, **Camo‑M3FD**, **MMGait**, **H‑U‑V**, **GAViD**, **COVID‑Dental**（YOLOv26）等 | 多模态跨任务、跨视角、跨域、跨语言、专业标注 | 开放词汇遥感、无人机推理分割、体育裁判、视觉抽象、表格识别、表格 QA、群体情感、阴影合成、语音风格、隐蔽行人、步态、牙科诊断 |
| 10 | 行业落地案例 | **YOLOv12 AML**, **YOLOv26 牙科**, **Breakout‑picker**, **SWNet (作物除草)**, **AHA‑CLAHE**, **Dental Panoramic Radiograph**, **Exam‑Cheating Detection**, **Landslide Segmentation**, **Camouflaged Pedestrian**, **Fertilizer / Hazy Wildlife**, **Brain MRI longitudinal**, **Fundus artifact restoration**, **Borehole breakout**, **fetal US**, **patient‑wise MRI VQA**, **EEG Motor‑Imagery**, **Gaze Estimation**, **Heart Murmur Classification**, **Mouth‑motion speaker recog**, **AestheticNet**… | 各类检测、分割、分类、预测、评估、辅助诊疗 | 细粒度医疗诊断、农业除草、工程监测、安防、遥感灾害监测、无人机安全、教育防作弊、生成式医学影像、相声、环视、交互式 CAD 编辑等 |

> **总体趋势**  
> 1. **状态空间模型（Mamba/SSM）** 正在从自然语言迁移到视觉任务：AdaVFM、Hero‑Mamba、MambaBack、SSMamba、MambaKick 等均展示了在保持全局感受野的同时大幅降低计算成本。  
> 2. **多模态大语言模型（MLLM）** 从“视觉上看”向“视觉感知、推理、编辑”全链路渗透：RefereeBench、Mind’s Eye、Co‑Edit、UniEditBench、AVRT、Pi‑Seg、SENSE 等基准相继发布，推动模型从纯语言推理向严格视觉对齐、因果推理、空间‑时间推理升级。  
> 3. **自监督/无监督跨模态对齐** 采用因果干预、原型引导、噪声增强等手段提升无标签数据的利用率，尤其在 **视频 VVI‑ReID、动态纹理、层析、UAV 推理** 等领域取得突破。  
> 4. **超高清/大规模 3D 表示** 以 **Gaussian Splatting** 为核心，配合 **SH‑加密、Gabor‑MLP、Hilbert‑采样、双流 Transformer** 等创新，兼顾渲染实时性与高频细节保真。  
> 5. **评测基准化** 正在向跨模态、跨任务、跨域统一的方向演进：OVRSISBenchV2、RefereeBench、GAViD、DRSeg、TableSeq 等均提供了跨数据
