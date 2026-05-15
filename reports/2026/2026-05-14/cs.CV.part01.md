# 2026-05-14 · cs.CV · Part 1/1

> 论文数：161 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑14 cs.CV 每日研究动态报告  

**数据概览**：本日共收录 161 篇 cs.CV 论文，涉及 **医学影像分割、遥感与多模态融合、生成式扩散模型、视频‑视觉‑语言 (VLV) 大模型、3D 重建与几何建模、机器人与强化学习、视觉‑语言‑推理、模型压缩与加速、以及新颖 benchmark 与评测框架** 等多个热点方向。下面我们按主题对这些工作进行系统梳理与评估，力求兼顾 **完整性** 与 **可读性**，并对每篇论文的核心贡献、技术要点、任务场景与实验亮点进行简要概述（所有专有名词、模型名称、数据集均保持原英文形式）。

---

## 1. 医学影像与生物信号分析  

| # | 论文标题 | 关键技术 | 任务/数据集 | 主要贡献 |
|---|----------|----------|------------|----------|
| 1 | **Automatic Landmark‑Based Segmentation of Human Subcortical Structures in MRI** | Global‑to‑Local 网络 + 16 关键点检测 + 结构化后处理 |  MRI 子皮层结构分割（Harvard‑Oxford Atlas） | 首次在深度网络中显式模拟手工分割协议，利用 16 个解剖标记提升边界一致性。 |
| 3 | **Generative Deep Learning for Computational Destaining and Restaining of Unregistered Digital Pathology Images** | cGAN + 染色归一化 + 强度校准前处理 |  跨机构前列腺活检 WSIs（BWH → Stanford） | 在未配准的真实外部数据上实现 0.854 PCC、0.699 SSIM，证明仅靠前处理即可实现跨域迁移。 |
| 6 | **PhyMotion: Structured 3D Motion Reward for Physics‑Grounded Human Video Generation** | 3D SMPL ↔ MuJoCo 物理仿真 + 多维运动奖励 |  人体视频生成（autoregressive / bidirectional） | 通过“运动可行性、接触、动力学”三维度奖励显著提升人类评估分（+68 Elo），兼容 RL 后训练。 |
| 10 | **ICED: Concept‑level Machine Unlearning via Interpretable Concept Decomposition** | 多模态大语言模型构建概念词表 + 稀疏非负分解 |  Vision‑Language Model (VLM) 知识忘除 | 在实例层面实现细粒度概念抑制，保留同图其他语义，实验显示忘记更彻底且不损模型效能。 |
| 14 | **InsightTok: Improving Text and Face Fidelity in Discrete Tokenization for Autoregressive Image Generation** | 内容感知感知损失 + 16k 码本，16× 下采样 |  离散‑token‑AR 生成（文本、面孔） | 在保持整体重构的前提下，实现文字可读性提升 40%+、面部细节提升 30%+。 |
| 15 | **IG‑Diff: Complex Night Scene Restoration with Illumination‑Guided Diffusion Model** | 夜景数据集（亮度＋天气）+ 照明引导模块 |  夜间低光＋多因素退化图像恢复 | 首次在统一 diffusion 框架中嵌入照明引导，实现纹理保真与多重噪声的协同去除。 |
| 16 | **AnyBand‑Diff: A Unified Remote Sensing Image Generation and Band Repair Framework with Spectral Priors** | 双随机遮挡 + 物理引导采样 + 多尺度物理损失 |  多光谱遥感图像生成与光谱恢复 | 通过谱先验与物理‑guided 采样，显著降低光谱失真，提升对科学任务的可用性。 |
| 17 | **Learning with Semantic Priors: Stabilizing Point‑Supervised Infrared Small Target Detection via Hierarchical Knowledge Distillation** | 冻结视觉基础模型 (VFM) + 双层知识蒸馏 + SCAM |  红外小目标检测（点标注） | 通过 VFM‑驱动的层次蒸馏缓解伪标签噪声，提升检测精度与训练稳定性。 |
| 18 | **Delta Forcing: Trust Region Steering for Interactive Autoregressive Video Generation** | Trust‑Region Policy Optimization 思路 + Δ‑一致性估计 | 交互式 AR 视频生成（需快速响应） | 在教师‑学生框架中加入自适应信任域，有效抑制漂移，保持响应灵敏。 |
| 19 | **Dual‑Latent Collaborative Decoding for Fidelity‑Perception Balanced Image Compression** | SQ 连续潜码 + VQ 离散码 + MoDE 解码专家协作 |  学习图像压缩（不同比特率） | 将结构/感知两种潜码分工解码，显著提升感知‑保真双目标平衡。 |
| 21 | **Systematic Discovery of Semantic Attacks in Online Map Construction through Conditional Diffusion** | MIRAGE 利用扩散模型潜空间搜索语义扰动 |  自动驾驶 HD Map 生成（nuScenes） | 发现两类语义攻击（边界删除 / 注入），在防御下仍保持 80%+ 真实感，凸显语义攻击的威胁。 |
| 22 | **SceneForge: Structured World Supervision from 3D Interventions** | Infinigen + Blender 可编辑 3D 世界 + 交互式干预采样 |  多视角/跨视角的多模态学习 | 通过显式世界状态编辑生成对齐的多视角、跨模态标注，显著提升对象删除/场景删除指标。 |
| 23 | **DermAgent: A Self‑Reflective Agentic System for Dermatological Image Analysis** | 多工具协同 (7 个视觉/语言模块) + 回溯审计 Critic |  皮肤病诊断、概念标注、临床报告生成 | 引入检索+审计机制，零样本下在 5 大皮肤基准上超 GPT‑4o 17.6% 准确率提升。 |
| 24 | **Think When Needed: Adaptive Reasoning‑Driven Multimodal Embeddings with a Dual‑LoRA Architecture** | 双‑LoRA 适配器 + 自监督路由门 |  多模态检索 (MMEB‑V2) | 通过按需生成 Chain‑of‑Thought，显著降低推理成本 (3‑5% 参数) 并提升检索质量。 |
| 25 | **ClickRemoval: An Interactive Open‑Source Tool for Object Removal in Diffusion Models** | 仅点击‑驱动的自注意力调制 + Stable Diffusion |  任意图像对象擦除 | 零训练、零掩码，交互友好，定量/用户研究均优于同类工具。 |
| 28 | **Reduce the Artifacts Bias for More Generalizable AI‑Generated Image Detection** | GAN‑Based 上采样 + Separate Expert Fusion (LoRA) |  AI‑生成图像检测（13 个基准） | 通过引入 GAN‑artifact 方向
