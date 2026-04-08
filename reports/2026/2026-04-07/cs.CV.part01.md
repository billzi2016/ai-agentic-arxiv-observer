# 2026-04-07 · cs.CV · Part 1/1

> 论文数：116 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑07 cs.CV 每日研究动态报告  

**来源**：arXiv cs.CV 第 1 部分（共 116 篇）  

**本文框架**  
1. 热点方向概览  
2. 代表性工作（按主题归类，列出每篇论文的核心贡献、技术要点、实验场景与主要结果）  
3. 新颖方法与技术趋势  
4. 未来值得关注的研究热点  

> 注：所有专有名词、模型/数据集名称均保持原英文拼写，不作翻译。报告完全基于摘要内容，未做任何推断或添写。  

---

## 1️⃣ 热点方向概览  

| 方向 | 关键主题 | 代表性论文（序号） |
|------|----------|-------------------|
| **多模态检索‑生成（MM‑RAG）** | 查询‐侧视觉裁剪、统一检索‑生成框架、检索增强的 RAG | 1, 69, 9, 45, 70 |
| **3D 重建 & Gaussian Splatting (3DGS)** | 烟雾/光照扰动下的几何‑先恢复、几何‑先的压缩与量化、深度先验、跨场景一致性 | 4,5,10,14,53,55,57,77 |
| **Vision‑Language‑Action (VLA) 加速 & 低延迟** | 信息熵驱动的注意力裁剪、单步流‑匹配、训练‑自由量化 | 6,49,54,56 |
| **多智能体协作感知** | 无监督多智能体/单体感知、分支路由的天气适应、风险‑优先博弈 | 7,15,22,36,64 |
| **隐私与身份泄漏** | 冻结视觉嵌入的身份泄漏评估、线性子空间消除 | 3 |
| **医学影像分割 & 跨域鲁棒** | 半监督 OCT 分割、域移位下的分割鲁棒、几何‑语义图推理、结构化多尺度特征、跨模态配准 | 12,16,28,40,51,53 |
| **细粒度/小目标检测** | 红外小目标、弱信号地表缺陷、雷达增益图稀疏重建、夜间去雾、光谱细粒度分割 | 9,25,27,26,59 |
| **局部特征学习** | 多线索（语义+几何）特征、关键点稳健性 | 8 |
| **实例级组合检索** | 对象锚定的组合图像检索、过拟合的 CIR fine‑tuning、单点监督的 IR 小目标检测 | 13,35,9 |
| **视觉语言模型在特定场景的适配** | UAV 高空视觉、几何先验的多模态 LLM、中心偏置分析、跨模态对抗、视觉解释 | 11,52,84,27,96 |
| **生成模型的跨分辨率、控制与安全** | 跨分辨率 Diffusion、控制条件的 $x_0$‑监督、文本‑驱动的烟雾/光线恢复、AI‑媒体对抗 | 29,62,71,76,114 |
| **大模型压缩 & 训练‑自由量化** | 3DGS/NeRF 参数无感量化、轻量化 token 选择、无需微调的量化 | 10,38,54,92 |
| **多模态变换与跨域知识迁移** | 跨模态异常检测、光谱‑时序融合、语言‑指导的光谱检测、医学跨任务对比学习 | 44,59,33,48 |
| **应用层面** | 车辆‑与车牌联合识别、牙齿‑照片比对、脚本阅读眼动数据、音乐 OCR、光谱地质建模、光学音乐识别、AI‑生成音乐、Foley 生成等 | 2,73,23,115,110,111,58,68,109 |

---

## 2️⃣ 代表性工作（按主题归类）

### 2.1 多模态检索‑生成（MM‑RAG）  

| # | 论文标题 | 核心贡献 | 方法亮点 | 任务/场景 | 实验/结果 |
|---|----------|----------|----------|-----------|-----------|
| 1 | **Region‑R1: Reinforcing Query‑Side Region Cropping for Multi‑Modal Re‑Ranking** | 首次将 **查询端图像裁剪** 视为 re‑ranking 中的决策过程。 | 提出 **Region‑aware Group Relative Policy Optimization (r‑GRPO)**，学习在全图与裁剪区域之间切换的策略。 | MM‑RAG 中的 **image‑question** 检索，基准 **E‑VQA**、**InfoSeek**。 | 条件 Recall@1 提升 **最高 20 %**，实现 SOTA。 |
| 69 | **WikiSeeker: Rethinking the Role of Vision‑Language Models in Knowledge‑Based VQA** | 将 VLM 细分为 **Refiner**（重写文本查询）和 **Inspector**（检验检索质量），实现 **多模态检索‑增强 RAG**。 | 多模态检索器 + VLM 双代理框架 **WikiSeeker‑Bagel**。 | 知识型 VQA 数据集：**EVQA、InfoSeek、M2KR**。 | VQA‑1F F1 ↑ 0.394→0.711，VQA‑2F F1 ↑ 0.427→0.822，生成指标 **Seg‑mIoU 0.143、KID 0.048**。 |
| 9 | **SPIRE: Single‑Point Supervision guided Infrared Probabilistic Response Encoding** | 将 **红外小目标检测** 重新定义为 **单点回归** 任务，提出 **HRPE + PRPS** 端到端 **encoder‑only** 框架。 | 只保留高分辨率特征、无 decoder 重建；利用 **概率响应图** 对单点标注进行放大。 | 红外小目标基准 **SIRST‑UAVB、SIRST4**。 | 与像素‑级 encoder‑decoder 相比 **误报率显著下降、计算成本降低 3‑5×**。 |
| 45 | **VideoStir: Understanding Long Videos via Spatio‑Temporally Structured and Intent‑Aware RAG** | 把长视频组织为 **clip‑级时空图**，并用 **多跳检索 + 意图匹配** 取代平铺分段。 | 搭建 **IR‑600K** 用于 **意图‑相关评分** 的训练；结构化图‑检索保留长程依赖。 | 长时视频问答/生成。 | 在未使用外部信息的前提下，与 SOTA 基准持平，显示结构化 RAG 的潜力。 |
| 70 | **Learn to Rank: Visual Attribution by Learning Importance Ranking** | 直接在 **删除/插入** 指标上进行 **Permutation Learning**，用 **Gumbel‑Sinkhorn** 近似排序，实现解释器的 **端到端训练**。 | 采用 **可微排序**，对视觉模型（尤其 ViT）进行 **像素级归因**；支持少步梯度细化。 | 视觉解释（多模型评测）。 | 在多项基准上显著提升归因质量，尤其在 transformer 上得到更细腻的边界。 |
| 6 | **VLA‑InfoEntropy: Training‑Free Vision‑Attention Information Entropy for VLA Inference Acceleration** | 用 **图像熵 + 注意力熵** 在运行时决定 **全局→局部** 注意力转移，实现 **推理加速且保持关键信息**。 | 基于 **视觉熵** 判断纹理丰富区，**注意力熵** 定位语义重要 token；结合时间步信息做动态切换。 | Vision‑Language‑Action 模型（跨模态决策） | 实验显示 **参数降低、速度提升**，且 **精度不降**。 |

> **趋势**：从全局特征向**查询‑侧自适应裁剪**、**单点/单点监督**和**信息熵驱动的注意力稀疏**转变；检索与生成的边界日益模糊，统一框架（如 WikiSeeker‑Bagel、VideoStir）成为新热点。

---

### 2.2 3D 重建 & Gaussian Splatting (3DGS)

| # | 标题 | 核心贡献 | 方法亮点 | 场景 | 关键结果 |
|---|------|----------|----------|------|----------|
| 4 | **SmokeGS‑R: Physics‑Guided Pseudo‑Clean 3DGS for Real‑World Multi‑View Smoke Restoration** | **几何‑先** 重建 + **后期渲染调和**，专为 **烟雾场景** 设计。 | 伪干净监督（暗通道 + 引导滤波）→训练干净 3DGS → **几何均值** 融合 + **LAB‑Reinhard** 颜色转移。 | NTIRE 2026 3D Restoration Challenge | PSNR 15.217 / SSIM 0.666；在 RealX3D 上 **+3.68 dB** PSNR 超出基线。 |
| 5 | **Indoor Asset Detection in Large Scale 360° Drone‑Captured Imagery via 3DGS** | **3D object codebook** 联合 **mask 语义 + 高斯原语空间**，实现跨视图 **资产检测 & 分割**。 | 2D 检测 + 空间约束的 mask 合并 → 3D 实例；显著提升 **F1 +65 %、mAP +11 %**。 | 大型室内 360° 场景（无人机） | 实验在两个大型室内场景上验证。 |
| 10 | **3DTurboQuant: Training‑Free Near‑Optimal Quantization for 3D Reconstruction Models** | **随机旋转 + Beta 分布** 把 3DGS/NeRF 参数映射到已知分布，实现 **数据无依赖的 Lloyd‑Max 量化**。 | ① 维度‑依赖量化判定 ② 归一化‑误差‑PSNR 关系 ③ 对 2D 哈希网格的 **分组量化** ④ **可组合剪枝‑量化** 流水线。 | NeRF‑Synthetic、DUSt3R | 3DGS 压缩 **3.5×**，PSNR 损失 **0.02 dB**；DUSt3R KV 缓存 **7.9×**，点云保真 **39.7 dB**。 |
| 14 | **LSGS‑Loc: Towards Robust 3DGS‑Based Visual Localization for Large‑Scale UAV Scenarios** | **尺度感知位姿初始化** + **Laplacian 可靠性遮罩**，提升 **大规模 UAV 场景** 的 3DGS 定位鲁棒性。 | 相对位姿 + 3DGS 规模约束；渲染失真遮罩引导 **光度优化**。 | 大尺度 UAV 图像查询 | 在 UAV 基准上 **显著超越现有** 3DGS‑定位方法。 |
| 53 | **In Depth We Trust: Reliable Monocular Depth Supervision for Gaussian Splatting** | 将 **单目深度估计** 与 3DGS 融合，提出 **选择性单目深度正则化**，抑制深度噪声传播。 | 通过 **尺度‑模糊对齐** 与 **弱对齐深度变化** 学习；只在几何不确定区域使用深度。 | 多数据集（包括稀疏视角） | 在多套 GS 变体上均提升几何准确性，渲染质量提升 **0.02‑0.05 dB** PSNR。 |
| 55 | **GaussianGrow: Geometry‑aware Gaussian Growing from 3D Point Clouds with Text Guidance** | **从稀疏点云文本引导“增长”** 生成完整 3DGS；利用 **多视图 Diffusion** 合成外观并迭代 **相机位姿探测**。 | 文本‑驱动的 **多视图扩散** → 视觉先验；**未观测区域** 通过 **2D Diffusion** 填补。 | 合成与真实扫描点云 | 在合成与真实点云上实现 **可编辑、语义一致** 的 3DGS。 |
| 77 | **ADM‑GS: Appearance Decomposition Gaussian Splatting for Multi‑Traversal Reconstruction** | 对 **多遍历** 场景的外观进行 **材料‑光照分解**，实现跨遍历的一致渲染。 | **神经光场** + **频率分离混合编码**，捕获 **低频漫反射** 与 **高频镜面**；基于 **表面法线 + 反射向量**。 | Argoverse 2、Waymo Open 大规模道路数据 | PSNR **+0.98 dB**，显著降低遍历间的外观漂移。 |
| 57 | **Single‑Stage Signal Attenuation Diffusion Model for
