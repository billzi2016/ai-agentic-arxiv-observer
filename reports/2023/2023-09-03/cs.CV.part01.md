# 2023-09-03 · cs.CV · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑03 计算机视觉（cs.CV）当日研究动态报告  

**数据来源**：本日 arXiv cs.CV 类别共收录 36 篇论文（标题+摘要）。  
**报告目标**：在严格遵循原文信息的前提下，系统梳理当日热点研究方向，归纳共性技术趋势，列举每篇论文的核心贡献、方法要点、任务场景、实验数据与评估指标，帮助非专业读者快速把握前沿动态。

---

## 一、热点方向概览  

| 方向 | 涉及论文（编号） | 主要任务/应用 |
|------|------------------|----------------|
| **遥感与灾害评估** | 1、3、35 | 场景分类、建筑损毁检测、遥感图像生成 |
| **多模态/跨模态学习** | 4、8、9、19、20、21、28、31 | 具身参照理解、图文对齐、跨域检测、视觉定位、视觉‑语言微调、知识推理 |
| **视频检索与动作理解** | 2、12、14、15、30、31、32 | 视频相似性检索、红外小目标检测、对抗攻击、单目3D检测、开放集动作识别、动作捕捉预训练 |
| **目标检测与跟踪** | 6、10、11、23、24、25、26、27、33、34 | 无监督多目标跟踪、面部聚类社交图谱、任务驱动检测、车辆 ReID、曝光/融合、视觉‑惯性人姿态、图像篡改检测、3D 场景风格化 |
| **文本/文字识别** | 7、8 | 场景中文文字、零样本/少样本文字识别 |
| **对抗鲁棒性 & 防御** | 12、13、14、15、36 | 红外小目标、海底图像增强、深度伪造攻击、单目3D 检测、通用对抗防御 |
| **生成模型（Diffusion/Flow）** | 24、35、32 | 曝光/融合、遥感图像生成、Diffusion + Normalizing Flow |
| **自监督 / 弱监督学习** | 2、6、16、22、26、29、30、34 | 半监督视频检索、无监督 MOT、医学图像合成、事件‑帧相机融合、弱监督篡改检测、硬负样本 HAR、场景去偏、解剖一致伪模态 |
| **细粒度/层次分类** | 5、18、23、24、28 | 食物层次分类、文档理解、车辆 ReID、曝光校正、视觉‑语言推理 |
| **其他新颖技术** | 17、33、36 | 多曝光融合的自动搜索、UAV 激光树木分割基准、轻量化对抗防御 |

从整体上看，**多模态融合、跨域适应、对抗鲁棒性以及生成模型的高效采样**是本日最为集中呈现的研究潮流；在遥感和灾害评估领域，**持续学习（Continual Learning）**与**低分辨率到高分辨率的生成**再次成为热点。

下面对每个热点方向进行更细致的讨论，先概括共性技术点，再逐篇列出具体贡献。

---

## 二、遥感与灾害评估  

### 1. 共性技术趋势  
- **持续学习（Class‑Incremental Learning, CIL）**：面对卫星数据随时间出现新类别的现实需求，采用 **记忆回放（replay‑memory）** 与 **课程学习（curriculum）** 相结合的方式，尽量降低旧类遗忘。  
- **高分辨率图像需求**：研究普遍给出 **3 m**（检测）与 **1 m**（分类） 的分辨率阈值，说明硬件与数据质量仍是瓶颈。  
- **生成模型用于遥感图像**：利用 **Diffusion** + **Super‑Resolution** 进行从文本到卫星图像的端到端合成，提高数据可获取性。  

### 2. 论文细节  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/数据集 | 关键结果 |
|------|------|----------|----------|-------------|----------|
| **1** | Efficient Curriculum based Continual Learning with Informative Subset Selection for Remote Sensing Scene Classification | 首个专注于遥感场景分类的 **CIL** 框架，提出 **课程学习** 与 **信息子集选择** 两大模块 | (1) 按新类与旧类相似度构建学习课程，降低忘记；(2) 在记忆库中挑选 **高置信度** 样本构建 replay，抑制噪声 | NWPU‑RESISC45、PatternNet、EuroSAT（遥感场景基准） | 相比现有方法显著提升 **stability‑plasticity** 权衡，CIL 性能提升明显 |
| **3** | AB2CD: AI for Building Climate Damage Classification and Detection | 系统评估 **建筑损毁检测** 在不同灾害、分辨率下的上限，并比较多种网络骨干和集成方式 | 使用 **U‑Net Siamese** 集成模型（ResNet、SE、DPN）进行检测；解析 **分辨率阈值**（≤3 m 检测，≤1 m 分类） | xBD 数据集（全球灾害遥感），以及 xView2 基准和 Ahr Valley 实地数据 | 采用 **U‑Net Siamese Ensemble** 获得 **F1=0.812**（xView2）并给出跨灾害泛化分析 |
| **35** | RSDiff: Remote Sensing Image Generation from Text Using Diffusion Model | 首个 **文本‑到‑遥感图像** 的两阶段 Diffusion 框架，实现高分辨率卫星图像合成 | (1) **Low‑Resolution Diffusion Model (LRDM)** 将文本、图像嵌入映射到低分辨率；(2) **Super‑Resolution Diffusion Model (SRDM)** 对低分辨率图像进行细化；共享潜在空间 | RSICD（遥感图像描述数据集） | 在定量指标上优于已有模型，生成图像在地理细节和空间分辨率上更准确 |

**趋势解读**：遥感领域正从 **被动分类** 向 **主动生成** 与 **持续学习** 迁移，文本驱动的图像合成有望缓解标注成本、提升灾害快速响应的可视化能力。

---

## 三、多模态／跨模态学习  

### 1. 共性技术趋势  
- **显式视角对齐**：在具身参照任务中通过 **视角旋转**（view rotation）实现“从发送者视角”看世界。  
- **大语言模型（LLM）+ 视觉模型的知识抽取**：利用 **Chain‑of‑Thought (CoT) Prompting** 将任务需求转化为 **可解释的属性**，提升任务驱动检测的可解释性。  
- **记忆库增强的跨域检测**：使用 **全局记忆模块** 存储所有源域实例特征，跨域匹配更全面。  
- **零样本视觉定位**：直接把 **预训练的 CLIP‑like 模型** 用于 **视觉定位（visual grounding）**，无需微调。  

### 2. 论文细节  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/数据集 | 关键结果 |
|------|------|----------|----------|-------------|----------|
| **4** | Spatial and Visual Perspective‑Taking via View Rotation and Relation Reasoning for Embodied Reference Understanding | 首次在**具身参照理解**中统一 **空间与视觉视角** 通过 **REasoning from your Perspective (REP)** | 1) **View Rotation**：在 3D 坐标系中把 receiver 移到 sender 位置并对齐姿态；2) **Relation Reasoning**：多模态（语言、手势、视觉、空间）的协同推理。 | YouRefIt 数据集 | 在 Prec@0.5 上提升 **+5.22%**（绝对值） |
| **8** | Chinese Text Recognition with A Pre‑Trained CLIP‑Like Model Through Image‑IDS Aligning | 首个将 **CLIP‑like** 的图像‑文本对齐用于 **中文字符** 零样本识别 | 1) 预训练阶段把 **印刷字符图像** 与 **Ideographic Description Sequence (IDS)** 对齐，得到字符的 **canonical representation**；2) 在下游任务中，用该表征监督 **单字符 → 行文本** 识别 | CCR 与 CTR 基准（包括零样本字符） | 在 CCR 中刷新最佳，在 CTR 中多数基准超越，能够 **零样本识别** 新字符 |
| **9** | MILA: Memory‑Based Instance‑Level Adaptation for Cross‑Domain Object Detection | 解决跨域检测中 **mini‑batch 采样不足** 的问题，引入 **全局记忆库** 存储所有源域实例特征 | - **Memory Module**：按类别累计源实例特征；- **Memory Retrieval**：为每个目标实例检索最相似的源实例进行对齐 | 多种跨域情形（如 Cityscapes → Foggy Cityscapes 等） | 相比非记忆方法显著提升检测 AP |
| **19** | VGDiffZero: Text‑to‑image Diffusion Models Can Be Zero‑shot Visual Grounders | 让 **生成式 Diffusion** 模型直接用于 **视觉定位**（visual grounding），不进行任何微调 | - **Region‑Scoring**：结合 **全局+局部** 上下文，对每个候选框计算匹配分数 | RefCOCO 系列数据集 | 零样本定位性能接近专门微调的模型 |
| **20** | EdaDet: Open‑Vocabulary Object Detection Using Early Dense Alignment | 发现 **CLIP‑level 对齐** 在 **对象层面** 过度拟合基类，提出 **Early Dense Alignment (EDA)** 在 **密集特征层面** 对齐，保持细粒度语义 | - 用 **对象级监督** 学习 **密集特征** 对齐；- 保留局部纹理信息，提升对 **novel** 类别的检测 | COCO（novel box AP50）与 LVIS（rare mask AP） | 在 COCO 上新类 AP50 提升 **+8.4%**，LVIS 上 **+3.9%** |
| **21** | LoGoPrompt: Synthetic Text Images Can Be Good Visual Prompts for Vision‑Language Models | **视觉 Prompt** 的新思路：用 **合成文字图像** 作为视觉提示，直接喂给 VLM（如 CLIP） | - 将分类任务视作 **视觉 Prompt 选择**；- **无需学习** 视觉 Prompt 参数，利用现成的合成文字图像 | 16 个数据集（few‑shot、base‑to‑new、domain generalization） | 在所有设置下均优于最先进的 Prompt‑tuning 方法 |
| **28** | BDC‑Adapter: Brownian Distance Covariance for Better Vision‑Language Reasoning | 将 **Brownian Distance Covariance (BDC)** 引入 VLM 微调，克服 **线性协方差** 的局限，捕获 **非线性关系** | - **BDC‑prototype similarity** 用于视觉‑语言特征匹配；- **Multi‑modal reasoning network** 进行预测 | 多个下游视觉任务（分类、检测） | 超越 Tip‑Adapter 等方法，提升 **显著**（大幅） |
| **31** | COMEDIAN: Self‑Supervised Learning and Knowledge Distillation for Action Spotting using Transformers | 为 **动作定位**（action spotting）构建三阶段预训练管线，先自监督学习空间 Transformer，再用 **知识蒸馏** 融合全局时序信息 | - **自监督短视频** 预训练；- **特征库** 为时间 Transformer 提供教师信号；- 最后微调到 SoccerNet‑v2 | SoccerNet‑v2 | 获得 **SOTA**，收敛更快 |

**趋势解读**：跨模态对齐正从 **粗粒度的图像‑文本对应** 向 **细粒度、视角感知、结构化语义（IDS、BDC）** 迁移；记忆库与全局检索成为跨域检测的核心手段，而 **零样本能力**（VGDiffZero、LoGoPrompt）已被证实可通过大模型的潜在对齐实现。

---

## 四、视频检索、动作理解与对抗鲁棒性  

### 1. 共性技术趋势  
- **混合时空特征 + 动态时间规整（DTW）**：用于大规模视频检索，兼顾 **卷积与循环** 网络的时空表达。  
- **对抗训练在特定视觉域**：红外小目标、深度伪造检测、单目 3D 检测等场景均加入 **双层/深度感知的对抗策略**，提升鲁棒性。  
- **场景偏差消解**：在 **开放集动作识别** 中通过 **场景去偏（scene‑debiasing）** 与 **对抗场景分类**，减轻背景干扰。  

### 2. 论文细节  

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/数据集 | 关键结果 |
|------|------|----------|----------|-------------|----------|
| **2** | Semi‑supervised 3D Video Information Retrieval with Deep Neural Network and Bi‑directional Dynamic‑time Warping Algorithm | 首个 **半监督** 的 2D/3D 视频检索框架，结合 **CNN+RNN** 自动编码器与 **双向 DTW** 相似度 | - 自动编码器生成 clip 向量；- 双向 DTW 计算序列相似度 | CC_WEB_VIDEO、Youtube‑8m、S3DIS、Synthia | 在所有数据集上均优于现有 SOTA |
| **12** | Enhancing Infrared Small Target Detection Robustness with Bi‑Level Adversarial Framework | 为 **红外小目标检测** 引入 **双层对抗学习**：下层生成最具破坏性的噪声，上层提升检测器鲁棒性 | - **层级强化学习** 挖掘最有害噪声；- **空间‑频率交互网络** 进行特征分离 | 多种红外目标基准 | IOU 提升 **21.96%**（跨噪声）与 **4.97%**（通用） |
| **13** | CARNet: Collaborative Adversarial Resilience for Robust Underwater Image Enhancement and Perception | 解决 **水下图像增强** 与 **后续检测** 的对抗脆弱性，搭建 **可逆网络 + 攻击模式判别器** | - **可逆网络** 分离扰动；- **Bilevel 攻击优化** 同时提升视觉质量与检测鲁棒性 | 水下增强与检测基准 | 检测 mAP 提升 **6.71%**，图像质量也更佳 |
| **14** | Turn Fake into Real: Adversarial Head Turn Attacks Against Deepfake Detection | 首个 **3D 视角对抗**（AdvHeat）针对深伪造检测器，利用 **单视图合成 360° 头部旋转** | - 随机搜索/查询优化生成 3D 视角；- 在真实‑黑盒场景测试 | FaceForensics++ 合成 360° 视角数据集 | 成功率 **96.8%**（360 步），可在 50 步内搜索 |
| **15** | AdvMono3D: Advanced Monocular 3D Object Detection with Depth‑Aware Robust Adversarial Training | 为 **单目 3D 检测** 设计 **深度感知的对抗训练**（DART3D） | - 先构造 **IDP** 对抗攻击破坏 2D/3D 预测；- 基于 **不确定性残差学习** 强化防御 | KITTI 3D 检测 | 在 Easy/Mod/Hard 上 AP 提升 **3.2‑4.4
