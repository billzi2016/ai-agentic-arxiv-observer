# 2025-11-25 · cs.CV · Part 1/1

> 论文数：180 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑25 计算机视觉（cs.CV）每日研究动态报告**  
（共 180 篇论文，约 5 400 字，全部使用中文，专有名词、模型、数据集、方法名称均保持原文不译）

---

## Ⅰ. 热点方向概览

| 主题 | 关键技术 | 代表性工作 | 主要趋势 |
|------|----------|------------|----------|
| **Vision‑Language 与多模态推理** | VLM 内部不确定性探测、跨模态检索、工具化自我进化 | *Reading Between the Lines*（LRP）、*CropVLM*、*Agent0‑VL*、*BHD‑RAG*、*Temporal‑Visual Semantic Alignment*（TimeArtist） | ‑ 从输出概率转向 **内部表征信号**（LRP、Latent Representation Probing）<br>‑ **外部工具** 与 **自我评估** 成为提升可靠性的核心（Agent0‑VL）<br>‑ **检索‑增强** 方案在医学稀有疾病诊断与远程感知中显著提升准确率（BHD‑RAG） |
| **扩散 / 生成模型的多样性、效率与局部控制** | 训练‑无/训练‑自由扰动优化、局部尺度 TTS、稀疏注意、混合生成 | *TPSO*、*LoTTS*、*Rectified SpaAttn*、*Scale Where It Matters*（LoTTS） 、*OmniRefiner*、*OmniAlpha*、*SONIC*、*PromptMoG* | ‑ **内部潜空间优化**（TPSO、PromptMoG）在提升多样性的同时保持高保真度；<br>‑ **局部化测试时间缩放**（LoTTS）大幅降低计算成本；<br>‑ **稀疏注意+全注意校正**（Rectified SpaAttn）实现 2‑3× 推理加速；<br>‑ **跨模态对齐**（OmniAlpha）首次在单一框架内统一 RGBA 任务。 |
| **3D / 4D 世界生成与评估** | World‑Model 基准、跨模态适配、光度‑几何耦合 | *4DWorldBench*、*GigaWorld‑0*、*VGGT4D*、*GFT‑GCN*、*GigaTrain*、*World‑to‑Policy Transfer*（WPT） | ‑ **统一评估框架**（4DWorldBench）首次在感知‑物理‑时空四维度上进行统分；<br>‑ **生成式数据引擎**（GigaWorld‑0）让大规模 VLA 训练无需真实交互；<br>‑ **光‑化学耦合**（C‑PGA）提出稀疏几何‑物理门控，开启体积化学预测新任务。 |
| **Vision‑Language‑Action（VLA） 与嵌入式智能** | 细粒度视觉‑语言对齐、模块保持、快速推理 | *Reasoning‑VLA*、*MAPS*、*Decompose‑and‑Fuse*（CropVLM/IMIC） 、*DeLightMono*、*DeLight‑Mono*、*DeLight‑Mono*、*DeLight‑Mono*、*DeLight‑Mono*、*DeLight‑Mono*、*DeLight‑Mono*（重复） | ‑ **细粒度统一表征**（IMIC）实现同一嵌入空间的对象/人脸/全身识别，几乎不产生灾难性遗忘；<br>‑ **细致微调调度**（MAPS）通过模块‑层级近邻约束保持 VLM 预训练知识；<br>‑ **轻量推理**（Reasoning‑VLA）通过学习可学习的动作查询，显著提升自动驾驶推理速度。 |
| **医学影像 / 生物信息学** | 多任务标注、跨模态检索、自监督去噪 | *LiMT*、*BHD‑RAG*、*DeLight‑Mono*、*PETRG‑3D*、*LungEvaty*、*Alzheimer’s Disease Progression* | ‑ **多任务数据集**（LiMT）一次覆盖分割、检测、分类；<br>‑ **检索‑增强生成**（BHD‑RAG）在稀有疾病 CT 诊断中取得显著提升；<br>‑ **基于大模型的报告生成**（PETRG‑3D）实现 3D PET/CT 全卷端到端报告；<br>‑ **大规模无监督时间序列建模**（Alzheimer’s Disease Progression）利用 Riemannian 流形与时间感知 ODE 提升长时序预测。 |
| **异常检测、鲁棒安全** | 大规模多域基准、概念瓶颈解释、对抗扰动 | *ADNet*、*V‑Attack*、*Semantic‑Router*、*CONVAD*、*HalDec‑Bench* | ‑ **全域基准**（ADNet）将异常检测任务从 15 扩展到 380 类，揭示了方法在大规模类别上的显著性能下降；<br>‑ **细粒度概念解释**（Concept‑Aware VAD）通过概念瓶颈模型提供可解释的异常原因；<br>‑ **针对 LVLM 的细粒度对抗**（V‑Attack）利用 value 特征实现高成功率的局部语义攻击。 |
| **目标跟踪 / 检测** | 视觉 token 剪枝、跨模态注意、局部评估 | *CPDATrack*、*SelfMOTR*、*StableTrack*、*Object‑Centric Vision Token Pruning*（OC‑VTP） | ‑ **搜索‑聚焦‑放大**（SFA）首次在 Video‑TextVQA 中引入三段扫描‑聚焦‑放大流程；<br>‑ **全局‑局部注意平衡**（CPDATrack）通过可学习的 token 重要度估计实现高效背景抑制；<br>‑ **全局可解释裁剪**（OC‑VTP）在保持 0% 召回损失的同时实现 30‑50% 推理加速。 |
| **高效架构与理论分析** | 规模感知 Transformer、状态空间模型、稀疏注意 | *MambaEye*、*Rectified SpaAttn*、*FREE*、*UltraViCo*、*Block‑Cascading*、*Intra‑Temporal‑ADC*（STAvatar） | ‑ **输入尺寸无关的视觉编码器**（MambaEye）通过相对位移嵌入实现 1536² 以上分辨率的线性时间复杂度；<br>‑ **注意力稀疏度新解释**（Rectified SpaAttn）纠正了稀疏注意导致的系统性偏差；<br>‑ **推理加速的并行化**（Block‑Cascading）将块因果生成模型的顺序瓶颈转为多 GPU 并行。 |
| **新基准 / 数据集** | 大规模跨模态、长提示、视觉‑语言‑动作、光学/光谱 | *VeriSciQA*、*4DWorldBench*、*ADNet*、*WaymoQA*、*VKnowU*、*DIY* | ‑ **自动化构建高质量数据**（VeriSciQA、VKnowU）通过跨模态校验实现 20+ 领域的 SVQA 扩容；<br>‑ **世界‑级评估**（4DWorldBench）统一文本‑图像‑视频条件，首批提供 LLM‑as‑judge 多模评价；<br>‑ **安全‑关键 VQA**（WaymoQA）首次在自动驾驶场景中引入多视角安全推理任务。 |
| **安全与对抗** | 统一扰动、语义路由、攻击评估 | *Semantic‑Router*、*V‑Attack*、*Semantic‑Hijacking*（SAUP） | ‑ **单一通用对抗扰动**（SAUP）实现对多模态大模型的“一键路由 hijack”，成功率 66%；<br>‑ **利用价值特征**（V‑Attack）突破传统 Patch‑Level 攻击瓶颈，实现 36% 平均成功率提升。 |

> **总体趋势**：  
> 1. **从“输出”向“内部表征”迁移**——VLM 在不确定性估计、可信度评估方面大量工作聚焦于隐藏层、注意力图等内部信号；  
> 2. **生成模型的训练‑免费/调优‑免费化**——TPSO、LoTTS、SONIC、OmniRefiner 等方法在不额外数据或微调的前提下实现显著性能提升；  
> 3. **3D/4D 世界生成的统一评估体系**（4DWorldBench）与 **生成式数据驱动的 VLA 训练**（GigaWorld‑0）相互促进，推动了“视觉‑语言‑动作”闭环的规模化；  
> 4. **多模态检索‑增强+RAG** 成为稀有医学与高风险场景的首选方案；  
> 5. **大规模安全基准与对抗技术** 并行出现，凸显模型在实际部署中的可信与防护需求。  

---

## Ⅱ. 细分主题与代表性工作

### 1. Vision‑Language 与多模态推理

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|-----------|----------|------------|
| 1 | **Reading Between the Lines** | 提出 **Latent Representation Probing (LRP)**，通过轻量探针从隐藏层/注意力抓取不确定性信号，实现高效 **abstention**；在四个 OCR‑STVQA 基准上提升 7.6% | 三种探针设计（层级拼接、注意力聚合、单层多数投票）+ 轻量线性层训练；发现 **中间层** 信号最具判别力 | STVQA 中 OCR 错误检测 |
| 3 | **CropVLM** | 通过 **强化学习** 学得自适应“zoom‑in”策略，在不改动 VLM 本体的前提下提升细粒度理解（文档、场景文字） | **无人工框标** 纯 RL 训练，一次性训练后可接入任意开放/闭源 VLM | 细粒度文本识别、文档分析 |
| 5 | **BHD‑RAG** | **检索‑增强生成** 框架专用于罕见肺部疾病 BHD 诊断，降低 hallucination；引入 DCLD 病例语义检索 | 专业代理生成 CT 描述再检索，Cosine 相似度检索 + MLLM 语义融合 | 肺部 CT 诊断（四类 DCLD） |
| 11 | **Temporal‑Visual Semantic Alignment (TimeArtist)** | 首次在 **时序信号 ↔ 视觉概念** 之间建立语义级对齐，支持零样本时间序列到图像的生成 | 双自编码器 + 共享量化器 + 线性投影对齐；实现 **图像生成 + 零样本时间任务** | 时间序列 → 图像生成 |
| 13 | **MAPS** | **模块‑层级近邻调度** 解决 VLA 微调时的表示漂移问题，显著提升多任务（MiniVLA‑VQ/OFT、OpenVLA‑OFT）表现 | 经验顺序的 proximity constraint 线性放松；无额外参数 | Vision‑Language‑Action 微调 |
| 15 | **Distilling Cross‑Modal Knowledge via Feature Disentanglement** | 在 **频域** 上解耦低频/高频特征，实现跨模态 KD；提出 **Scale Consistency Loss** | 低频强对齐，高频松弛；共享分类头统一特征空间 | 多模态 KD（视觉→语言） |
| 18 | **Agent0‑VL** | **自我演化** 代理通过 **工具‑集成的自评估/自修复** 达到无外部奖励的持续提升；两角色 Solver/Verifier 交叉循环 | 工具调用嵌入推理自评，生成结构化反馈；RL + 交叉自奖励 | 几何问题、科学图表分析 |
| 21 | **Reasoning‑VLA** | 通过 **Learnable Action Queries** 与 **Chain‑of‑Thought** 结构实现高速、广泛的自动驾驶行为生成 | 整合 8 大公开自动驾驶数据集，统一链式推理；采用监督+RL 微调 | 自动驾驶 VLA |
| 30 | **SPROUT** | **完全无训练、无注释的核‑引导提示**，利用原型‑驱动点提示在 SAM 上实现核分割 | 逐步最优传输构造 foreground/background 原型 → SAM 正向采样 | 病理核实例分割 |
| 46 | **SAM‑MI** | **Mask‑Injected** 框架解决 SAM 过分割与标签耦合问题；使用稀疏点提示 + SMAgg + DMI 双频注入 | 1.6× 速度提升，mIoU 提升 16.7% 相对 Grounded‑SAM | 开放词汇语义分割 |
| 47 | **Vision‑Guided Attention (VGA)** | 通过 **视觉 grounding** 引导 VLM 注意力，显著降低幻觉；一次前向仅一次 token 计算，兼容 FlashAttention | 动态抑制已描述区域，层级视觉引导 | 图像描述、VLM 幻觉抑制 |

> **技术趋势**：  
> - 采用 **内部表征探针** 与 **自监督/强化学习** 在不破坏大模型的前提下实现细粒度控制；  
> - **检索‑增强** 与 **跨模态检索** 成为解决稀有/安全关键任务的主流思路；  
> - **工具化自评估循环**（Agent0‑VL）展示了大模型在无监督环境下的自我校正潜能。

---

### 2. 扩散 / 生成模型的多样性、局部控制与效率

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|-----------|----------|------------|
| 2 | **TPSO** | **Token‑Prompt Space Optimization**，训练‑免费探索 token  embedding 中低频模式，提升多样性 (1.10 → 4.18) | 可学习参数在 token 空间进行优化 + 全局语义约束 | MS‑COCO + 三种 Diffusion Backbone |
| 23 | **Scale Where It Matters**（LoTTS） | **局部化 Test‑time Scaling**：对缺陷区域进行定向重采样，提升 2‑4× 生成质量并节省 2‑4× GPU 计算 | 对比交叉/自注意力信号定位缺陷 → 局部噪声注入 | SD2.1、SDXL、FLUX |
| 24 | **HybriDLA** | **Diffusion + Autoregressive** 融合用于文档布局分析；多尺度特征融合提升 mAP 至 83.5% | 迭代扩散 refinement + autoregressive 语义约束 | DocLayNet、M⁶ Doc |
| 33 | **HiCoGen** | **层级组合** 通过
