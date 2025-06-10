# 2025-06-09 · cs.CV · Part 1/1

> 论文数：119 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑09 ‑ cs.CV 当日研究动态报告**  
（共 119 篇论文，全部基于标题与摘要进行客观归纳，未进行任何推断或添改）

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性工作（论文编号） | 关键技术/创新点 | 主要应用场景 |
|------|----------------------|----------------|--------------|
| **1. 3D 场景重建、神经渲染与 Gaussian Splatting** | 1、43、44、63、102、19、45、4DGT(102) | **3D Gaussian Splatting (3DGS)** 与 **层次视角评分**、**宽基线改进（ProSplat）**、**开箱即用的实例分割（OpenSplat3D）**、**跨模态 Diffusion 驱动的 3D 资产插入（R3D2）**、**全流水线的 4D 高效推理（4DGT）**、**视频‑→‑3D 扩散（NOVA3D）** | 虚拟现实、游戏、影视、自动驾驶模拟、机器人感知、AR/VR 场景编辑 |
| **2. 医学图像分割与跨模态诊断** | 4、12、14、42、68、71、86 | **C3S3**（竞争‑对比学习）、**FAMSeg**（Mamba‑增强注意力）、**PhysiInter**（物理映射‑约束）、**FMaMIL**（频域‑Mamba‑MIL）、**LogoSP**（全局‑频域聚类）、**FreeGave**（无先验的 3D 物理学习）、**CXR‑LT 2024**（长尾‑零样本胸片诊断）| 病灶分割、超声胎儿测量、人体交互动作合成、组织学弱监督分割、历史医学影像分析 |
| **3. 多模态大模型（LLM/VLM）评估、提示工程与安全** | 6、31、57、78、97、98、99、112、118、104、114 | **ARGUS**（视频‑LLM 幻觉/遗漏度量）、**Uncertainty‑o**（跨模态不确定性统一评估），**RCTS**（树搜索‑重排提升推理），**MM‑ICL 失效分析**、**Vision‑Transformer 注册自由化**、**AquaCluster**（自监督雷达‑水体检测）、**文化偏见（CuRe）**、**构造性偏见（CREPE）** | 视频描述、跨模态问答、视觉推理、模型安全、跨语言/文化生成、解释性评估 |
| **4. 目标检测/分割的专用增强（农业、工业、细粒度）** | 2、23、40、41、56、70、73、84、113 | **CBAM‑STN‑TPS‑YOLO**（空间‑自适应注意力与非刚性 TPS），**Synthetic‑Industrial‑Parts（SIP15‑OD）**（全合成工业检测数据），**HieraEdgeNet**（多尺度边缘增强），**ROBIN**（密集关系图生成），**多尺度边缘‑注意力（HieraEdgeNet）**，**统一视觉‑LLM（SpatialLM）**，**OneIG‑Bench**（细粒度 T2I 评估），**Jamais Vu**（关键点转 3D） | 农业监测、制造业机器人视觉、显微镜花粉检测、关系推理、变化检测、图像生成评估 |
| **5. 隐私攻击与模型防御** | 9、25、33、75、79、104 | **MrM**（黑盒多模态 RAG 会员推断），**SPTI**（私有文本中介实现 DP 图像合成），**Diffusion‑基模型攻击**（合成数据生成替代模型），**Video‑Unlearning**（拒绝向量‑概念删除），**DTwinSeger**（数字孪生分割解耦），**CuRe**（文化偏差量化） | 多模态检索、数据共享、模型抽取、生成模型安全、跨文化生成公平性 |
| **6. 视频理解、追踪与自动驾驶** | 7、21、34、49、63、85、95、103、105、107、115 | **DINO‑CoDT**（协同检测‑跟踪）、**Genesis**（多视角‑LiDAR‑视频生成），**SceneRAG**（场景级 RAG 视频理解），**ETA**（前置思考‑双模推理），**R3D2**（动态 3D 资产插入），**ZeroVO**（零标定视觉里程计），**ReCogDrive**（LLM+Diffusion 端到端自动驾驶），**IGraSS**（图约束的基础设施网络提取），**Surgeon‑Style Fingerprinting**（手术动作建模），**Highly‑Compressed Tokenizer**（无需训练的图像生成） | 自动驾驶感知、车路协同模拟、轨迹预测、导航、机器人操作、手术辅助 |
| **7. 生成式 AI（视频、图像、音频、3D 内容）** | 5、19、45、66、71、93、96、116、122、123、124、127、128、129 | **GFVC 综述**（生成式面部视频编码），**DriveAnyMesh**（4D 扩散驱动网格动画），**NOVA3D**（单图‑3D 生成），**PolyVivid**（多主体视频定制），**FreeGave**（无先验 3D 物理学习），**MTV**（音频‑同步视频生成），**Dreamland**（模拟器‑生成模型混合世界），**Mirage**（音频‑驱动 A‑roll 视频），**M2Restore**（MoE + Mamba‑全能图像修复），**MADFormer**（AR‑Diffusion 混合） | 虚拟人物、音乐视频、实时编辑、跨模态创作、AR/VR 内容生产 |
| **8. 数据集/基准与评测框架** | 5、10、23、24、31、34、35、41、58、69、71、84、90、101、110、111、115、119 | **GFVC‑Benchmark**（生成式面部视频压缩），**CFQA**（压缩特征语义质量），**SIP15‑OD**（工业合成检测），**APTOS‑2024**（Fundus→OCT 生成挑战），**Uncertainty‑o**（全模型不确定性），**SceneRAG**（场景级 RAG 基准），**SurgBench**（手术视频大规模基准），**ROBIN**（合成 Visual Genome），**Image‑Reconstruction‑Analysis**（视觉特征可解释性），**Ping‑Pong 轨迹预测**（事件相机），**FreeGave**（3D 物理学习数据），**OneIG‑Bench**（T2I 多维度评估），**UA‑Pose**（6D 物体姿态‑不确定性），**StableMTL**（部分标注多任务），**GIQ**（3D 几何推理），**LLM‑T2I 对比**（解码器 LLM），**Highly‑Compressed Tokenizer**（0‑训练生成） | 为各细分子任务提供统一衡量、促进复现、推动新方法验证 |
| **9. 其它创新** | 30、32、36、38、41、44、46、48、50、52、55、57、62、72、74、77、82、87、92、101、108、109、111、113、115、117、118 | **SIFLip**（说话人不变特征）、**Super Encoding Network**（递归多模编码器），**DragNeXt**（句柄‑区域优化的拖拽编辑），**EP‑VLM**（事件‑先验稀疏化），**ROBIN**（关系图密集标注），**OpenSplat3D**（开词汇 3D 实例分割），**Adaptive Blind SR**（空间‑特异/通用退化分支），**ReverB‑SNN**（权重‑反转二进制 SNN），**SpikeSMOKE**（低功耗 3D 检测），**Flow‑Anything**（从单视图生成光流），**VLAgent**（神经‑符号复合推理），**RCTS**（树搜索‑RAG），**M2Restore**（MoE‑Mamba‑CNN），**STSSM**（状态空间事件流光流），**EgoM2P**（全模态 4D 预训练），**U‑Net 变化检测综述**（遥感），**SpaCE‑10**（空间推理基准），**Interpretability‑评估框架**（人机协作），**Kyvo**（语言‑图像‑3D 对齐），**Chat‑GP‑的安全评估**、**SAAF**（建筑立面多模态分割） | 涉及音视频编辑、稀疏视觉、神经‑符号、硬件友好 SNN、跨域流畅等方向的技术突破。 |

> **总体趋势**：  
> 1. **3D Gaussian Splatting 体系化**——从视角评分、宽基线渲染、实例分割到跨模态 Diffusion 插入，已形成完整生态链。  
> 2. **多模态大模型安全与可解释**——大规模评估工具（ARGUS、Uncertainty‑o、RCTS、MM‑ICL）以及针对隐私的攻击/防御（MrM、Video‑Unlearning）同步出现。  
> 3. **提示/适配器在跨域少样本学习中的新用法**（Adapter‑Decoupler、Domain Feature Navigator、Prompt‑as‑Decoupler）。  
> 4. **生成式 AI 进入物理层面**：视频‑‑3D、音频‑同步、物理‑约束映射（PhysiInter、FreeGave、NOVA3D）正向“可实现的真实世界内容生成”迈进。  
> 5. **数据/基准爆发**：从压缩特征质量、医学 3D OCT、手术视频、跨模态检索到几何推理、空间智能等，构建了评测生态，推动方法快速迭代。

---
