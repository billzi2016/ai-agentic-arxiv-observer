# 2025-09-26 · cs.CV · Part 1/1

> 论文数：136 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑26 cs.CV 日度研究动态报告**  
（共 136 篇论文，约 13 KB 文本，全部依据摘要撰写，未进行任何捏造）

---

## Ⅰ 热点方向总览

| 序号 | 方向 | 关键子主题 | 代表性论文（标题） |
|------|------|------------|--------------------|
| 1 | **视频与时空建模** | 多目标跟踪、视频去雨、视频生成与轨迹控制、长时序世界模型、音视频同步、视觉字幕/语音交互 | ① *Motion‑Aware Transformer for Multi‑Object Tracking* ② *DeLiVR* ③ *UniVid* ④ *DiTraj* ⑤ *LongScape* ⑥ *MoWM* ⑦ *Syncphony* |
| 2 | **大模型 / 基础模型迁移** | SAR 上的自监督大模型、视觉语言模型在遥感/医学/情感等任务的适配、跨模态检索、提示学习 | ③ *On the Status of Foundation Models for SAR Imagery* ④ *UISim* ⑧ *UniVid* ⑨ *CubistMerge* ⑮ *MoWM* ⑯ *DiTraj* ①⁰ *Training‑Free Multimodal Deepfake Detection* |
| 3 | **多模态理解与推理** | 组情绪识别、视觉‑语言检索、空间‑关系推理、链式思考、自动化 UI/交互、视觉‑语言prompt‑鲁棒性 | ⑥ *Incorporating Scene Context and Semantic Labels for Enhanced Group‑level Emotion Recognition* ①⁴ *Spatial Reasoning in Foundation Models* ⑨⁹ *PANICL* ¹⁰⁰ *MIRG‑RL* ¹¹⁰ *Meta‑CoT* ¹¹⁴ *RefAM* |
| 4 | **医学/遥感专用视觉系统** | SAR/医学分割、解剖结构理解、医学 VLM 偏差、低资源分割、深度伪造检测 | ③、⑦、⑧、⑬、⑭、⑮、⑱ *Benchmarking and Mitigating Sycophancy in Medical Vision Language Models*、⑲ *RAU*、⑳ *FreqDebias* |
| 5 | **生成模型与编辑** | 文本‑拖拽图像编辑、视觉配音、3D 场景生成、视频编辑、Diffusion 采样加速、概念擦除 | ②⁶ *TDEdit* ②⁷ *Drag4D* ①⁸ *StableDub* ①⁰⁶ *FlashEdit* ①⁰⁹ *HiGS* ①⁰⁴ *Scale‑Wise VAR is Secretly Discrete Diffusion* |
| 6 | **轻量/高效网络** | 轻量血管分割、超级分辨率手部、轻量目标检测、动态图像导航、低比特量化 | ⑤ *LFA‑Net* ④⁸ *EfficientDepth* ②⁷ *HierLight‑YOLO* ③³ *DynaNav* ¹⁰⁰⁰ *γ‑Quant* |
| 7 | **3D 与高维几何表示** | 3D Gaussian Splatting、点云补全/分类、网格重建、材质生成、部分分割、3D 任务的结构约束 | ⑬ *HDR‑4DGS* ⑰ *SRHand* ⑱ *PartSAM* ⑲ *ExtrinSplat* ⑳⁰ *GS‑2M* |
| 8 **评测/基准与安全** | 多模态大模型安全、幻觉/欺骗检测、对齐偏差、多模态对抗、流程缺陷定位、开放评测 | ¹⁰⁰⁰⁰ *FailureAtlas* ¹⁰¹⁰⁰ *Exposing Hallucinations To Suppress Them* ¹⁰²⁰ *SemanticControl* ¹¹³ *Deepfakes: we need to re‑think the concept of “real” images* ¹¹⁴ *UrbanFeel* |
| 9 | **跨媒体交叉** | 音频‑视觉分离、声‑画跨模态检索、语音‑视觉交互、视觉‑语言协同推理 | ¹⁰⁸ *DAVIS* ¹⁰⁹ *WAVE* ¹¹⁰ *GLARIFY* ¹¹¹ *Beyond the Vision Encoder* |
| 10 | **强化学习 / 任务‑导向** | RL‑强化的 VLM、RL‑驱动的图片/视频编辑、RL‑优化的检索、RL‑调度的地图构建 | ¹⁰⁸⁴ *GASP‑ICL* ¹⁰⁹⁸ *MIRG‑RL* ¹¹⁰⁰⁰ *SPARK* ¹¹⁰⁴ *MesaTask* |

> **趋势解读**  
> 1. **端到端时序 Transformer** 已从“检测‑追踪耦合”向“显式运动预估”演进（MATR、DiTraj、LongScape）。  
> 2. **Foundation‑Model‑驱动的跨域适配** 成为常态：自监督微调（SAR、6D姿态）、轻量提示（UISim、PANICL、RefAM）、多模态融合（UniVid、WAVE）。  
> 3. **安全/可信度评估** 正在系统化：从 **FailureAtlas** 主动发现 T2I 失误，到 **GASP‑ICL**、**Exposing Hallucinations** 等无训练代价的检测框架。  
> 4. **3D Gaussian Splatting** 正快速走向 **语义、材质、交互**（HDR‑4DGS、ExtrinSplat、MGM），极大压缩了视觉传输成本。  
> 5. **轻量化与边缘部署** 仍是热点：LFA‑Net、HierLight‑YOLO、γ‑Quant、EfficientDepth 等在 1 M 参数以下实现可竞争精度。  
> 6. **强化学习在 VLM 上的闭环**（SPARK、CoFFT、GRPO‑type）体现出模型自我评估、奖励生成的趋势，尤其在 **图像编辑** 与 **问答检索** 中表现突出。

---

## Ⅱ 代表性工作深度剖析（按方向分组）

### 1. 视频 & 时空建模

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|------|----------|----------|--------------|
| **[1]** | *Motion‑Aware Transformer for Multi‑Object Tracking* | 将目标运动显式预测作为查询更新，显著降低 Tracking‑Query 冲突；整体 HOTA 提升 9 +点 | 在 DETR‑style Transformer Decoder 前置 **Motion‑Aware** 预测层；无需外部数据 | DanceTrack / SportsMOT / BDD100k |
| **[2]** | *DeLiVR* | 将 **Lie‑group** 微分偏置注入注意力，实现高效视频去雨、跨帧对齐 | 两段偏置：旋转‑受限 Lie‑相对偏置 + 差分组位移；兼顾空间‑时间衰减 | 多公开视频去雨基准 |
| **[8]** | *UniVid* | 使用 **预训练视频扩散 Transformer** 统一图像/视频任务，无任务特定微调 | “视觉句子”语义化任务描述；交叉模态（图+视频）推理；可逆顺序切换 | 多任务评估（理解/生成） |
| **[16]** | *DiTraj* | **Training‑Free** 轨迹控制：只改前景 token 的 3D‑RoPE，保持跨帧一致 | 前景‑背景分离 → LLM 生成前后描述；STD‑RoPE 只调位置信息 | Text‑to‑Video 轨迹生成 |
| **[14]** | *LongScape* | 将 **Diffusion‑+‑Autoregressive** 混合，用 **可变长 Chunk**+ **CMoE** 生成长时序操作视频 | 动作‑引导的语义分块 + Context‑aware Mixture‑of‑Experts | 机器人操作长序列生成 |
| **[15]** | *MoWM* | **Mixture‑of‑World‑Models** 融合 latent motion‑aware 与 pixel‑space 表征，提高机器人规划精度 | 对两类特征分别加权，强化动作相关细节 | CALVIN & 实体机器人实验 |
| **[24]** | *Syncphony* | 音频驱动的视频同步生成，加入 **Motion‑aware Loss** 与 **Audio Sync Guidance** | 利用视觉‑对齐的离线模型提供音频线索 | AVSync15 / The Greatest Hits |
| **[18]** | *HDR‑4DGS* | **Gaussian Splatting** + 动态 tone‑mapping，统一 LDR→HDR 同时保持时序一致性 | 动态 tone‑mapping 按帧自适应 | HDR‑Dynamic Novel View Synthesis |
| **[28]** | *IF‑V2V* | **Inversion‑Free** 适配 Flow‑Matching I2V 模型，用 **向量场校正** + **结构‑运动保留** 初始化 | 解决 I2V 编辑的逆向成本 | 多视频编辑基准 |
| **[30]** | *Spatial Reasoning in Foundation Models* | 通过 **Synthetic Spatial Benchmark** 评估模型的对象‑相对位置推理能力 | 对比检测模型、VLM 细粒度空间理解 | 合成三任务（定位/推理/检索） |
| **[31]** | *PANICL* | 多‑示例 **Patch‑based k‑Nearest** In‑Context Learning 缓解单示例偏置 | 评分平滑 + 多示例融合 | 多任务 (分割/检测/上色/关键点) |
| **[48]** | *FailureAtlas* | 主动搜索 **最小失败概念**，大规模定位 T2I 模型失效切片 | 高效搜索 + 数据稀缺关联分析 | Stable Diffusion 系列 |
| **[73]** | *HiGS* | **History‑guided Sampling**：结合过去预测的动量加速 Diffusion 采样 | 只加微小计算，无需再训练 | ImageNet 256 FID 1.61（30 步） |
| **[76]** | *RAPID³* | 对 **DiT** 采用三层 **强化加速策略**（跳帧、缓存、稀疏注意）并在线 GRPO 训练 | 近 3×采样加速，保质量 | Stable Diffusion‑3、FLUX |
| **[104]** | *LongLive* | 采用 **KV‑re‑cache** + **short‑window attention sink** 实时交互式长视频生成（分钟级） | 1.3 B 参数，20.7 FPS（H100） | VBench、长视频基准 |

> **技术走向**：从“端到端空间‑时间注意力”到“运动‐先验 + 稀疏/历史技巧”，降低算力需求的同时提升时序一致性；大模型的 **跨模态/跨任务统一**（UniVid、WAVE）正成为新范式。

### 2. 基础模型迁移与自监督微调

| 编号 | 论文 | 迁移焦点 | 方法概述 | 关键实验 |
|------|------|----------|----------|----------|
| **[3]** | *On the Status of Foundation Models for SAR Imagery* | 将 **DINOv2 / DINOv3 / PE‑Core** 微调至 SAR，克服语义‑几何差距 | 自监督微调 → AFRL‑DINOv2，刷新 SAR‑ATR‑X | SAR‑ATR‑X 上显著领先 |
| **[4]** | *UISim* | **图像‑UI** 模拟，从截图到动态 UI 合成的两阶段预测 | Layout 预测 + 视觉一致图像合成 | 超越端到端 UI 生成基线 |
| **[9]** | *CubistMerge* | 兼容 **空间‑aware ViT**（SAM‑H、DeiT‑B）进行 **Token Merging** | 2D 结构化合并 + Max‑Magnitude per Dimension 表征 | 1.25× 加速 SAM‑H (mIOU ↓0.7%) |
| **[10]** | *Training‑Free Multimodal Deepfake Detection via Graph Reasoning* | **LVLM** 暴露跨模态伪造线索，**图结构** 采样提升检测 | GSTAS‑Scorer + Guided Adaptive Scorer (GASP‑ICL) | 四种伪造类型均超基线 |
| **[11]** | *Prompt‑guided Disentangled Representation for Action Recognition* | 使用 **Dynamic Prompt** 诱导 **Scene Graph** 解耦多动作特征 | DPM → GPNN，视频‑自适应权重聚合 | 超越 SOTA 行动识别 |
| **[13]** | *MIRG‑RL* | **Multi‑Image Reasoning & Grounding** 的 RL 框架 | 两阶段（监督 + 图像‑aware RL） + 轨迹构造 | 交叉图像任务 64.82%（+1%） |
| **[17]** | *Comprehensive Evaluation of Transformer‑Based QA & RAG* | 检视 **Hybrid Retrieval** 在 Multi‑hop QA 中的效能 | 结合 dense + lexical + re‑ranking + EfficientRAG | HotpotQA 上 EM +50%  |
| **[20]** | *Deepfakes: we need to re‑think the concept of “real” images* | 论证 **Real Image** 定义演化，呼吁新数据集 | 观察手机 ISP 与生成模型相似性 | 仅是立场论文，未提供实验 |
| **[21]** | *Aes‑R1* | **美学推理** 通过 **RAPO** 同时优化绝对分数与相对排序 | 构建链‑思考数据 AesCoT + RL | PLCC↑47.9% / SRCC↑34.8% |
| **[37]** | *PartSAM* | 直接在 **3D** 数据上训练 **Prompt‑able** 部件
