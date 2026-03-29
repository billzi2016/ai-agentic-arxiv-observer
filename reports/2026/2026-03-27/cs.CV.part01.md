# 2026-03-27 · cs.CV · Part 1/1

> 论文数：113 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑27 cs.CV 当日研究动态报告  

> **报告说明**  
> - 所有信息均严格摘自各论文摘要，未进行任何外延推断。  
> - 为便于阅读，本文在保持学术严谨的前提下，对技术细节进行了通俗解释，力求让非专业读者也能把握核心贡献。  
> - 为避免重复，本文将同一研究方向的多篇工作先作概览，随后逐篇点出各自的创新点与实验亮点。  

---

## Ⅰ. 热点方向概览  

| 方向 | 主要动因 | 关键技术 | 代表性工作 |
|------|----------|----------|------------|
| **3D 场景理解与对象重建** | 多视角/多物体重复出现、非刚性形变、透明材料的渲染需求 | **Flow‑matching 生成模型、查询式 Transformer、几何先验、3D‑Gaussian Splatting** | JRM、FAST3DIS、GeoReFormer、GLINT、R‑PGA、GLASS |
| **Diffusion‑based 编辑与安全** | 需要在保持整体生成质量的前提下精准地去除或植入概念、追踪生成版权 | **邻域感知概念擦除、噪声信道视角的水印、光照可重光** | NLCE、Gaussian Shannon、R‑PGA、R‑PGA |
| **多模态大模型公平性、评估与鲁棒** | 医疗/安防等高风险场景对不同人口属性的表现差距极为敏感 | **互信息约束的参数高效微调、零‑shot人脸年龄估计、跨域适应** | FairLLaVA、VLAgeBench、ClipTTT、CD‑Buffer、PerceptionComp |
| **医学影像与临床辅助 AI** | 精准诊断、快速手术规划、跨机构数据标注成本高 | **无监督跨中心适配、视觉‑语言预训练、诊断导向的对比学习** | Unlabeled Cross‑Center TAAD、CoGaze、SkinGPT‑X、MUST、Learning to Trim、PAD‑Hand |
| **深度伪造检测与鉴别** | 伪造手段日益多样，单一局部特征难以覆盖全部篡改方式 | **层次特征融合、跨区域依赖建模、分层金字塔注意力** | Face2Parts、MuDD、SDDF、MaLSF |
| **GUI 与交互式视觉代理** | 高分辨率 GUI 截图令 token 数目爆炸，实时推理受限 | **Token 剪枝、历史截图记忆、离散 Diffusion 生成** | FAST3DIS、R‑PGA、MemCam、Towards GUI Agents |
| **少样本 / 跨模态知识迁移** | 大模型对新任务只有极少标注数据时仍需保持性能 | **多模态特征增强、Prompt‑驱动原型构建、LoRA‑合并** | FSAR‑LLaVA、Learnable Causal Trimming、Preference‑Aligned LoRA Merging、Null‑Space Compression |
| **压缩、加速与硬件适配** | 边缘 AI、实时推理对算力、内存、功耗都有严苛限制 | **混合分辨率 Token 分配、轻量化 Diffusion、CPU‑友好卷积** | ARTA、InstaVSR、Efficient Few‑Shot on MobileViT、CPUBone、Beyond MACs (LowFormer) |
| **通用评估基准的构建** | 现有 benchmark 难以覆盖新兴任务（如视频流畅度、年龄估计、持续感知推理） | **严格零‑shot评估、细粒度度量、跨模态对齐指标** | VLAgeBench、Video Fluency Assessment (FluVid)、PerceptionComp、CREval、SALMUBench、REAL‑BIRDID |

---

## Ⅱ. 代表性工作深度解读  

### 1️⃣ 3D 场景理解与对象重建  

| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **JRM: Joint Reconstruction Model for Multiple Objects without Alignment** | 将同一对象在不同视角/扫描中的重复信息直接转化为 **个人化生成** 的约束，实现 **无需显式对齐** 的多物体重建。 | 采用 **3D flow‑matching 生成模型**，在潜空间中隐式聚合未对齐的观测；能够自然处理刚性和非刚性（如关节）变形。 | 在合成与真实数据集上超越独立重建与基于对齐的基线，表现出更强的鲁棒性和对错误匹配的容忍。 |
| **FAST3DIS: Feed‑forward Anchored Scene Transformer for 3D Instance Segmentation** | 把 **后处理聚类**（lift‑and‑cluster）替换为 **端到端 query‑based 3D 实例分割**，显著提升内存与推理速度。 | 在 **depth backbone** 上构建 3D‑anchor 生成器，使用 **anchor‑sampling cross‑attention** 将 3D 查询直接投影到多视图特征；引入 **多视图对比学习 + 空间重叠惩罚** 双层正则。 | 在复杂室内 3D 数据集上取得与最先进聚类方法相当的分割精度，但显著降低显存占用和推理时延。 |
| **GeoReFormer: Geometry‑Aware Refinement for Lane Segment Detection and Topology Reasoning** | 将车道段的 **连续多边形** 与 **拓扑图** 的几何/关系结构显式编码进 Transformer decoder，提升拓扑一致性。 | 在 query 初始化阶段加入 **数据驱动的几何先验**；使用 **坐标空间受限的细化** 与 **每查询门控的拓扑传播**；对每条 lane 进行 **有向图** 推理。 | 在 OpenLane‑V2 基准上实现 **34.5 % mAP**（当前最佳），并在拓扑一致性上超越强基线。 |
| **GLINT: Modeling Scene‑Scale Transparency via Gaussian Radiance Transport** | 首次在 **3D Gaussian splatting** 框架中分离 **透明界面** 与 **透射几何** 的光照贡献，实现对玻璃等透明体的重建。 | 将场景分为 **界面‑Gaussian** 与 **传输‑Gaussian**，并结合 **预训练视频再照明模型** 的几何/材质先验进行联合优化。 | 在包含大量透明对象的基准上显著提高几何重建与渲染质量，克服了传统 Gaussian splatting 对透明度的盲点。 |
| **R‑PGA: Robust Physical Adversarial Camouflage Generation via Relightable 3D Gaussian Splatting** | 通过 **可重光 3D Gaussian Splatting** 搭配 **硬负样本挖掘**，实现对光照、视角、气候等物理变换的鲁棒对抗纹理。 | 使用 **3DGS** 实现高保真的几何‑材质分离；在渲染阶段引入 **图像翻译模型** 生成与前景相匹配的背景；**Hard Physical Configuration Mining (HPCM)** 主动寻找最困难的物理配置并抑制其损失峰值。 | 与现有攻击方法相比在多种天气/光照下保持更稳定的攻击成功率，且在模拟‑真实迁移时误差更小。 |
| **GLASS: Geometry‑aware Local Alignment and Structure Synchronization Network for 2D‑3D Registration** | 通过 **法向量增强** 与 **图分布一致性** 解决点云‑图像对齐中 **重复结构** 与 **稀疏匹配** 的困难。 | **Local Geometry Enhancement (LGE)** 为图像特征注入几何信息；**Graph Distribution Consistency (GDC)** 构造匹配点图并约束相似度分布。 | 在 RGB‑D Scenes v2 与 7‑Scenes 上刷新 SOTA 注册精度；对大量重复纹理场景表现尤为突出。 |
| **R‑PGA**（已在表中出现） | 同上，另请参考“物理对抗伪装”。 |

#### 小结  
- **统一趋势**：从**离散对齐**向**潜空间隐式聚合**迁移，利用 Transformer 的全局上下文和几何先验实现更鲁棒的重建与分割。  
- **技术创新**：几何/拓扑先验的显式注入、可重光 3DGS、双向 Query‑Anchor 交互、硬负样本挖掘，让模型在真实世界的光照、非刚性和透明度等挑战上仍保持高质量输出。  

---

### 2️⃣ Diffusion‑Based 概念编辑与版权防护  

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **Neighbor‑Aware Localized Concept Erasure (NLCE)** | 在 **文本‑图像 Diffusion** 中实现 **邻域感知的局部概念删除**，避免因目标概念抑制导致相邻概念的漂移。 | 三阶段 pipeline：① **光谱加权嵌入调制** 抑制目标概念方向；② **注意力引导空间门** 检测残余激活；③ **空间门控硬擦除** 只在必要区域进行。 | 在 Oxford Flowers、Stanford Dogs 等细粒度数据集上，目标概念被成功剔除且相邻概念保持更高的语义完整性；在人格、显式内容与艺术风格等更广泛的擦除场景中同样有效。 |
| **Gaussian Shannon: High‑Precision Diffusion Model Watermarking Based on Communication** | 把 **Diffusion 过程视作噪声信道**，实现 **可精确比特恢复的水印**，解决传统阈值检测只能模糊匹配的局限。 | 在初始 Gaussian 噪声中嵌入水印；考虑 **局部位翻转** 与 **全局随机失真** 两类信道干扰；采用 **级联误差纠删码 + 多数投票** 的防御机制实现可靠的比特级传输。 | 在 Stable Diffusion 三个变体与七类扰动下保持最高的位错误率 (BER) 与真阳性率；实现了在离线或在线环境中对 AI‑生成内容的 **可追溯、可验证**。 |
| **R‑PGA**（同上） | 通过高保真 3DGS 提供 **真实噪声分布**，间接提升对抗纹理的 “不可检测” 能力，兼具安全与可追踪性。 | 同上 | 同上 |

#### 小结  
- **核心思路**：把 **概念/版权信息映射到噪声或激活空间**，并用 **信息论/信道模型** 进行严密设计，使得编辑（删除/植入）与追踪在不显著破坏图像质量的前提下实现。  
- **趋势**：未来的 Diffusion 生态将出现 **编辑‑防护一体化** 的工作流，既能隐私删减、又能版权溯源，且对模型黑箱特性保持低侵入性。  

---

### 3️⃣ 多模态大模型的公平性、零‑shot 能力与鲁棒性  

| 论文 | 关键贡献 | 方法要点 | 实验亮点 |
|------|----------|----------|----------|
| **FairLLaVA** | 首个 **参数高效微调** 方法专注于 **视觉指令微调中的公平性**（临床影像报告、皮肤病问答），在不牺牲整体性能的情况下降低族群间差距。 | 最小化 **目标属性的互信息**，使用 **低秩 Adapter** 进行微调；可无缝插入任意 MLLM 架构。 | 在大规模胸部 X‑光报告生成与皮肤镜检 VQA 两大医学基准上显著降低族群间的性能差异，同时提升整体 **EQ‑scaled** 指标。 |
| **VLAgeBench** | 为 **LVLM**（GPT‑4o、Claude‑3.5、LLaMA‑3.2 Vision）提供 **纯零‑shot人脸年龄估计** 基准，量化其在 **MAE、R²、CCC、±5 yr Accuracy** 等 8 项指标上的表现。 | 完全不进行微调或任务适配，直接使用 **自然语言 Prompt** 进行推理；对图像质量、人口子组的公平性进行细粒度分析。 | 在 UTKFace 与 FG‑NET 两个标准数据集上，通用 LVLM 已能达到接近专用年龄估计网络的水平；但仍受 **Prompt 敏感性、解释性、计算成本** 的限制。 |
| **ClipTTT** | 通过 **CLIP‑引导的 Test‑Time Training**，在 **单张受损图像** 上快速自适应 LVLM，显著抑制 hallucination。 | 用 CLIP 的 **图文对齐强度** 作为可靠的自监督信号，对 **单张输入** 进行轻量梯度更新；不改变原模型参数。 | 在 15 种常见图像腐败下，对 6 大 LVLM（包括 Gemini‑3‑Flash）降低 hallucination 率，提升描述真实性。 |
| **CD‑Buffer** | 提出 **补充双缓冲 (Complementary Dual‑Buffer)** 框架，将 **加法（特征细化）** 与 **减法（通道剔除）** 两种 TTA 方法依据 **统一的特征偏差度量** 自动切换，用于 **恶劣天气下的目标检测**。 | 通过 **discrepancy‑driven coupling** 同时运行两套适配器，自动在 **轻度/重度** 域偏移间平衡。 | 在 KITTI、Cityscapes、ACDC 多种天气条件上取得 **SOTA**，实现对极端降雨、雾霾的统一适配。 |
| **PerceptionComp** | 设计了 **复杂感知‑中心视频推理** 基准，要求模型在 **长时序、跨模态** 场景中多次 “回看” 并融合证据才能回答。 | 100% 手工标注的 1,114 条复杂问题，覆盖对象、属性、关系、动作、事件等 7 大子任务。 | 人类实验显示在不允许重看时准确率仅 19%，而最强的公开 MLLM（Gemini‑3‑Flash
