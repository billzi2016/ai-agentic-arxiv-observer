# 2025-11-27 · cs.CV · Part 1/1

> 论文数：107 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑27 计算机视觉（cs.CV）日度研究动态报告**  
（共 107 篇论文，依据标题+摘要提炼核心贡献、方法亮点、任务场景及实验对象，严格不添虚构信息。为方便阅读，报告按照技术主题划分，并在每个主题下先概括共性趋势，再逐篇点出差异与亮点；所有模型、数据集、算法名称均保留英文原形。）

---

## 一、热点主题概览

| 主题 | 关键技术/方法 | 代表性工作 | 主要创新点 |
|------|--------------|-----------|------------|
| 1️⃣ 多模态大语言模型（Multi‑Modal LLM） & 交互式指导 | 实时视频流、链式思考、医学/烹饪/牙科专用数据集 | **Can Multi‑Modal LLMs Provide Live Step‑by‑Step Task Guidance?**、**OralGPT‑Omni**、**M3LLM**、**UMind‑VL** | 建立 **实时流式**（LiveMamba、Qualcomm Interactive Cooking）或 **医学/牙科**（TRACE‑CoT、MMOral‑Uni）任务的专属基准；引入 **视觉‑语言‑动作**（VLA）模型的 **部分解耦**（DualVLA）提升推理与执行平衡；首次在 **多图医学** 场景提供 **Compound‑Figure** 监督。 |
| 2️⃣ 高效生成模型（Diffusion / Flow / Rectified Flow） | 加速管线、频谱暖启动、检索‑导向、训练‑免费编辑 | **StreamFlow**、**Rethinking Test‑Time Scaling for Flow‑Matching Generative Models**、**FreqWarm**、**DOG‑Trim**、**AnchorFlow**、**Fast3Dcache** | 从 **理论‑实现全链路**（batch velocity、TensorRT）到 **测试时尺度**（Repel+NARF）再到 **频率视角**（FreqWarm）系统性提升 **生成速度、质量、稳定性**；提出 **训练‑免费 3D 编辑/编辑一致性**（AnchorFlow、3D‑Consistent Multi‑View Editing）方案。 |
| 3️⃣ 视觉‑语言模型可靠性：不确定性估计、错误检测与解释 | 类内概率嵌入、层级超曲面、可解释推理、黑盒提示窃取 | **Intra‑Class Probabilistic Embeddings**、**INSIGHT**、**PROMPTMINER**、**Gaussians on Fire**、**RemedyGS** | **后置**（training‑free）**概率嵌入** 可在 CLIP 等对比 VLM 上检测误分类；**多模态解释框架**（INSIGHT）结合超分辨率、Grad‑CAM、LLM 解释；**Prompt‑Stealing**（PROMPTMINER）突破白盒假设实现强鲁棒的提示逆向。 |
| 4️⃣ 视觉推理·链式思考（CoT）与主动证据搜寻 | RL‑驱动的证据搜索、奖励设计、交互式推理 | **MedEyes**、**GRiP**、**RS‑EoT / SocraticAgent**、**CoT4AD**、**ReAG**、**ReasonEdit** | 将 **强化学习** 与 **专家轨迹** 融合（MedEyes）或 **双层奖励**（Salience‑Weighted IoU、Multi‑Heuristic）实现更稳健的 **视觉‑语言推理**；在遥感、驾驶、知识问答等任务中引入 **证据‑寻求循环**（RS‑EoT、CoT4AD）。 |
| 5️⃣ 3D 感知、重建与模拟 | 稀疏占用、三维高斯、混合模拟、姿态估计、动态火焰 | **SparseWorld‑TC**、**HybridWorldSim**、**BrepGPT**、**Wukong’s 72 Transformations**、**Gaussians on Fire**、**IE‑SRGS**、**RemedyGS** | 采用 **稀疏占用 + Transformer**（SparseWorld‑TC）或 **Hybrid 重建**（HybridWorldSim）突破 **BEV** 与 **稀疏视角** 限制；在 **3D Gaussian Splatting**（3DGS）上实现 **防御**（RemedyGS）和 **超分辨（IE‑SRGS）**；提出 **无监督/训练‑免费 3D 形变**（Wukong、AnchorFlow）。 |
| 6️⃣ 医学影像与跨模态诊断 | 进阶视觉聚焦、动态聚焦、结构化医学 VLM、空间转录组 | **MedEyes**、**OralGPT‑Omni**、**UMind‑VL**、 **HyperST**、**MRI‑Based Brain Age Estimation**、**SemOD** | 通过 **动态视觉焦点**（MedEyes）和 **专家轨迹**（GRN）提升医学 VQA；构建 **牙科专用多模态基准**（MMOral‑Uni）与 **全息超声 VLM**（UMind‑VL）；在 **空间转录组** 预测中使用 **超曲面嵌入**（HyperST）。 |
| 7️⃣ 任务特化的跨模态交互 | 音频‑视觉目标定位、低光增强、异常检测、手写生成、姿态估计等 | **Layover or Direct Flight**、**TPCNet**、**ABounD**、**DNA**、**Foot Contact (FECO)**、**EASL**、**PAGen** | 探索 **直接音‑画对齐**（Layover）绕过文本链路；利用 **Kubelka‑Munk** 物理约束提升 **低光**（TPCNet）；通过 **对抗边界**（ABounD）实现 **少样本多类异常** 检测；引入 **相位‑导向幅度生成**（PAGen）在频域实现 **无监督目标检测** 适配。  

下面分主题对每篇论文进行详细解读。

---

## 二、主题一：多模态大语言模型（Multi‑Modal LLM）与交互式指导

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[1]** | *Can Multi‑Modal LLMs Provide Live Step‑by‑Step Task Guidance?* | 首个 **实时交互式烹饪指导** 基准 **Qualcomm Interactive Cooking**，包括密集时间戳标注的错误提示。 | 提出 **LiveMamba**：流式多模态 LLM，能够 **异步** 处理视频流并输出步骤、错误报警。 | 对标 **最新多模态 LLM**（如 GPT‑4V、LLaVA）在新基准上显著落后；LiveMamba 成为首个强基线。 |
| **[10]** | *OralGPT‑Omni* | 第一个针对 **牙科** 场景的全模态大语言模型，覆盖 **X‑射线、口腔照片、三维模型等 5 种模态**。 | 构建 **TRACE‑CoT**（临床链式思考）数据集；四阶段训练提高 **诊断推理** 与 **可靠性**。 | 在 **MMOral‑Uni**（2,809 对问答）上取得 **51.84**（整体）和 **45.31**（OPG）分，远超 GPT‑5。 |
| **[38]** | *From Compound Figures to Composite Understanding* | 利用 **生物医学文献复合图** 构建 **M3LLM**，实现 **多图、多模态医学理解**。 | 五阶段指令生成 + **divide‑and‑conquer** 逐图分解；推出 **PMC‑MI‑Bench** 评估多图推理。 | M3LLM 在 **多图/单图/文字/多选** 四类任务上均显著领先，尤其在 **纵向胸片** 长期跟踪上表现强。 |
| **[45]** | *UMind‑VL* | 首个 **超声** 通用视觉‑语言模型，兼顾 **低层结构感知** 与 **高层临床推理**。 | **UMind‑DS**（1.2M 对图文）+ **Dynamic Convolutional Mask Decoder** 实现像素级分割 + 诊断文本生成。 | 在 **超声分割、关键点检测、诊断推理** 上均匹配或超越 **专用模型**，展示跨任务统一能力。 |
| **[21]** | *DualVLA* | 通过 **部分解耦**（dual‑layer数据剪枝 + 双教师蒸馏）缓解 **action degeneration**，实现推理与动作的双向平衡。 | 提出 **VLA Score** 对 **reasoning、intention、action、alignment** 四维度进行细粒度评估。 | 在 **SimplerEnv** 中成功率 **61%**，8 项基准综合得分 **65.4**，显著优于仅微调的 VLA。 |
| **[57]** | *Asking like Socrates* | 解决遥感视觉‑语言模型的 **Glance Effect**，提出 **RS‑EoT**（Evidence‑of‑Thought）与 **SocraticAgent** 迭代证据‑搜索。 | 两阶段 **RL**：先在 **Grounding** 任务上学习证据获取，再在 **RS‑VQA** 上迁移。 | 在多个遥感 VQA & Grounding 基准上取得 **SOTA**，并可视化证据‑检索循环。 |
| **[62]** | *SkeletonAgent* | 将 **LLM** 与 **骨骼动作识别** 双向交互；通过 **Questioner‑Selector** 双代理将混淆类信息引入 LLM，得到更细粒度约束。 | LLM 生成 **关节级约束**；模型在 **NTU RGB+D、Kinetics‑Skeleton** 上提升 **2–5%**。 |
| **[68]** | *Gaussians on Fire* | 用 **3D Gaussian** 表示 **火焰**，通过 **流场 + 线性生命周期** 捕获高频火焰特征，实现 **3‑view** 重建。 | 将 **静态背景** 与 **动态火焰** 分离；硬件同步模式保证 **子帧对齐**。 | 定量/定性实验展示在真实火焰场景下的 **稳定重建**。 |
| **[69]** | *RoadSceneBench* | 轻量级 **中层道路语义** 基准，聚焦 **结构/拓扑推理** 而非纯感知。 | 引入 **HRRP‑T**（层次关系奖励传播 + 时间一致性）训练 VLM，提升对道路拓扑的 **空间‑时间连贯推理**。 | 在多种道路配置上取得 **SOTA**，并提供公开数据。 |
| **[70]** | *Hybrid, Unified and Iterative* | 在 **文本驱动人物异常检索** 中融合 **局部‑全局特征**（LHP）与 **统一多任务损失**（ITC/ITM/MLM/MIM），并使用 **迭代集成** 提升检索精度。 | 通过 **特征选择** 与 **LHP 引导** 实现 **R@1** 提升 **9.7%**。 |
| **[71]** | *Rethinking Cross‑Generator Image Forgery Detection through DINOv3* | 揭示 **冻结视觉基础模型**（DINOv3）天然具备 **跨生成器检测** 能力。 | 基于 **Token‑Ranking + 线性探针** 的 **训练‑免费** 检测框架。 | 在 **All‑Gen**、**COVERAGE** 等跨生成器数据集上提升 **3–5%**。 |
| **[72]** | *AI killed the video star* | 提出 **Dimitra++**，一种 **音频‑驱动的说话头生成** 框架，采用 **Conditional Motion Diffusion Transformer (cMDT)** 对 **3D 动作序列** 进行建模。 | 统一 **唇形、表情、头姿** 生成；对比 **VoxCeleb2、CelebV‑HQ** 显示 **更高自然度**。 |
| **[73]** | *SciPostGen* | 首个 **论文 ↔️ 海报布局** 大规模配对数据集，探索 **检索‑增强布局生成**。 | 基于 **文本检索** 的布局检索 + **生成器**；评估 **布局约束满足度**。 | 公开 **SciPostGen** 与代码，推动学术展示自动化。 |
| **[82]** | *HarmoCLIP* | 在 **CLIP** 中同时提升 **全局对齐** 与 **局部语义**，通过 **Region‑Language Alignment** 与 **细粒度监督**。 | 解决 **global‑local 贸易‑off**，实现 **检索 mAP 提升 69.78%**，Region‑Classification Top‑1 提升 **3.2%**。 |
| **[84]** | *GazeTrack* | 首个 **高精度眼动追踪** 数据集与 **形状误差正则化**，实现 **更低角度误差** 且计算成本更低。 | 用 **坐标展开** 方法将视线投射到屏幕坐标空间。 |
| **[90]** | *VaMP* | 为 VLM 引入 **变分多模态 Prompt Learning**，实现 **实例级**、**不确定感知** 的 Prompt 调整。 | 通过 **后验采样** + **类感知先验** 完成 **端到端训练**。 | 在 **few‑shot** 与 **domain‑generalization** 基准上刷新 SOTA。 |
| **[92]** | *Decoupled DMD* | 解析 **Diffusion Distillation** 中的两大驱动：**CFG Augmentation (CA)** 为核心加速器，**Distribution Matching (DM)** 为正则化。 | 提出 **噪声调度分离**，显著提升 **8‑step** 生成质量。 | 取得 **Z‑Image** 项目采用的 **8‑step** 高质量模型。 |
| **[95]** | *Z‑Image* | 6 B 参数 **单流 Diffusion Transformer**（S3‑DiT），通过 **高效数据/训练管线** 在 **≈314k GPU‑h** 完成全流程训练，
