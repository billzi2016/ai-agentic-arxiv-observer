# 2025-12-02 · cs.CV · Part 1/1

> 论文数：125 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑02 cs.CV 研究动态报告  
**（共 125 篇论文，按研究主题划分，重点突出了共性、创新点、实验场景与评测结果）**  

---

## 一、热点方向概览

| 方向 | 代表性子主题 | 关键技术 | 典型数据集/评测 | 主要贡献 |
|------|--------------|----------|------------------|----------|
| **1. 远程感知 / SAR & 其他卫星影像** | 油污分割、海面监测、气体检测、异常分割 | 形态学扰动、生成式条件模型、稀疏 MoE、跨域合成标签、天气驱动合成 | Sentinel‑1（地中海、秘鲁海岸），CleanSeaNet，Sentinel‑2，WorldView 系列，Fishyscapes LAF | 提升跨域泛化、实现弱标注或无标注的标签生成、提升少数类 IoU |
| **2. 视频扩散与运动理解** | 目标追踪、动作生成、视频去噪、长时视频推理 | 视频 Diffusion、噪声阶段分离运动、音‑视频共同去噪、时序记忆、层次化采样 | KITTI‑Tracker、DR(データセット), EVA‑V, LoRA‑加速 | 通过扩散的高噪声阶段抽取运动信息，显著提升相似外观对象跟踪、提升长视频推理一致性 |
| **3. 3D 场景重建 / 在线 SLAM** | 在线重建、全局一致性、跨视角对齐、SFM 反馈、4D Gaussian Splatting | Thin‑Plate‑Spline 长时对齐、增量网格质量评估、预测路径规划、极化先验 | nuScenes、Argoverse、HouseLayout3D、PoreTrack3D、Arxiv‑Open‑Dataset | 实现在线重建质量评估、显著降低轨迹误差、支持多层建筑、提升时空一致性 |
| **4. 多模态大模型稀疏化 / MoE** | 统一理解‑生成模型、稀疏激活、Mixture‑of‑Experts 适配 | 训练‑Free 剪枝、宽度/深度裁剪、专家路由、稀疏激活 | LLaVA‑系列、BAGEL、CLIP‑Vision，Mini‑Imagenet | 通过稀疏化保留生成质量、实现 50% 参数激活的同等性能 |
| **5. 域泛化与隐私受限适配** | Style‑Adaptive Prompt、视觉 Prompt、输入层适配 | 风格迁移生成 Prompt、视觉 Prompt 融合、冻结模型细粒度适配 | Cityscapes、SYNTHIA、Mapillary、五大 DG 基准 | 在不改模型权重的前提下，实现与全微调相当或更佳的跨域表现 |
| **6. 医疗图像与 VLM** | 疾病检测、医学 VLM 预训练、因果表示、跨模态辩论 | HSIC‑Disentangle VAE、Momentum 自蒸馏、跨模态多代理辩论 | Chest‑Xray (Kaggle TB)、肺部 CT、PathVQA、Medical VQA | 大幅提升轻量化诊断准确率、实现高效医学 VLM 预训练、显著降低幻觉 |
| **7. 视觉‑语言 Prompt 与解释性** | 多任务解释、视觉增强、解释性 CAM、视觉–语言对齐 | MS‑CAM 多权重自匹配、VACoT 推理时增强、跨模态注意力、结构化 Mask | SAR 目标分类、COCO‑Layout、Document OCR、MMSearch、FVQA | 通过可视化解释提升模型可信度，解决 OCR/文档布局的端到端学习 |
| **8. 基准与评测** | 大规模数据集复现、测试‑时适配、异常检测基准、文档检索 | 统一协议、全流程脚本、跨模态检索+OCR、软硬件闭环评估 | MedSeg‑TTA、RaDelft‑4D Radar、WorldMM、RULER‑Bench、PPTBench | 为各子领域提供统一评估平台，推动可复现研究与跨模态基准升级 |

> **总体趋势**：  
> - **合成‑标注 + 生成式校正** 成为跨域遥感与医学影像的核心手段。  
> - **扩散模型的运动抽取** 与 **稀疏 MoE** 为高效多模态推理提供了新思路。  
> - **在线闭环感知‑规划**（如 TALO、On‑the‑fly SfM）正在向真正的自适应机器人系统迈进。  
> - **隐私/安全受限的输入层适配**（SAGE、Style‑Prompt）凸显了模型部署的实际需求。  
> - **可解释性 & 多模态辩论** 继续强化模型可信度，尤其在医学与安全检测任务中。  

---

## 二、代表性工作与详细解读

### 1. 远程感知与 SAR 图像（论文 1、4、69、60、43、61、70、71、84、85、86 等）

| 编号 | 题目 | 关键创新 | 实验设置 | 结果亮点 |
|------|------|----------|----------|----------|
| **1** | **MORP‑Synth** | 两阶段合成：① 形态学区域扰动（curvature‑guided label 变形）② INADE 条件生成 SAR 纹理 | 迁移地中海到秘鲁 Sentinel‑1（2112 片）<br>7 种分割网络 | mIoU 提升 6%（最低类油污 10.8%） |
| **4** | **MS‑CAM** | 多权重自匹配 CAM（通道 + 元素权重）用于 SAR 目标分类解释 | 自建 SAR 目标分类数据集 | 目标定位更精确，弱监督定位可行 |
| **69** | **AttMetNet** | 将 NDMI 与注意力 U‑Net 融合，注意力强化甲烷特征 | Sentinel‑2 B11/B12 真实甲烷 plume 数据 | 降低误报率，Precision/Recall 均超 90% |
| **60** | **ClimaDrive / ClimaOoD** | 天气‑感知语义‑Guided 图像‑到‑图像异常合成，生成物理真实的 OOD 数据 | 6 场景 + 多种天气（晴/雨/雾） | 训练后 FPR95 从 3.97→3.52，整体 AUROC 提升 |
| **43** | **CoDeGraph**（零样本异常检测） | 图结构过滤一致性异常，提出相似度 Scaling & neighbor‑burnout 现象 | 2D/3D Vision‑Transformer 特征 | 在 3D MRI 上实现零样本异常分割 |
| **61** | **ALDI++**（X‑ray 安全检测） | ViTDet + 自蒸馏+特征对齐，实现跨设备 X‑ray 域适配 | EDS 数据集 | mAP 明显领先 SOTA，类别均提升 |
| **70** | **STANet**（手术烟雾去除） | 双烟雾类型（Diffusion/ Ambient）分支+跨注意力掩码 | 大规模合成手术视频 | 与 SOTA 比提升 4–6 dB PSNR，泛化至下游手术任务 |
| **71** | **LumiX** | 同时生成 5 种 intrinsic map（Albedo、Normal、Depth 等） | Text‑to‑intrinsic 任务 | 结构一致性提升 23%，偏好分数 0.19 vs ‑0.41 |
| **84** | **MRD** | 多分辨率检索 + 开放词检测，解决 HR 图像碎片化 | HR‑Image RAG benchmark | 在多对象理解上实现 SOTA，显著降低上下文 token 量 |
| **85** | **DiverseAR** | 动态 logits 缩放 + 能量路径搜索，提升 Bitwise AR 生成多样性 | 多种高分辨率图像合成基准 | Diversity 量化指标提升 30% 以上 |
| **86** | **EGGS** | 2D/3D Gaussian 交换混合，实现外观‑几何平衡 | Multi‑view NVS benchmark | 渲染质量、几何误差双提升 |

**综合点评**：  
- **合成标签**（MORP‑Synth、ClimaDrive、RaDelft‑重建）与 **条件生成**（INADE、Diffusion）相结合，显著突破了遥感/医学等数据稀缺的瓶颈。  
- **解释性 CAM** 与 **跨模态注意力** 为安全关键领域（手术、医学诊断）提供了可追溯的决策依据。  
- **高分辨率推理**（MRD、EGGS）通过压缩检索与对齐，解决了大幅面图像在 LLM/MLM 中的 token 爆炸问题。

### 2. 视频扩散、运动与长时记忆（论文 2、29、30、31、32、33、38、40、41、42、45、46）

| 编号 | 题目 | 创新点 | 数据/任务 | 关键结果 |
|------|------|--------|-----------|----------|
| **2** | **Video Diffusion for Similar‑Object Tracking** | 观察高噪声阶段分离运动；自监督跟踪器 | OTB‑100、UAV123（相似外观子集） | 相比自监督基线提升 6% mIoU |
| **29** | **AVFullDiT** | 音视频联合降噪，音频作为 privileged 信号 | 大规模音‑视频对齐数据 | 大幅提升大运动对象的生成质量 |
| **30** | **WorldMM** | 多模态记忆（episodic、semantic、visual）动态检索 | 长视频 QA （5 大基准） | avg. +8.4% over SOTA |
| **31** | **TGDD** | 基于训练轨迹的分布匹配，动态对齐 | CIFAR‑10, ImageNet‑R, 高分辨率子集 | 高分辨率基准 +5% 准确率 |
| **32** | **WorldPack** | 压缩记忆 + 轨迹打包，实现长‑时一致性 | Minecraft LoopNav | 推理速度提升 8‑10×，保持空间一致性 |
| **33** | **G‑SHARP** | 基于 GSplat 的可商用实时手术重建 | EndoNeRF benchmark | 实时 (>30fps) 与 SOTA 质量平衡 |
| **45** | **AVGGT** | 两步加速：早期全局层 → Frame attention；后期 K/V 子采样 | 多视角 3D 任务（Vue‑Pose、点云映射） | 2‑10× 推理加速，精度略升 |
| **40** | **GeoDiT** | 首个针对地理场景的 Diffusion‑VLM，平行并行生成 | 地理标注、对象检测、视觉定位 | 多任务大幅领先自回归模型 |
| **41** | **ViT‑SR** | 色彩化预训练 + 残差上采样的两阶段 SR | DIV2K | SSIM 0.712, PSNR 22.9 dB |
| **42** | **SkyMoE** | MoE‑router 为不同 RS 任务与粒度自适应路由 | 21 公共遥感数据集 | 全面 SOTA；路由可解释 |
| **45** | **AVGGT** | （同上） |  |  |
| **46** | **OmniPerson** | 统一身份保持的多模态行人生成（RGB/IR/Video） | 新建 PersonSyn 数据集 | 身份一致性高，显著提升 ReID |
| **48** | **Co‑speech Gesture Generation** | Diffusion 生成手势 + 动作检索图 | 大规模 Music‑in‑the‑Wild | 同步准确率提升 30% |
| **50** | **RULER‑Bench** | 视频生成规则推理基准 | 40 任务 6 类规则 | SOTA 仅 48.87% 规则一致性，显露巨大提升空间 |

**综合点评**：  
- **噪声阶段运动解耦**（2）为相似外观目标跟踪提供了新的自监督信号；**音频作为辅助信号**（29）进一步提升视觉生成的物理一致性。  
- **多模态记忆体系**（30）展示了在长视频 QA 中复用跨模态记忆的有效性，促进了 **记忆驱动的推理**。  
- **压缩记忆 & 加速**（32、45）在保持生成质量的前提下，实现了 **数倍至十倍的推理加速**，对实际部署意义重大。  
- **MoE 与专家路由**（42）在遥感任务上实现了细粒度多任务平衡，为后续 **大模型细分任务** 提供了参考。

### 3. 3D 场景重建、在线 SFM 与几何一致性（论文 3、11、13、25、26、53、57、64、66、71、73、86）

| 编号 | 题目 | 关键技术 | 场景 & 评测 | 主要收获 |
|------|------|-----------|------------|----------|
| **3** | **TALO** | Thin Plate Spline 长时对齐 + point‑agnostic 子图注册 | 多视角驾驶数据集，多个 Backbone（NeRF、Instant‑NGP） | 几何误差下降 30%+，跨帧一致性提升 |
| **11** | **On‑the‑fly Feedback SfM** | 增量稀疏点云 → 在线粗网格 → 质量指示器 + 预测轨迹规划 | 灾害现场 UAV，实时评估 | 重建覆盖提升 15%，返航成本下降 20% |
| **13** | **RaDelft‑4D Radar Re‑label** | 相机‑引导 Radar 语义标签生成（投影 + 聚类） | 4D Radar + LiDAR 基准 | 复
