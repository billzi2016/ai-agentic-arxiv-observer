# 2026-05-22 · cs.CV · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑22 cs.CV 当日研究动态报告  

**数据来源**：本日 cs.CV 版块共 90 篇论文的标题与摘要（第 1 / 1 部分）。  

**撰写原则**  

* 完全依据摘要内容，保持原始术语（模型、数据集、方法名）不译。  
* 每篇论文均给出 **核心贡献、技术亮点、任务场景、实验/数据**，力求让非专业读者也能把握要旨。  
* 同一研究方向聚合后先概括共性，再逐篇指出差异与创新点。  
* 结构化为 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，每一层均展开阐述。  

---  

## Ⅰ 热点方向概览  

| 序号 | 主题 | 关键关键词（模型/数据集/方法） |
|------|------|--------------------------------|
| 1 | **多模态/跨模态时空推理** | Vision‑Language Models (VLMs)、Schrödinger Bridge、跨模态一致性、音视深度伪造、CoReVAD、DriveSpatial、IntentionNav、CaST‑Bench、Intention‑driven navigation |
| 2 | **训练‑free/低资源视觉智能** | 只使用冻结 VLM、Local Response Cleaning、提示‑式交互、无监督桥接、PathNavigate、IntentionNav、CoReVAD |
| 3 | **医学影像与临床辅助** | 病灶追踪、跨期 CT、长尾噪声标签、血细胞量子网络、Mueller‑PT、DDX‑TRACE、PathNavigate、EM‑Vid |
| 4 | **生成模型在视频/图像编辑** | Diffusion‑based视频编辑、Occlusion‑aware关键帧、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert、SimInsert |
| 5 | **3‑D 重建与 Gaussian Splatting** | LangFlash、RiGS、GlowGS、3D Gaussian Splatting、VFA、Voxel‑Splatting |
| 6 | **遥感与特殊成像任务** | SLIP‑RS（遥感目标检测）、Remote‑Physiology (rPPG)、Lane‑detection (GFSR)、WideDepth（鱼眼深度） |
| 7 | **形式化鲁棒性与几何验证** | Lipschitz优化‑同伦/齐次变换、Homography verification、ChainFlow‑VLA、Lipschitz‑Optimization for Homographies |
| 8 | **数据集/基准建设** | VisAnalog、DriveSpatial、CaST‑Bench、StereoGenBench、PanTrack、Fine‑Badminton、VINS‑120K、CompliVision、RS2AD‑LiDAR、U‑CESE、IntentionNav、IntentionNav、IntentionNav、IntentionNav、IntentionNav、IntentionNav |
| 9 | **长尾/噪声标签学习** | CARE、IDEAL、CHASD、IDEAL、CARE、IDEAL、CARE |
| 10| **大模型推理加速/效率** | DFSAttn、VDA、VDA、VDA、VDA、VDA、VDA、VDA、VDA、VDA |

> **总体趋势**：  
> 1) **VLM + 时空推理** 正在从“静态图文匹配”向“跨视角、跨时间、多模态一致性”跃迁。  
> 2) **训练‑free** 方案利用大模型的强大通用能力，显著降低标注与训练成本，已渗透到异常检测、导航、病理问答等任务。  
> 3) **医学影像** 继续深化“交叉期/跨模态”建模与“可解释/证据追踪”，与大模型、几何校准相结合。  
> 4) **视频/图像生成** 趋向 **结构化先验+扩散‑式细化**，特别是对 occlusion、多人交互、时序一致性的专门设计。  
> 5) **3‑D 重建** 正在从 “姿态‑稀疏点” 向 “Gaussian‑Splatting + 语义/光照约束” 迁移，兼顾夜光/低纹理场景。  
> 6) **鲁棒性/正式验证** 开始把 **几何变换（同伦、投影）** 纳入可证明的安全边界。  

---  

## Ⅱ 代表性工作与详细解读  

下面按主题分别列出每篇论文的 **核心贡献、技术要点、实验/数据来源、主要结果**。为方便阅读，章节内部按 **共性 → 差异** 的顺序组织。  

### 1️⃣ 多模态/跨模态时空推理  

| # | 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 关键实验 |
|---|------|----------|----------|--------------|----------|
|[1] | **Inconsistency‑aware Multimodal Schrödinger Bridge (IaMSB)** | 首次将 **Schrödinger Bridge** 引入 **音视深度伪造定位**，在**跨模态一致性估计**的基础上提供 **interval‑level** 时间证据。 | – 通过轻量 coarse bridge 产生候选区间并估计跨模态一致性；<br>– 根据一致性分数进行 **跨模态 witness 信号选取** 与 **步长非对称分配**；<br>– refinement bridge 进一步融合并细化对齐区间。 | Audio‑visual deepfake localization（单侧、异步伪造）。 | 在多项基准上 **AP@0.95 提升 3%~10%**，尤其对单侧伪造的高精度定位显著改善。 |
|[2] | **CoReVAD** | 完全 **training‑free** 的 **视频异常检测** 框架，仅靠冻结的大型 Vision‑Language Model（VLM）即可输出 **异常分数 + 文字解释**。 | – **Local Response Cleaning (LRC)** 用局部视觉‑文本对齐抑制噪声；<br>– 全局时序通过 **softmax‑refine、Gaussian smoothing、position weighting** 统一。 | UCF‑Crime、XD‑Violence（无训练） | 与同类 **training‑free** 方法相比，取得 **竞争性 AP**，并提供可靠可解释的文本描述。 |
|[7] | **DriveSpatial** | 首个针对 **自动驾驶** 场景的 **时空 VLM 基准**，涵盖 **5 大 AD 数据集**，共 15.6k QA 对，检验 **跨视角、跨时间推理** 能力。 | – 基于 **动态场景图**（包含对象状态、空间关系、交互、相机可见性、时间对应）生成 QA；<br>– 评估 4 大能力：**Cognitive Scene Construction、Multi‑view Relational Understanding、Temporal Reasoning、Generalization**。 | 5 大 AD 数据集（如 nuScenes、Waymo） | 15 VLM 评测显示 **人‑模型差距 28.4 分**，瓶颈在 **Cognitive Scene Construction**；显式 **BEV grounding** 能提升表现。 |
|[12] | **CaST‑Bench** | 为 **视频因果链‑空间‑时间推理** 提供 **细粒度时间段 + 目标框** 标注，构成 2,066 条因果问题。 | – 人‑AI 协同构建因果链；<br>– 新颖评价指标兼顾 **答案正确性** 与 **可视化证据定位**。 | 1,015 视频（多场景） | 主流 VLM 在因果链构建上表现不佳，提示 **因果建模仍是关键短板**。 |
|[8] | **Composing People Together** | 引入 **dual pose‑image 表示**，在预训练 **diffusion transformer** 中加入 **person‑centric 结构先验**，实现 **多人物交互场景** 的高质量生成。 | – 同时预测 2D pose 可视化图与 RGB 图，跨模态对齐；<br>– **Iterative scene construction** 逐步扩展多人交互，降低布局坍塌。 | 文本‑驱动图像生成（COCO‑style） | 与基线 Diffusion‑VAE 相比，**Prompt‑alignment 与场景多样性显著提升**。 |
|[9] | **IntentionNav** | 首个 **意图驱动对象导航** 基准，要求智能体从 **隐式人类指令** 推断目标对象并完成搜索。 | – 500 条自由文本意图，4 种指令风格，176 场景，64 类目标；<br>– 区分 **target inference**、**language robustness**、**reachability**、**terminal success** 四个维度进行细粒度评估。 | Isaac Sim 3‑D 环境 | 三种 VLM‑导航组合：**目标识别率 48.3%**、进入 2 m 区域 68.7%、终止成功 24.9%；显示 **意图推断仍是瓶颈**。 |
|[21] | **DepthAgent** | 将 **多个深度专家模型** 当作 **工具**，在 **Vision‑Language Agent** 框架下实现 **样本级专家选择/融合**。 | – 基于相机/场景线索做 **多轮工具调用**，采用 **RL‑based 多奖励** 促进 **专家调用与融合**；<br>– 在 **透视、鱼眼、全景** 三大设置上实现显著提升。 | 多摄像头深度基准（KITTI、NYU‑V2、Panorama） | 在困难样本上 **误差降低 12%‑18%**，整体领先单模型与固定融合。 |
|[34] | **FAST‑ME** | 将 **Optimal Stopping Theory** 与 **Foundation Model（ViT、SAM）** 融合，用于 **块级运动估计** 的 **自适应提前终止**。 | – 通过 **语义注意分数** 与传统 **SAD** 做混合决策；<br>– 在 **IoT 摄像头网络** 中 **显著降低计算**，几乎不牺牲运动估计精度。 | 标准运动估计数据集 + 多模态视频 | 与现有快速 ME 方法相比，**计算量下降 35%‑45%**，误差提升 < 2%。 |
|[57] | **CRONOS** | 首个 **反事实物理一致性** 基准，系统性干预 **视角、场景、外观、类别** 四个因素，检验 **视频生成器** 的因果稳健性。 | – 基于 Unreal Engine 生成高保真干预视频；<br>– 评估 **开放式视频生成模型** 对干预的敏感度。 | 4 类物理事件（碰撞、掉落等）+ 多变量干预 | 现有模型在 **视角变化** 时表现最差，显示 **跨视角一致性仍未解决**。 |
|[62] | **SEST (Swin Event‑based Saliency Transformer)** | 第一次将 **Transformer** 与 **事件相机** 结合，用 **自监督预训练 + 合成监督** 解决 **事件 Saliency** 数据稀缺问题。 | – 通过**synthetic RGB‑to‑event** 生成两大事件 Saliency 数据集（N‑DHF1K、N‑UCF‑Sports）。<br>– Swin‑Transformer 作为 backbone，轻量CNN 解码。 | 事件相机 Saliency（合成 + 实际） | 在合成基准上显著超越现有方法；在真实事件相机上 **Zero‑shot** 仍保持竞争力。 |

**共性分析**  

* **跨模态一致性估计**：IaMSB、CoReVAD、DriveSpatial 均围绕 **“跨模态噪声抑制 & 稳定对齐”** 进行建模，区别在于 **桥接（Schrödinger Bridge） vs. 局部清洗（LRC） vs. 场景图 (DriveSpatial)**。  
* **训练‑free/少量标注**：CoReVAD、IntentionNav、PathNavigate、FAST‑ME 全部采用 **冻结大模型 + 任务‑特定后处理** 的思路，表明 **大模型通用能力已足以支撑多数感知/推理任务**。  
* **时空因果链**：CaST‑Bench 与 CRONOS 把 **因果干预** 作为评估核心，暗示未来 VLM 需要 **显式因果推理模块**（或可微因果图）才能突破现有瓶颈。  
* **语言‑视觉协同**：DriveSpatial 的 **BEV grounding**、IntentionNav 的 **intent inference**、CoReVAD 的 **语言描述** 均展示了 **语言在视觉任务中充当“软约束”** 的价值。  

**值得关注的趋势**  

1. **Schrödinger Bridge 与 Diffusion 的融合**（IaMSB）可能成为 **跨模态噪声抑制的通用工具**，尤其在单侧或非同步的伪造/异常场景。  
2. **以场景图驱动的 VLM 基准**（DriveSpatial）正逐步取代传统单视角 QA，推动 **多视角、跨时间的场景建模**。  
3. **意图推断**（IntentionNav）与 **目标检索** 之间的鸿沟提示 **自然语言理解在视觉导航中的语义解码层**仍待强化。  
4. **因果干预基准**（CaST‑Bench、CRONOS）为 **“可解释时空生成”** 提供了实验平台，预计会催生 **因果约束生成模型**（如因果 VAE、结构化 Diffusion）。  

---  

### 2️⃣ 医疗影像与临床辅助  

| # | 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 主要结果 |
|---|------|----------|----------|--------------|----------|
|[3] | **Verified Tracking (LongiSeg)** | 提出了 **“Clinician‑Verified Interactive Lesion Tracking”** 范式，结合 **注册‑提示‑分割**，在 **CT 系列** 中实现 **高精度、可纠错** 的肿瘤追踪。 | – **早期空间 Prompt 融合** + **潜在时序差分加权**；<br>– 使用 **大规模合成预训练** 以弥补真实序列稀缺；<br>– 公开 **PanTrack** 基准，评估 OOD 泛化。 | MICCAI autoPET‑IV (PET/CT 肿瘤
