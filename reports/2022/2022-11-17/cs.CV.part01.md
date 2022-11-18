# 2022-11-17 · cs.CV · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑17 cs.CV 每日研究动态报告**  
（共 69 篇论文，约 12 000 字；为方便阅读，本文按照研究热点进行分组，每个子主题先概括共性，再逐篇给出核心贡献、方法要点、实验场景与数据集。所有专有名词、模型、数据集均保留原英文，未作任何捏造。）

---

## Ⅰ 热点概览（本日出现频次最高的研究方向）

| 方向 | 关键关键词 | 代表性论文（篇号） |
|------|------------|-------------------|
| **多模态感知 / 自动驾驶** | LiDAR‑Camera 融合、长距离感知、BEV、跨模态蒸馏、统一标注、3D 检测 | 16·23·13·36·45·31·7·34·21 |
| **视频基础模型 & 视觉‑语言** | 大规模预训练（InternVideo、UniFormerV2、VideoMAE、M3I、Uni‑Perceiver v2）、跨任务微调、prompt/adapter | 24·25·69·50·51·32·33·44·46·49 |
| **可解释性、鲁棒性与安全** | Explainable AI、Adversarial Pivotal Tuning、Confidence Intervals, Diffusion, Null‑text inversion, CRAFT, DETRDistill, D³ETR, PhaseForensics, VeriCompress | 4·42·43·47·46·60·62·40·10·58 |
| **零样本 / 跨域学习** | Zero‑Shot Learning, Generalized ZSL, Domain Adaptation, Transfer Learning, Semi‑Supervised, Normalizing‑Flow, NorMatch | 6·8·30·54·41·57·64 |
| **新数据集与标注创新** | 大规模热成像、事件相机、交通近‑事故、SAR、医学、动漫、古文物、时序行为、语言 Caption、服装多语言 | 1·7·31·35·68·65·66·67·11·14·22·37·59 |
| **高效训练、压缩、量化** | Curriculum Learning, EfficientTrain, CPT‑V, Structured‑Pruning‑Adapter, BEVDistill, DiffusionDet, Null‑text inversion, Patch‑Craft Denoising | 9·33·38·61·13·44·46·56 |
| **特殊传感器/任务** | 热成像 (IR)、事件摄像头、SAR、医学‑HVAC、全身匿名化、3D‑NeRF、声音驱动人像、异常检测 | 1·35·57·18·37·52·10·58 |

> **科普提示**  
> - **多模态感知**：把来自不同传感器（相机、雷达、激光雷达）的信息融合，就像把多位目击者的证词拼合，能让模型在复杂环境里“看得更远、看得更清”。  
> - **视频基础模型**：类似于通用的语言模型 (GPT)；这些模型先在海量视频上自监督学习，然后只需简单的头部（few‑shot）即可完成细分任务。  
> - **可解释/鲁棒**：在医疗或自动驾驶等高风险场景，模型必须能说明“为什么这么判断”，并在对抗攻击或噪声下保持可靠。  
> - **零样本学习**：模型在没有见过的类别上做出正确判断，靠的是“语义桥梁”（词向量、属性描述），类似于人类凭借常识辨认陌生物体。  

下面进入 **细分子主题**，每篇论文均用 **① 任务/应用场景 ② 方法创新 ③ 实验与数据** 三点展开，尽量避免空话。

---

## Ⅱ 多模态感知与自动驾驶

### 共同趋势
1. **跨传感器特征对齐**：在 Bird‑Eye‑View (BEV) 或点云‑图像空间上做特征融合，降低单一传感器（如相机）对深度信息的依赖。  
2. **知识蒸馏 / Teacher‑Student**：利用 LiDAR 生成的高质量几何信息教会纯视觉网络（BEVDistill、DETRDistill）。  
3. **长距离 / 多模态标注**：为高速公路、雨天等弱光场景提供 360° 多传感器同步标注（aiMotive、TrafficCAM）。  
4. **标注成本削减**：通过半监督、自动标注或跨模态适配（You Only Label Once, 3D‑QueryIS）降低人工标注费用。  

### 代表性工作与差异化亮点

| 论文编号 | 任务/场景 | 方法亮点 | 数据/实验 |
|----------|-----------|----------|------------|
| **[1]** | **非住宅建筑 HVAC 行为分析（热成像）** | 构建城市尺度 IR 观测站；波形变换 + 斜率差分提取 AC 运行模式；仅凭热图无需室内传感器。 | 8 套窗口/分体空调夜间热图；与室内温度传感器对比验证；预测准确率 8 pm‑10 am 最高。 |
| **[7]** | **Vehicle‑Pedestrian 近碰撞交互数据集** | 使用 YOLOv5 + 相机标定得到精确轨迹；覆盖 170 起近‑事故案例，填补公共交通交互数据空白。 | 7 个交叉口（Cusco‑Peru）；提供标注代码与数据集 GitHub。 |
| **[16]** | **aiMotive 多模态长距离数据集** | 同步采集 LiDAR、摄像头、雷达 360°；覆盖高速、城镇、雨天、夜晚；提供跨帧统一 ID。 | 176 场景；3D bbox 标注；公开下载。 |
| **[23]** | **ImLiDAR：跨模态动态消息传播网络** | 跨尺度图像‑点云特征动态融合；提出集合式集合预测头，避免手工阈值调节。 | 在 KITTI 与 SUN‑RGBD 上超越 23 余种 SOTA。 |
| **[13]** | **BEVDistill：跨模态 BEV 蒸馏** | 通过 Teacher‑Student 在 BEV 空间传递 LiDAR→图像的几何信息；无需额外推理成本。 | 在 nuScenes 上 NDS=59.4，刷新图像‑only 检测记录。 |
| **[36]** | **单阶段全局关联多摄像头 MOT** | 直接在检测阶段生成全局关联查询，解决 3D 检测不一致导致的碎片化跟踪。 | nuScenes 轨迹任务上领先于先前视觉‑only 方法。 |
| **[45]** | **MOTRv2：使用预训练检测器提升端到端 MOT** | 将检测器生成的 anchor 作为 query，显著提升 MOTR 检测质量；在 DanceTrack 夺冠。 | 1‑stage 端到端，多目标追踪基准表现领先。 |
| **[31]** | **TrafficCAM：交通流像素/实例分割数据集** | 同时提供语义像素标注、实例标注、以及 60 k 未标注帧；支持全监督与半监督学习。 | 8 城印度城市摄像头录制，4 402 帧标注，公开发布。 |
| **[34]** | **Language‑Conditioned 3D Object Grounding** | 设计 spatial‑self‑attention 将 3D 点云的相对距离/方向嵌入 Transformer；teacher‑student 两阶段学习。 | 在 Nr3D / Sr3D / ScanRefer 上显著优于 SOTA。 |
| **[21]** | **ArcAid：利用手绘草图进行文物图像分类** | 半监督框架，使用手绘图作为跨域桥梁；同时学习生成草图，辅助文档化。 | 收集南部黎凡特印章图像数据集并开源。 |
| **[22]** | **EPCS：低质点云曲线骨架提取** | 随机中心平移检测端点 → 分层 OBB 中心点 → 多向量动量驱动定位交叉点。 | 与 SOTA 对比在破碎陶俑点云上表现更稳健。 |
| **[18]** | **DeepPrivacy2：全身匿名化 GAN** | 引入大规模全身人体数据集；采用 style‑based GAN，实现高质量、可编辑的全身匿名化。 | 与仅匿名面孔的前作相比提供更强隐私。 |
| **[57]** | **SAR‑Landslide 预训练+分割** | 先做二分类 “有无滑坡”，再迁移特征至稀疏标注的分割任务；显著降低误报。 | 6 种地区 SAR 数据；AUPRC 提升、误报率下降。 |

---

## Ⅲ 视频基础模型、视觉‑语言 & 大模型迁移

### 共同趋势
1. **统一的 Transformer 框架**：ViT、UniFormer、VideoMAE 等模型在大规模视频上自监督预训练；随后以轻量头部解决下游任务。  
2. **跨模态大模型适配**：基于 CLIP、InternVideo 等预训练模型的 **Adapter**，实现参数高效微调，兼顾多任务共享。  
3. **Prompt / 语言引导**：利用语言描述或文字指令（InstructPix2Pix、CapEnrich、M3I）提升生成或分类的语义细度。  
4. **蒸馏与量化**：CPT‑V、DETRDistill、DiffusionDet 等在保持精度的前提下降低计算、存储成本。  

### 代表性工作

| 论文编号 | 任务/场景 | 方法亮点 | 实验/数据 |
|----------|-----------|----------|-----------|
| **[24]** | **InternVideo‑Ego4D（5 赛道）** | 将开源 **InternVideo**（视频 foundation model）直接迁移至 Ego4D 五大任务（Moment Query, NL Query, Future Hand, State‑Change Obj Detect, Short‑term Interaction Anticipation），仅换简单头部。 | 全部任务显著超 CVPR2022 冠军基准。 |
| **[25]** | **UniFormerV2：ViT + UniFormer** | 将开源预训练 ViT 与 UniFormer 本地/全局关系聚合块相结合；不再需要图像预训练阶段；实现 Kinetics‑400 首次 90% Top‑1。 | 8 大视频基准（Kinetics, Something‑Something, ActivityNet, HACS）均创 SOTA。 |
| **[69]** | **VideoMAE → Ego4d Looking‑at‑Me** | 只用 10 epoch 轻微微调，即可在 Ego4D “看我”子任务上超基线；证明跨视角自监督视频 MAE 的迁移能力。 | 只用原始第三视角视频微调，效果提升明显。 |
| **[50]** | **M3I（All‑in‑one）预训练** | 统一多模态互信息目标，涵盖监督/弱监督/自监督；一次性预训练即兼容分类、检测、分割等任务。 | 1B 参数 backbone，在 ImageNet、COCO、LVIS、ADE20K 上均刷新记录。 |
| **[51]** | **Uni‑Perceiver v2（通用感知模型）** | 统一 Region‑proposal + Language Encoder + Task‑agnostic Decoder；多任务统一最大似然；配合 **unmixed‑sampling** 优化器保证大批量学习稳健。 | 在 10+ 视觉/视觉‑语言基准上兼具 SOTA 与通用性。 |
| **[32]** | **Cross‑Modal Adapter** | 只在预训练 CLIP 基础上插入少量 Adapter 层，实现 encoder‑level 隐式跨模态交互；参数量 < 5% 的全模型微调。 | 在 COCO‑Flickr30K 图文检索、MSR‑VTT、DiDeMo 上超过普通 Adapter。 |
| **[33]** | **CPT‑V：Vision Transformer 量化的对比优化** | 只用 1 000 张标定图像，通过对比 loss 调整 quantization scales；采用块级进化搜索。 | 对 ViT‑Base 3‑bit/4‑bit/8‑bit 权重量化提升 Top‑1 10.30%/0.78%/0.15%。 |
| **[44]** | **DiffusionDet** | 将目标检测视为从噪声框到真实框的扩散过程；支持动态框数、迭代细化。 | 在 COCO→CrowdHuman 零‑shot转移时，+4.8 AP。 |
| **[46]** | **Null‑text Inversion（Stable Diffusion）** | 只逆向 UNCONDITIONAL 文本嵌入（NULL‑text），保持模型权重不变，实现真实图像的高保真编辑。 | 多种真实图像及 Prompt 编辑实验，保真度高。 |
| **[47]** | **Conffusion** | 将预训练 diffusion 模型微调为一次前向即可输出像素置信区间；比多采样方法快 3 orders。 | 在超分辨率、图像修复等任务上提供统计保证。 |
| **[48]** | **CAE v2（CLIP‑targeted MIM）** | 将 CLIP 表征作为掩码‑可见补丁监督；发现对可见块监督更佳；最优 mask‑ratio 与模型大小正相关。 | ViT‑L 在 Image
