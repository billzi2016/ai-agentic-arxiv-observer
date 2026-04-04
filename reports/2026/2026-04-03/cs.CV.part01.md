# 2026-04-03 · cs.CV · Part 1/1

> 论文数：100 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑03 计算机视觉（cs.CV）每日研究动态报告  

**文献总量**：100 篇（第 1/1 部分）  
**报告原则**：完全基于论文摘要，未自行推断；专有名词、模型、数据集名称均保持原文英文；尽可能覆盖每篇论文的核心贡献、技术要点、任务场景与实验验证。  

---  

## Ⅰ. 热点方向概览  

| 序号 | 方向 | 代表性关键词（包括模型/数据集） |
|------|------|-----------------------------------|
| 1 | **视觉‑语言大模型（VLM / MLLM）与跨模态推理** | Moondream Segmentation、DocShield、EnsemHalDet、DeCo‑DETR、Token Warping、CrossWeaver、CoMP、Q‑VAD、STE​AR、ViBA、CAND​LE、LumaFlux、LLaBIT、H​OM、M​MTalker 等 |
| 2 | **三维感知与 Gaussian Splatting** | 3D Gaussian Splatting、VBGS‑SLAM、RayMamba、GP‑4DGS、Efficient3D、SparseSplat、SpectralSplat、HiDiGen、UNICA、MM‑GS、MOP / MOMO、NavCrafter、ExploreVLA |
| 3 | **自动驾驶 / 场景理解** | ArticuSurDepth、Smart Transfer、BEVPredFormer、STRNet、Rascene、RayMamba、VBGS‑SLAM、BEVPredFormer、DE‑DETR、E​ff​icient3D、ExploreVLA |
| 4 | **灾害与遥感** | Smart Transfer、Rascene、CMCC‑ReID、PaveBench、CAND​LE、Sea‑Ice ViT、SCC‑Loc、PolyReal、TinySet‑9M、Solar‑VLM / SAR、MMPhysVideo |
| 5 | **医学影像与临床 AI** | 联邦学习自闭症行为识别、XrayClaw、LLaBIT、DocShield（文档取证）、MOMO（火星）、RDFace、PolyReal（实验流程）、MMPhysVideo（物理一致性） |
| 6 | **文档/表格/文字图像安全** | DocShield、Parser‑Oriented Structural Refinement、PaveBench、InstructTable、DocShield、RealText‑V1、PaveBench |
| 7 | **小目标检测 & 点提示** | TinySet‑9M、DECO‑DETR、P2SOD/DEAL、Generalized Small‑Object Detection |
| 8 | **模型压缩与高效推理** | Efficient3D、Q‑VAD、CoMP、Q‑aware Token Pruning、MI‑Pruner、Quant‑aware Vision Token Pruning、Zero‑Shot Quantization、Fact‑Hash、SparseSplat、Token Warping、KiToke |
| 9 | **隐私/安全（对抗、删除）** | A Unified Perspective on Adversarial Membership Manipulation、VLM‑UnBench、Universal Adversarial Patches for IR‑VLMs、Privacy‑First Federated Learning |
| 10 | **生成式 AI 与图像/视频增强** | LumaFlux、HDR Residual Coupler、ExploreVLA、ProVCA、MMPhysVideo、GenSmoke‑GS、Banana100、VOSR、SD‑FSMIS、CAMEO、ExpressEdit、SentiAvatar |
| 11 | **新学习范式 & 自监督** | End‑to‑End Temporal Sentence Grounding、Temporal Prior Tracking (DTPTrack)、Self‑Reflection Prompt / Hierarchical Prompt Framework、DeformPIC、Deformation‑based ICL、Self‑reflection hierarchical prompt、Progressive Video Condensation、Moondream Segmentation (RL‑refinement) |
| 12 | **跨模态数据集与基准** | RefCOCO‑M、RealText‑V1、PaveBench、TinySet‑9M、PolyReal、MOMO‑Bench、Mars Orbital Model Foundation (MOMO)、PaveVQA、PaveBench、PaveBench、VisA、MT‑SQA3D、MRS etc. |

> **核心趋势**：  
> 1️⃣ **视觉‑语言大模型正快速向细粒度、任务‑特化、低资源部署方向演进**（如 Moondream Segmentation、DeCo‑DETR、Token Warping、EnsemHalDet、CoMP 等）。  
> 2️⃣ **Gaussian Splatting 成为 3D 场景建模与实时渲染的统一接口**，并在 **不确定性建模**（VBGS‑SLAM、GP‑4DGS）与 **跨模态融合**（MM‑GS、SpectralSplat）中得到深化。  
> 3️⃣ **跨域、跨模态的统一感知（自动驾驶、遥感、灾害）** 正通过 **多视角/多传感器融合** 与 **自监督/结构约束** 来提升鲁棒性（ArticuSurDepth、Rascene、Smart Transfer、RayMamba）。  
> 4️⃣ **压缩与加速技术进入“协同多模态”阶段**： token 与 weight 同时裁剪、量化感知、协同重要性度量（CoMP、Q‑aware Token Pruning、MI‑Pruner、KiToke）。  
> 5️⃣ **隐私安全与模型可信** 仍是重要议题，出现 **对抗式数据泄漏** 与 **训练‑自由概念忘却** 的系统化基准（Adversarial Membership Manipulation、VLM‑UnBench、IR‑VLM Adversarial Patch）。  
> 6️⃣ **生成式图像/视频技术在 HDR、文档取证、影片剪辑等垂直场景的落地** 越来越依赖 **物理先验** 与 **跨模态对齐**（LumaFlux、DocShield、MMPhysVideo、CAMEO、ExpressEdit）。

下面对每篇论文进行**细分**，按方向分组逐条说明。

---  

## Ⅱ. 细分方向与代表性工作  

### 1️⃣ 视觉‑语言大模型（VLM / MLLM）与跨模态推理  

| # | 论文标题 | 核心贡献 | 方法要点 | 任务/场景 | 实验/数据 |
|---|----------|----------|----------|-----------|-----------|
| 1 | **Moondream Segmentation: From Words to Masks** | 将 Moondream 3 扩展至 **referring image segmentation**；提出 **RL‑stage** 直接优化 mask 质量；发布 **RefCOCO‑M** 边界精准的标注集。 | ① 自动回归解码向量路径 → 逐帧细化 rasterized mask；② 强化学习奖励基于 cIoU；③ 通过 RL‑rollout 生成 coarse‑to‑ground‑truth 目标供细化器使用。 | Referring expression → mask；跨域评估（RefCOCO、LVIS）。 | cIoU 80.2 % (RefCOCO‑val) / mIoU 62.6 % (LVIS‑val)。 |
| 9 | **DocShield: Towards AI Document Safety via Evidence‑Grounded Agentic Reasoning** | 首个 **visual‑logical co‑reasoning** 框架用于 **文本中心伪造检测**；提出 **Cross‑Cues‑aware Chain of Thought (CCT)** 与 **Weighted Multi‑Task Reward**（GRPO）进行统一优化。 | - 多模态推理：视觉异常 ↔ 文本语义交叉校验；- 通过 **agentic** 循环实现自我纠错；- 构建 **RealText‑V1** 多语言文档伪造数据集（像素级 mask + 文本解释）。 | 文档伪造检测、定位、解释；跨语言（多语言）场景。 | 在 T‑IC13 上 macro‑F1 ↑ 41.4 %（相对），在 T‑SROIE 上亦显著提升，超 GPT‑4o 23.4 % 的增益。 |
| 17 | **DeCo‑DETR: Decoupled Cognition DETR for efficient Open‑Vocabulary Object Detection** | 打破 **open‑vocabulary detection** 中的 **文本编码闭环**；构建 **层次语义原型空间**（LVLM 生成的 region‑level 描述）并以 **CLIP** 对齐，实现 **推理时无在线文本编码**。 | - 训练阶段：从预训练 LVLM 获取 region 文本描述 → 形成原型库；- 推理阶段：仅用 **原型向量** 进行分类；- **语义‑定位解耦** 的双流训练。 | OVOD（zero‑shot 检测） | 在主流 OVOD 基准（e.g., LVIS‑Open, COCO‑O）取得与全模型相当的 zero‑shot 精度，且推理效率提升 2‑3×。 |
| 21 | **EnsemHalDet: Robust VLM Hallucination Detection via Ensemble of Internal State Detectors** | 首次使用 **多内部表征**（attention、hidden state）做 **集成式 hallucination 检测**，显著提升 VLM 在 VQA/视觉问答中的可信度。 | - 为每类内部表征训练独立 detector；- 通过 **ensemble learning** 融合输出；- 大幅提升 AUC。 | VLM Hallucination Detection (VQA) | 在多模型、多数据集上 AUC 均领先单一检测器 1.5‑2.0%（相对）。 |
| 37 | **Token Warping Helps MLLMs Look from Nearby Viewpoints** | 探索 **token‑level几何扭曲** 在 MLLM 中提升视角迁移鲁棒性；提出 **backward token warping** 机制。 | - 在 ViT‑based MLLM 中，对目标视角构建稠密网格；- 采用 **backward查找** 把源 token 拉回目标视角；- 与像素级扭曲相比更稳健。 | 视角迁移推理（ViewBench） | 在 ViewBench 上显著超越 pixel‑wise warp、微调 MLLM、生成式 warp，错误率下降 30%+。 |
| 55 | **Collaborative Multi‑Mode Pruning for Vision‑Language Models** | 首次 **参数 + token** 双模裁剪的协同框架 **CoMP**，通过 **Collaborative Importance Metric (CIM)** 捕捉参数‑token 交互影响，实现高比例裁剪仍保持性能。 | - 交叉重要性度量：token 重要性影响参数重要性，反之亦然；- 多阶段 pruning：在每阶段动态选择更“成本‑效益”模式；- 融入历史成本与随机探索防止局部最优。 | VLM 推理加速（多任务） | 在 LLaVA、MiniGPT‑4 等基准上，12.5% token 与 30% 参数裁剪后仍比单纯裁剪高 2.2% 准确率。 |
| 57 | **Exploring Motion‑Language Alignment for Text‑driven Motion Generation** | 揭示 **attention sink** 现象并提出 **SinkRatio** 指标，针对 **文本→动作生成** 通过 **Alignment‑aware Masking** 与 **Control** 纠正注意力偏移。 | - 通过局部 mask 抑制对首 token 的过度关注；- 加入对齐约束提升文本-动作对应度。 | 文本驱动动画生成 | 在 HumanML3D 等数据集上显著提升 FID 与动作一致性指标。 |
| 62 | **GenSmoke‑GS: A Multi‑Stage Method for Novel View Synthesis from Smoke‑Degraded Images Using a Generative Model** | 针对 **烟雾降质** 的多视图新视图合成，构建 **恢复‑去雾‑MLLM‑增强‑3DGS‑MCMC** 五阶段流水线，兼顾视觉一致性与几何约束。 | - 先做图像恢复 + 去雾；- MLLM 进行细粒度语义提升；- 采用 3DGS‑MCMC 完成多视图优化；- 多次运行取平均提升鲁棒。 | 烟雾‑受损图像的 3D 重建 | 参加 NTIRE 2026 3DRR Challenge，排名 1/14，显著领先基线。 |
| 64 | **STEAR: Layer‑Aware Spatiotemporal Evidence Intervention for Hallucination Mitigation in Video‑LLMs** | 对 **Video‑LLM** 中 **时空幻觉** 进行 **层级证据干预**：在中层引入视觉证据、在后层利用对抗性 patch 进行“反事实”校正。 | - 自动定位高风险解码步骤；- 中层注入 token‑conditioned 视觉证据；- 后层生成时间‑扰动 patch 进行自洽校验；- 单次编码即完成。 | 视频‑LLM 生成（文本‑视频） | 在 5+ Video‑LLM 基准上 hallucination 减少 15‑22%，faithfulness 显著提升。 |
| 71 | **Revealing Physical‑World Semantic Vulnerabilities: Universal Adversarial Patches for Infrared Vision‑Language Models** | 首个针对 **IR‑VLM** 的 **物理‑可部署对抗补丁**（UCGP），通过 **Curved‑Grid Mesh** 参数化与 **Meta‑DE + EOT‑TPS** 生成稳健跨模态攻击。 | - 目标破坏 **跨模态语义对齐** 而非单纯标签；- 兼顾 **低频、可部署**；- 多模型、跨数据集、真实物理实验验证。 | 红外‑VLM 安全评估 | 对 4 种 IR‑VLM 均能显著降低检索/分类准确率，物理贴片在真实摄像头测试中仍保持约 30% 攻击成功率。 |
| 73 | **SCC‑Loc: A Unified Semantic‑Cascade‑Consensus Framework for UAV Thermal Geo‑Localization** | 为 **UAV 热成像** 提供 **跨模态（热‑可见‑卫星）定位** 框架，利用 **DINOv2** 统一特征、**SGVA**、**C‑SATSF**、**CD‑RAPS** 四大模块实现 9.37 m 均误差（5 m 以内 7.6×提升）。 | - 语义引导视口对齐；- 级联空间‑纹理过滤；- 细粒度共识姿态优化；- 构建 **Thermal‑UAV** 大规模热‑到‑卫星数据集。 | 热成像‑GNSS‑失效定位 | 在 11,890 条热查询上显著领先所有基线；代码+数据已公开。 |
| 78 | **The Eleventh NTIRE 2026 Efficient Super‑Resolution Challenge Report** | 汇总 **超分辨率** 赛道 15 支参赛队的 **效率‑质量权衡** 方案：轻量化网络、参数/算力压缩、PSNR≈27 dB。 | - 各队在 **DIV2K_LSDIR** 数据集上对 **runtime、参数、FLOPs** 进行严格约束；- 提供
