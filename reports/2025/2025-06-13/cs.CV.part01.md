# 2025-06-13 · cs.CV · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑13 计算机视觉（cs.CV）每日研究动态报告**  
*共 68 篇论文（第 1/1 部分）*

---

## 1. 研究热点概览  

| 热点方向 | 关键问题 | 近期趋势 |
|----------|----------|----------|
| **模型安全与可追溯性** | 生成模型的滥用（Deepfake、伪造图像）<br>视觉‑语言模型的幻觉、对抗攻击 | ① **水印**（C‑reweight）实现无失真可检测的图像生成<br>② **深度伪造归因**（FAME）与 **模型指纹**（FSCA）提升审计能力<br>③ **视觉幻觉抑制**（\mymethod）采用目标‑导向偏好学习<br>④ **多模态大模型固有鲁棒性**（V2LMs）在自动驾驶任务中显著降低对抗误差 |
| **多模态对齐与真实视觉推理** | 文本‑图像/音频‑视觉的跨模态协调<br>模型是否真正“看懂”图像 | ① **MPlanner** 通过循环生成‑编辑闭环提升文本‑图像计划一致性<br>② **TAViS** 引入文本桥接的混合提示，将 **ImageBind** 与 **SAM2** 对齐<br>③ **VFaith‑Bench** 与 **VFaith** 评估并量化视觉推理的忠实度<br>④ **VGR** 通过视觉区域检测 + 视觉‑语言链路增强细粒度推理<br>⑤ **EasyARC** 与 **MTabVQA** 分别建立多图像、表格多跳推理基准 |
| **高效训练、压缩与自适应结构** | 大模型训练成本、推理速度、存储限制 | ① **C‑reweight** 通过聚类权重实现无失真水印并保持生成质量<br>② **Auto‑Connect** 采用 **connectivity‑preserving tokenization** + DPO 实现骨骼拓扑精准生成<br>③ **FIMA‑Q** 用 **FIM** 近似实现 Vision Transformer 超低比特量化<br>④ **GPLQ** 采用“激活‑优先、权重‑后置”两阶段量化，速度快 100×<br>⑤ **D‑MoLE** 动态 LoRA 专家混合，实现 **Continual Multimodal Instruction Tuning** |
| **医学影像与数字病理** | 标注稀缺、模型不确定性、跨模态协同 | ① **Uncertainty‑aware labeling** 在自监督对比学习中加入证据向量，显著降低标注需求<br>② **DMAF‑Net** 引入 **Dynamic Modality‑Aware Fusion** 与 **Relation/Prototype Distillation** 解决不完整多模态分割<br>③ **DISCOVR** 通过线上聚类蒸馏实现心脏超声视频的强表征<br>④ **BreastDCEDL** 提供 2 070 例 DCE‑MRI 数据集并基于 ViT 建模治疗响应 |
| **遥感、环境监测与灾害检测** | 大尺度、多时间步、光谱一致性 | ① **SITS‑Extreme** 利用卫星图像时间序列融合前灾害观测，提升极端事件检测<br>② **DiffFuSR** 组合 **Diffusion‑SR** + 融合网络，实现 Sentinel‑2 全波段 2.5 m 超分辨率<br>③ **AgriPotential** 首个面向农业潜力的多光谱多时相标注数据集<br>④ **Environmental Change Detection (ECD)** 抛弃理想对齐假设，利用大规模未对齐图像库实现实用场景变化检测 |
| **3D 感知、机器人与自动驾驶** | 空间关系捕获、稀疏点云、跨视角一致性 | ① **Dynamic Double Space Tower** 用四层空间金字塔替代注意力，提升 VQA 中实体空间推理<br>② **OV‑MAP** 通过类无关分割投影 3D 探测零样本实例，实现开放词汇 3D 映射<br>③ **GraphGSOcc** 结合语义‑几何图 Transformer 与动态‑静态解耦，提升 3D Gaussian Splatting 占据预测<br>④ **Teleoperated Driving** 评估点云压缩对 3D 目标检测的影响，聚焦 V2X 延迟与带宽<br>⑤ **Efficient Multi‑Camera Tokenization with Triplanes** 将 3D 重建视角引入多摄像头 tokenization，显著降低策略网络输入规模 |
| **数据集/基准构建与评测方法** | 评测不足、任务细粒度、跨模态难度 | **MPlanner**（1100 任务）、**EasyARC**（可程序生成的多图多步推理）、**VFaith‑Bench**（755 条视觉‑语言对）、**PanoBench**（全景编辑基准），以及 **A$^2$LC**、**Wi‑CBR**、**SignAligner**、**DISCO** 等均提供了新任务或新标注，以推动对应子领域的系统评估。 |
| **公平性、偏差与伦理** | 皮肤色、性别、跨语言偏差 | **Fairness‑Skin‑Tone** 将皮肤颜色张量转为概率分布并使用贝叶斯回归做公平评估；**DISCO** 基于因果视角的条件距离相关消除多重偏差； **Rethinking Multilingual VLT** 通过 **AibTrans** 数据集与 **Density‑Aware Evaluation** 发现高资源语言微调会削弱跨语言泛化。 |
| **行为感知、交互与智能体** | 低成本传感、家庭场景、姿态评估 | **AgentSense** 用 LLM‑驱动的虚拟智能体生成居家传感数据；**Wi‑CBR** 融合相位与多普勒特征提升跨域 WiFi 手势识别；**Real‑Time Isometric Pose Feedback** 发布 3600 条姿态视频并提供三维度评估指标；**EgoPrivacy** 首次系统化评估佩戴摄像头的隐私泄漏风险。 |
| **综述与趋势** | 人体轨迹、跨模态交互 | **Recent Advances in Multi‑Agent Human Trajectory Prediction** 对 2020‑2025 的多代理预测方法进行体系化归类，为社交机器人、自动驾驶提供路线图。 |

---

## 2. 代表性工作深度拆解  

### 2.1 模型安全与可追溯性  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|------------|
| 1 | **A Watermark for Auto‑Regressive Image Generation Models** | 首个 **C‑reweight** 水印方案，实现无失真、检测率更高的图像生成防伪 | 利用 **聚类等价 token** 消除 **retokenization mismatch**，兼容主流扩散/自回归模型 | 在 Stable Diffusion、DALL·E‑2 等平台上实验，显著提升检测 ROC |
| 10 | **FAME** | 轻量级时空网络 **Fake Attribution via Multilevel Embeddings**，实现对 **face‑swap Deepfake** 的模型来源归属 | 多层空间‑时间注意力捕获细微生成伪影，运算成本仅为 1/4 传统检测器 | DFDM、FaceForensics++、FakeAVCeleb 上实现最高属性归属准确率 |
| 6 | **Auditing Data Provenance in Real‑world Text‑to‑Image Diffusion Models** | 完全 **黑盒** 数据来源审计框架 **FSCA**，基于 **Feature Semantic Consistency** 的双向语义关联 | 不依赖模型内部中间结果，仅使用生成的图像与文本对进行审计 | 在 LAION‑mi 与 COCO 上对 8 种基线实现 10%‑20% 召回提升，用户级准确率 90%（10 样本/用户） |
| 4 | **Stop learning it all to mitigate visual hallucination** | 提出 **\mymethod**，在 MLLM 中对 **幻觉目标** 进行 **偏好学习**，仅对含幻觉的响应片段进行约束 | 构造包含 **幻觉响应、正确响应、目标对象位置** 的三元数据集，利用 **目标‑导向偏好学习** 抑制幻觉 | 在多任务视觉‑语言基准（MME、VQA‑X 等）上显著降低 hallucination 率，整体性能保持不降 |
| 9 | **Toward Inherently Robust VLMs Against Visual Perception Attacks** | 定义 **Vehicle Vision‑Language Models (V2LMs)**，在不做对抗训练的前提下提供 **固有鲁棒性** | 通过 **跨模态多任务微调**（交通标志、车道、检测）形成统一表示，实验显示攻击下性能仅下降 < 8% | 对比传统 CNN 在 33‑74% 准确率跌落，V2LM 只跌 < 8%；同一模型 **Solo** 与 **Tandem** 的权衡分析 |

### 2.2 多模态对齐与真实视觉推理  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/基准 |
|------|------|----------|----------|-----------|
| 2 | **Enhance Multimodal Consistency and Coherence for Text‑Image Plan Generation** | 首创 **step‑wise 循环生成‑编辑** 框架，实现文本‑图像计划的 **一致性 + 连贯性** | 在每一步 **草稿→编辑→PDDL‑抽取→细化**，可 Plug‑and‑Play 于 Mistral‑7B、Gemini‑1.5、GPT‑4o 等 | 新建 1,100 任务的 **MPlanner** 基准，提出 **multimodal consistency & coherence** 指标 |
| 7 | **TAViS: Text‑bridged Audio‑Visual Segmentation with Foundation Models** | 将 **ImageBind** 与 **SAM2** 通过 **文本桥接** 对齐，实现 **音‑视** 分割 | **Hybrid Prompting**：伪文本提供类原型；**Alignment Supervision** 使用文本桥接共享语义 | 在单源、跨源、语义数据集以及零样本设置上均取得 SOTA |
| 21 | **VFaith** | 首个 **视觉忠实度基准**（VFaith‑Bench）与 **cue‑driven 编辑管线**，量化 MLLM 对视觉信息的依赖程度 | 自动编辑关键视觉线索后测答准确率变化；提供 **Cue‑Impact**、**Faithfulness** 两类指标 | 755 条问答，覆盖 5 类视觉推理；对 LLaVA‑OV、GPT‑4V、MiniGPT‑4 等进行细致分析 |
| 56 | **VGR: Visual Grounded Reasoning** | 在 MLLM 中加入 **视觉区域检索 + 重新播放** 机制，显著提升细粒度视觉推理 | 构建 **VGR‑SFT** 数据集（视觉‑语言混合推理），在 **LLaVA‑NeXT‑7B** 上实现 **30%** token 下降、在 MMStar、AI2D、ChartQA 上分别提升 4.1、7.1、12.9 分 | 对比传统纯语言 CoT 方案，展示显著的视觉定位收益 |
| 55 | **Thought Graph Traversal for Test‑time Scaling in Chest X‑ray VLLMs** | 引入 **测试时推理预算** 与 **组织化医学推理图**，在不改模型的情况下提升报告生成质量 | 将医学先验编码为 **组织‑层级图**，在推理阶段动态延长生成步骤 | 在 MIMIC‑CXR、OpenI 等数据集上超越普通 Prompt + Chain‑of‑Thought 基线 |

### 2.3 高效训练、压缩与自适应结构  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 性能 |
|------|------|----------|----------|------|
| 5 | **Auto‑Connect** | 通过 **connectivity‑preserving tokenization** 与 **Direct Preference Optimization** 实现 **骨骼拓扑** 高保真自动 rigging | 特殊 token 明确定义子骨连接；奖励函数直接量化拓扑正确性；隐式测地线特征指导骨骼选择 | 在 **RigFormer** 中对 3 B 参数模型实现 SOTA 骨骼生成，皮肤变形误差下降 15% |
| 16 | **FIMA‑Q** | 首次将 **Fisher Information Matrix** 与 **KL 散度** 关联，用于 **Vision Transformer** 的 **低比特量化** | **DPLR‑FIM**（对角+低秩）快速近似；块级重构框架；兼容 PTQ 流程 | 在 ViT‑B/16、Swin‑Transformer 上 4‑bit 量化后 Top‑1 精度仅下降 1.2%（比现有方法提升 3‑5%） |
| 45 | **GPLQ** | 端到端 **激活‑优先、权重‑后置** 两阶段量化，保持 **优化 basin**，实现 100× QAT 加速 | 第 1 步只量化激活并使用 **特征模仿 loss** 1 epoch；第 2 步使用 PTQ 量化权重 | 4‑bit ViT‑L/16 在 ImageNet Top‑1
