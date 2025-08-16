# 2025-08-14 · cs.CV · Part 1/1

> 论文数：109 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑14 cs.CV 当日研究动态报告  

**总览**  
本日共检索到 109 篇 cs.CV（Computer Vision）方向的最新预印本，研究热点聚焦在以下几大主题：

| 序号 | 热点方向 | 代表性论文（标题） | 关键贡献 |
|------|----------|-------------------|----------|
| 1 | **多模态大模型（LVLM / MLLM）鲁棒性与评测** | MRFD, Contrast Sensitivity in MLLMs, HumanSense, ChatENV, Retrieval‑Augmented Prompt, Concepts or Skills, SemPT, AddressVLM, Multi‑Modal Agent | ① **Hallucination 缓解**（MRFD） ② **低层视觉感知评估**（Contrast Sensitivity）③ **人类中心交互评测**（HumanSense）④ **跨模态传感器融合评估**（ChatENV）⑤ **检索增强的 OOD 提示**（RAP）⑥ **指令概念‑技能匹配**（Concepts or Skills）⑦ **语义提示微调**（SemPT）⑧ **细粒度地址定位**（AddressVLM）⑨ **Agent‑式工作流**（Multi‑Modal Agent）。 |
| 2 | **生成式扩散模型的可控性与结构一致性** | High‑Fidelity Text‑to‑Image Generation, Translation of Text Embedding via Delta Vector, NanoControl, Contrastive Alignment & Structural Guidance, TweezeEdit, Fourier‑Guided Attention Upsampling, Object Fidelity Diffusion, TriFlowSR, CountCluster, NextStep‑1, BLADE, EVCtrl | ① **语义‑结构联合约束**（对比学习 + 结构先验）② **Embedding‑层面内容抑制**（Delta Vector）③ **轻量化控制模块**（NanoControl）④ **高效交叉注意力上采样**（FGA）⑤ **路径正则化图像编辑**（TweezeEdit）⑥ **目标‑级别对象一致性**（Object Fidelity Diffusion）⑦ **超高分辨率参考‑驱动 SR**（TriFlowSR）⑧ **计数一致性引导**（CountCluster）⑨ **纯 Autoregressive 生成**（NextStep‑1）⑩ **稀疏注意+蒸馏加速**（BLADE）⑪ **控制适配器无额外训练**（EVCtrl）。 |
| 3 | **安全/可靠性：视觉推理、OOD、对抗攻击、医学安全** | JRDB‑Reasoning, From Pixel to Mask (survey), Retrieval‑Augmented Prompt, P³A Patch Attack, Contrast Sensitivity in MLLMs, HumanSense, EvTurb, HyperTea, AEGIS, Forgery Guided Learning, Med‑GLIP, Glo‑UMF, MedSAMix | ① **可度量的视觉推理基准**（JRDB‑Reasoning）② **像素级 OOD 语义分割综述**（From Pixel to Mask）③ **检索增强 OOD Prompt**（RAP）④ **高分辨率攻击基准 & 新评估指标（PASR）**（P³A）⑤ **对低频/高频感知差异的系统评估**（Contrast Sensitivity）⑥ **跨模态推理与情感交互基准**（HumanSense）⑦ **事件摄像机驱动的湍流消除**（EvTurb）⑧ **高保真说话头合成**（HM‑Talker）⑨ **大规模视频真实性基准**（AEGIS）⑩ **跨域深伪造检测**（Forgery Guided Learning）⑪ **医学图像定位/分割通用框架**（Med‑GLIP, Glo‑UMF, MedSAMix）。 |
| 4 | **跨域/小样本学习与数据高效利用** | MRFD（训练‑free）、SingleStrip、Pose‑Robust Calibration, PQ‑DAF, VIFSS, JRDB‑Reasoning, JRDB‑Reasoning, Multi‑Label Plant Species (metadata‑enhanced ViT), InterSyn, SingleStrip, Sparse Point Cloud HAR, HR‑Pose Calibration (MobilePoG), JRDB‑Reasoning, PR‑DAF, etc. | ① **训练‑free 解码/校准**（MRFD、NanoControl）② **单标签/单示例的解剖分割**（SingleStrip）③ **姿态‑鲁棒校准策略**（MobilePoG）④ **视角不变姿态表征+少量 3D 数据**（VIFSS）⑤ **多模态稀疏点云的增强**（Enhanced Sparse Point Cloud)⑥ **元数据驱动的多标签植物识别**（Meta‑ViT）。 |
| 5 | **智能交通/自动驾驶感知** | STRIDE‑QA, SpaRC‑AD, SC‑Lane, JRDB‑Reasoning, AddressVLM, JRDB‑Reasoning, etc. | ① **时空推理 VQA 基准**（STRIDE‑QA）② **雷达‑视觉融合端到端规划**（SpaRC‑AD）③ **倾斜感知的 3D 车道高度估计**（SC‑Lane）④ **跨视角定位**（AddressVLM）。 |
| 6 | **医学影像与临床 AI** | Glo‑UMF, Med‑GLIP, Glo‑UMF, PSScreen, MedSAMix, Medico 2025, etc. | ① **统一多模型超声结构量化**（Glo‑UMF）② **大规模医学语言‑图像预训练**（Med‑GLIP）③ **部分监督视网膜疾病筛查**（PSScreen）④ **模型合并提升医学分割**（MedSAMix）⑤ **GI‑VQA 挑战**（Medico 2025）。 |
| 7 | **遥感 / 多模态光学匹配** | PCWLAD, ASCNet, DOD‑SA, Multi‑Receptive Field Change Detection, Remote Sensing GridFusion, etc. | ① **相位一致性结构加权子像素匹配**（PCWLAD）② **自适应状态空间遥感显著目标检测**（ASCNet）③ **单模态标注的红外‑可见检测**（DOD‑SA）④ **SAM + 多尺度特征融合的 RS 变更检测**（Multi‑Receptive Field). |
| 8 | **3D 重建 / 形状生成** | STream3R, HierOctFusion, MAESTRO, MAESTRO, Object Fidelity Diffusion, etc. | ① **因果 Transformer 在线 3D 重建**（STream3R）② **部件层次 Octree Diffusion**（HierOctFusion）③ **多模态多时序 MAE**（MAESTRO）④ **分辨率‑一致对象生成**（Object Fidelity Diffusion）。 |
| 9 | **新兴评测与基准** | JRDB‑Reasoning, STRIDE‑QA, HumanSense, EgoCross, MV‑ScanQA, AEGIS, Medico 2025, Sclera Segmentation Competition, etc. | 强调 **任务复杂度梯度/可解释工作流标注**（JRDB‑Reasoning）、**跨域 egocentric QA**（EgoCross）、**多视图 3D QA**（MV‑ScanQA）等。 |

---

## 1. 热点方向详细解读  

### 1.1 多模态大模型鲁棒性与可解释评估  
- **MRFD**（“Multi‑Region Fusion Decoding”）提出 **训练‑free** 的解码策略：先用交叉注意力找出显著区域，分别生成回答并用 **Jensen‑Shannon Divergence** 计算区域可信度，随后进行加权融合。实验表明在多种 LVLM（如 LLaVA、MiniGPT‑4）上显著降低 **hallucination**（事实偏差）且无需模型微调。  
- **Contrast Sensitivity in MLLMs** 用 **psychophysics** 方法直接在模型上测量 **Contrast Sensitivity Function (CSF)**：通过噪声频谱刺激 + 结构化 Prompt，统计模型的二元回答来拟合心理测量曲线。发现不同模型在空间频率响应上差异显著，且高度依赖 Prompt 文字表述。  
- **HumanSense** 建立 **人本交互基准**，涵盖 **多模态感知 → 同理心响应** 的 4 类任务（感知‑推理‑情感‑反馈）。评测显示即便是最先进的 MLLM（如 GPT‑4V、Claude‑3.5）在高层交互任务上仍远低于人类水平。  
- **ChatENV** 将 **卫星图像 + 环境传感器（温度、PM10 等）** 融合，提供 **跨模态时间序列问答**。通过 **跨视图对齐微调** 把宏观卫星视角与微观街景对齐，显著提升城市尺度的时空推理能力。  
- **Retrieval‑Augmented Prompt (RAP)** 在 OOD 检测中引入外部知识检索，以 **语义协同** 强化 prompt，从而提升 **ImageNet‑1k** 上的 **FPR95** 与 **AUROC**。  
- **Concepts or Skills** 与 **SemPT** 通过
