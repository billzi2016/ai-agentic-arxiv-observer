# 2025-12-06 · cs.CV · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑06 cs.CV 每日研究动态报告**  
（共 49 篇论文，按技术主题划分后进行归纳、对比与趋势分析）

---

## 1️⃣ 本日热点方向概览  

| 主题 | 关联论文 | 关键技术/概念 |
|------|----------|----------------|
| **多模态大模型（MLLM / LVLM）与推理可靠性** | 6、10、21、23、24、31、34、35、43 | Path‑Select Optimization、Latent Visual Reconstruction、Spoofing‑aware Prompt Learning、Tool‑refined grounded reasoning、AI‑Generated Driving Videos、跨模态缺失鲁棒、双向语言引导、Medical‑RL 训练 |
| **部分监督 / 任务统一 / 可解释聚类** | 4、5、9、18、20、41 | NexusFlow（可逆耦合层）、LaFG（语言驱动细粒检索）、RefBench‑PRO、CLUENet（聚类注意力）、生成式反射去除、SUGAR（生成性忘记） |
| **3D 重建、几何一致性与可交互生成** | 7、15、16、22、30、33、48 | Triangulation‑Guided 3DGS、S2WMamba（波段‑Mamba）、CryoHype（超网络）、HuPrior3R、DragMesh（双轨运动生成）、AGORA（可动画 3DGS 头像）、3DID（直接 3D 逆向设计） |
| **医学影像/医疗 AI** | 38、39、40、42、44、47、43 | K‑空间采样域泛化、SAETCN / SAS‑Net、U‑CycleMLP、GNC‑Pose（无学习 6D 位姿）、CyanoHAB 预测、Explainable Fundus Curation、MedGRPO（多数据集 RL） |
| **高效计算、量化与硬件加速** | 2、19、28、46、15 | GPU‑GLMB、TreeQ（树结构混合精度搜索）、Self‑Autoregressive Refinement、Verifier‑Threshold、Mamba‑Based 跨模态融合 |
| **情感/表情/情绪感知** | 25、26、29、31 | VAD‑Net（Valence‑Arousal‑Dominance）、OCFER‑Net、PCNN、长距性别识别（属性 + CLIP） |
| **遥感/多光谱融合与环境监测** | 27、36、44、49 | 感知驱动 IR‑VIS 融合、PV 检测热‑RGB 融合、CyanoHAB 预测、轻量化作物病害检测 |
| **可穿戴/隐私 / 生成式压缩** | 8、17、41 | FacePhys（rPPG）、MTGC（多模态引导生成式压缩）、SUGAR（生成性忘记） |
| **可重复性/实验方法学** | 1、11 | SVD+WDR 重现性评估、睡眠监测多模态系统 |
| **其他应用** | 12、13、14、32、45、46 | 手写笔画识别、事件驱动姿态估计、RL‑驱动 CAD、自动人体测量、RAG‑HAR、Verifier‑Threshold |

> **总体趋势**：  
> 1) **多模态大模型向“推理可控、知识保持”迈进**——从单纯的跨模态对齐转向路径选择、视觉特征重建、缺失模态鲁棒以及安全/隐私（生成性忘记）等细粒度控制。  
> 2) **几何约束在 3D 生成与重建中的地位日益提升**，通过三角测量、波段分解、物理先验等手段提升几何一致性和可编辑性。  
> 3) **部分监督/多任务学习从同构任务扩展到结构上截然不同的任务**，可逆流网络、聚类注意力和语言驱动的属性标签成为关键桥梁。  
> 4) **硬件友好与低比特量化成为推广生成模型的必经之路**，GPU 加速、树形搜索、Verifier‑Threshold 等方法显著降低推理成本。  
> 5) **医学/遥感等行业垂直应用继续深化**——从数据采集、噪声鲁棒到跨域泛化，均有新颖方法涌现。

---

## 2️⃣ 代表性工作及核心贡献

### 2.1 多模态大模型与推理可靠性  

| 论文 | 核心贡献 | 方法亮点 | 适用任务 |
|------|----------|----------|----------|
| **[6] Knowing the Answer Isn't Enough** | 揭示 LVLM 在已知答案情况下仍会走错推理路径的“路径选择偏差”。提出 **PSO**（Path‑Select Optimization）两阶段后训练框架：① **GRPO**（Group Relative Policy Optimization）+ 模板/答案奖励；② 在线偏好优化 + **Negative Replay Memory**。 | 通过奖励引导模型产生结构化、逐步推理链；负样本记忆防止重复错误。 | 视觉问答、推理类 LVLM 任务。 |
| **[10] Unleashing the Intrinsic Visual Representation Capability of MLLMs** | 分析 **模态不平衡**（视觉信息在深层被文本同化）并提出 **LaVer**（Latent Visual Reconstruction）进行 **Masked Image Modeling** 于 LLM 潜在空间，实现视觉激活提升。 | 直接在联合潜在语义空间中进行图像掩码重建；实验显示在密集视觉任务（如定位、分割）上显著提升。 | 多模态理解、视觉密集预测。 |
| **[21] Spoofing‑aware Prompt Learning for Unified Physical‑Digital Facial Attack Detection** | 针对物理攻击（PA）和数字伪造（DF）在同一提示空间冲突问题，引入 **并行 Prompt 分支** 与 **Spoofing Context Prompt Generation**；加入 **Cues‑awareness Augmentation** 生成难例。 | 独立优化两类攻击的提示，提升对未知攻击的鲁棒性。 | 脸部活体/伪造检测。 |
| **[23] VG‑Refiner** | 首个针对 **工具‑refined** 视觉推理的框架，加入 **两阶段 think‑rethink** 机制与 **Refinement Reward**，并提出评估指标衡量模型对不可靠工具输出的纠正能力。 | 强化学习与工具输出后处理的闭环；显著提升 Referring Grounded Reasoning 的准确率。 | 视觉指代、工具辅助推理。 |
| **[24] Are AI‑Generated Driving Videos Ready for Autonomous Driving?** | 构建 **ADGV‑Bench** 与 **ADGVE**（多模态驱动质量评估）框架，系统评估 AI 合成驾驶视频在物理、语义、交通规则层面的缺陷。实验表明过滤后的 AIGV 可为 AD 任务提供有效补充。 | 通过静态语义、时间一致性、车道遵守及 VLM‑guided 推理综合评分；提供实用的质量阈值。 | 自动驾驶感知数据生成与评估。 |
| **[31] When Gender is Hard to See** | 双路径 Transformer 结合 **CLIP**，视觉路径微调、属性驱动文本路经共同预测长距离场景下的性别；加入 **空间‑通道注意** 适应低分辨率、遮挡。 | 语言‑视觉双向协同，属性提示显著提升稀疏视觉线索的利用率。 | 长距监控、安防中的性别识别。 |
| **[34] Towards Stable Cross‑Domain Depression Recognition** | 基于 **Multimodal Large Language Model**（SCD‑MLLM）实现跨数据集抑郁识别，核心是 **MDIA**（多源数据输入适配器）和 **MAFM**（模态感知自适应融合），具备缺失模态鲁棒性。 | 统一 token 化不同模态，使用遮罩和任务提示；在 5 大公开抑郁数据集上超越 SOTA 与商业 LLM。 | 心理健康监测、跨域情感分析。 |
| **[35] Sanvaad** | 轻量化 **ISL（印度手语）识别** 与 **语音‑文字双向交互** 框架，采用 **MediaPipe** 关键点、流式 Streamlit 前端，实现端侧实时双向沟通。 | 端侧运行、无专用硬件，融合语音‑手语‑文字三模态。 | 可访问性、跨障碍沟通系统。 |
| **[43] MedGRPO** | 为医疗视频任务提出 **跨数据集奖励归一化** 与 **Medical LLM Judge**，解决多数据集 RL 失衡；在 **MedVidBench**（531k 对）上显著提升基线。 | 多任务 RL 的奖励统一与专家级 LLM 评价，使模型在医学视频理解上更稳健。 | 医疗视频标注、诊断辅助。 |

### 2.2 部分监督/多任务学习与可解释聚类  

| 论文 | 核心贡献 | 方法亮点 |
|------|----------|-----------|
| **[4] NexusFlow** | 引入 **可逆耦合层** 的 surrogate 网络，实现不同结构任务（稠密地图、稀疏多目标跟踪）在 **latent 同构空间** 对齐，突破同构任务的局限。 在 **nuScenes** 与 **NYUv2** 上均创 SOTA。 |
| **[5] Language‑driven Fine‑grained Retrieval (LaFG)** | 利用 **LLM** 生成属性描述、 **VLM** 投影聚类形成全局属性词表，进而构建 **category‑specific linguistic prototypes** 监督检索嵌入。 |
| **[9] RefBench‑PRO** | 通过 **自动数据生成管线** 将指代表达细分为感知 & 推理两大维度，设计 **Ref‑R1**（RL‑based）+ **Dynamic IoU‑GRPO** 强化定位。 |
| **[18] CLUENet** | 提出 **Cluster Attention**：软聚合 + 硬分配、温度标度余弦注意、特征调度，使网络在保持解释性的同时提升精度，实验在 **CIFAR‑100** 与 **Mini‑ImageNet** 上验证。 |
| **[20] Rectifying Latent Space for Generative Single‑Image Reflection Removal** | 通过 **reflection‑equivariant VAE** 对潜在空间进行线性物理对齐，搭配 **任务专属文字嵌入** 与 **depth‑guided 早期分支采样**，显著提升反射去除质量。 |
| **[41] SUGAR** | **Generative Unlearning**：为每个要忘记的身份学习 **personalized surrogate latent**，在保持整体生成质量的前提下实现大规模身份删除，配合 **continual utility preservation**。 |

### 2.3 3D 重建、几何一致性与可交互生成  

| 论文 | 核心贡献 | 方法亮点 |
|------|----------|-----------|
| **[7] TriaGS** | 在 **3D Gaussian Splatting** 中加入 **多视图约束的三角测量一致性**，通过 **robust consensus point** 与 **self‑supervised** 再三角化减少浮点（floater）与几何不连贯。 |
| **[15] S2WMamba** | 将 **局部 2D Haar DWT**（PAN）和 **通道‑wise 1D Haar DWT**（MS）分别抽取空间细节与光谱基底，利用 **Mamba‑based cross‑modulation** 跨频段长程依赖，实现高质量 **Pansharpening**。 |
| **[16] CryoHype** | 基于 **Transformer‑hypernetwork** 动态调节 **implicit neural representation** 权重，能够在 **固定姿态** 条件下
