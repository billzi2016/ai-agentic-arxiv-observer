# 2024-09-16 · cs.CV · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑09‑16 计算机视觉（cs.CV）日度研究动态报告**  
（共计 63 篇论文，来源于 arXiv）

---

## 一、热点方向概览

| 方向 | 关联论文（序号） | 主要技术趋势 |
|------|-------------------|--------------|
| **① 参数高效适配 / 轻量化部署** | 1、2、14、23、26、59、54 | LoRA、量化、训练‑自由剪枝、检索增强、跨模态 token 稀疏化，旨在把大模型搬到资源受限平台（卫星、边缘设备、车载） |
| **② 大模型在遥感/地理信息系统（GIS）中的应用** | 1、5、9、21、29、30、60 | 全景（全景图）合成、全局向量化 HD‑Map、变化检测、轻量语义分割、人工标注行为分析 |
| **③ 医疗影像智能化** | 4、11、18、31、32、35、36、39、40、44 | 基于 CT/ PET 的 CAC 自动化、跨模态融合、合成数据、解剖位置嵌入、解释性与对抗鲁棒性 |
| **④ 3D 场景 / 形状重建（NeRF、Gaussian Splatting、Diffusion）** | 8、17、22、34、45、57 | 3D‑Gaussian Splatting、动态物体外观建模、条件 Diffusion、实时可重光、像素级深度感知 |
| **⑤ 自动驾驶感知与映射** | 9、14、26、27、28、53、59、62、61 | 向量化 HD‑Map、统一多任务编码器、鲁棒 BEV、LiDAR‑视觉重定位、场景图生成、状态空间模型、3D 运动感知 |
| **⑥ 视觉‑语言 / Diffusion 大模型** | 7、13、41、48、50、52、55 | Cross‑attention 调制、超越感知距离的 OOD 检测、SSM‑Style‑Transfer、对象状态推理、早期幻觉检测、LLM‑驱动的文本‑图像生成 |
| **⑦ 手势 / 动作与运动捕捉** | 2、20、38、45、61 | 超声前臂手势、 Marker‑less 运动捕捉、 2D/3D 姿态表示差异、Skeleton Diffusion、跨帧运动一致性 |
| **⑧ 对抗/鲁棒性研究** | 3、10、13、40、58 | OOD 行为检测、实物对抗贴片、基于不确定性的时空图、反事实对比学习、对遮挡的系统评估 |
| **⑨ 生成式模型在特定工业任务中的落地** | 24、44、56、63 | 时尚属性编辑、昆虫害虫分类、缺失姿势补全、统一多模态生成 |

> **总体趋势**：在**大模型**（Foundation Model、Diffusion、LLM）向**资源受限场景**（边缘、嵌入式、车载）迁移的需求持续升温；**跨模态融合**（图像+深度+语义、CT+PET、RGB+Event）成为提升鲁棒性和解释性的关键；**自监督 / 对比学习** 仍是提升少样本、跨域能力的主流手段；**可解释性 / 监控效率**（如 HD‑Map 解释、模型可解释性、标注行为研究）在实际部署中被越来越多关注。

---

## 二、代表性工作详解（按方向分组）

### 1️⃣ 参数高效适配 & 轻量化部署  

| 论文 | 任务 | 方法核心 | 数据集 / 实验亮点 |
|------|------|----------|-------------------|
| **[1] Rapid Adaptation of Earth Observation Foundation Models for Segmentation** | 洪水分割（EO） | **Low‑Rank Adaptation (LoRA)** 对大型 EO 基础模型进行参数‑高效微调；对比冻结编码器、全量微调的 FLOPs 与显存；加入 OOD 测试 (地理转移) | 使用自建洪水事件数据集；F1 提升 6.66，IoU 提升 0.11；在单卡 GPU 上 LoRA 明显可行，而全微调不可行 |
| **[14] Human Insights Driven Latent Space for Different Driving Perspectives** | 多任务感知（深度、姿态、光流、语义分割等） | **统一编码器 + 多尺度特征网络 + 知识蒸馏**；任务间共享稠密潜在空间 | 在 Argoverse2 / nuScenes 上评估；冻结编码器在转向估计上超越微调模型；多任务表现均衡 |
| **[23] Fit and Prune: Fast and Training‑free Visual Token Pruning for Multi‑modal Large Language Models** | MLLM 视觉 token 冗余 | **FitPrune**：基于少量推理 batch 的注意力统计，求解最小 KL 散度的 token 子集；训练‑免费，5 分钟得到剪枝配方 | 在 LLaVA‑1.5、LLaVA‑HR、LLaVA‑NEXT 上实验；削减 54.9% FLOPs，精度仅下降 0.5% |
| **[26] Robust Bird's Eye View Segmentation by Adapting DINOv2** | BEV 感知（多相机） | **LoRA 适配 DINOv2**，随后嵌入 SimpleBEV 框架；模型尺度 & 输入分辨率放大提升鲁棒性 | 对抗亮度、天气、相机失效等 9 种腐蚀；大模型 + 高分辨率对鲁棒性提升约 5%–12% |
| **[2] Forearm Ultrasound based Gesture Recognition on Edge** | 前臂超声手势识别 | **深度网络 + Float16 量化**，Raspberry Pi 实时推理 | 准确率 92%，推理 0.31 s；展示超声+边缘计算的可行路径 |
| **[59] Video Token Sparsification for Efficient Multimodal LLMs in Autonomous Driving** | 视频‑LLM 推理加速 | **轻量 CNN 先验 + 动态帧关键点挑选 + token 剪枝**；保持关键帧信息 | 在 DRAMA / LingoQA 上提升推理吞吐 33%，内存降低 28% |
| **[54] Online Learning via Memory: Retrieval‑Augmented Detector Adaptation** | 在线目标检测域适应 | **检索增强分类 (RAC) + 小记忆库**，仅 10 张样本/类即可实现快速适应 | 在开放集与闭集检测基准上显著优于不使用记忆的 baselines，完全免训练 |

> **亮点**：LoRA 在视觉任务（EO、BEV）上已经证实能在不破坏硬件限制的前提下实现 **参数量 ≈ 1%** 的微调，且 **收敛更快**；FitPrune 与 VTS 等“**推理时剪枝**”手段让 **LLM‑视觉** 模型的实用化进入量产阶段。

---

### 2️⃣ 遥感、全景图像与高精度地图  

| 论文 | 任务 | 方法创新 | 数据/评估 |
|------|------|----------|-----------|
| **[5] 2S‑ODIS: Two‑Stage Omni‑Directional Image Synthesis** | 全景图生成 | **两阶段**：① 预训练 VQGAN 产生粗糙 ERP 全景；② 用局部 NFoV 图像细化（纠正 ERP 失真） | 训练时间从 OmniDreamer 的 14 天降至 4 天，质量提升 |
| **[9] GlobalMapNet: An Online Framework for Vectorized Global HD Map Construction** | 在线矢量 HD‑Map | **GlobalMapBuilder**（连续匹配、合并）、**Map NMS** 去除重复、**GlobalMapFusion** 融合历史信息 | 在 Argoverse2、nuScenes 上实现全局一致的矢量地图 |
| **[21] ExelMap: Explainable Element‑based HD‑Map Change Detection and Update** | HD‑Map 变化检测 | **元素级解释**：基于在线映射的旧图与新图差分，输出具体变化路段 | 在 Argoverse2 Map Change 数据集上首个端到端评测，提供可解释性 |
| **[29] BAFNet: Bilateral Attention Fusion Network for Lightweight Semantic Segmentation of Urban Remote Sensing Images** | 轻量遥感语义分割 | **双路（依赖路径+局部‑远程路径）+ 大核注意力**；参数 / FLOPs 极低 | 在 Vaihingen & Potsdam 获 mIoU 83.20% / 86.53%，接近非轻量级 SOTA |
| **[30] Performance of Human Annotators in Object Detection and Segmentation of Remotely Sensed Data** | 标注行为分析 | 通过 ArcGIS Pro 对光伏板进行检测/分割实验，比较专家 vs. 非专家、不同目标密度 | 发现检测优于分割，倾向保守（FN>FP），对数据不平衡极其敏感 |
| **[60] Deep Learning tools to support deforestation monitoring in the Ivory Coast using SAR and Optical satellite imagery** | 森林/非森林分割 | **U‑Net / Attention U‑Net / SegNet / FCN32** 对 Sentinel‑1、Sentinel‑2、云概率进行融合 | 2020‑2021 年间估算 1,000+ 公顷砍伐；展示 SAR 在云覆盖地区的价值 |
| **[1]**（同上）也属于遥感领域——通过 LoRA 快速适配**洪水分割**，是**灾害响应**的直接落地案例。

> **趋势**：从**离线大规模建模**向**在线、增量、可解释**的地图系统迁移；**两阶段生成**、**轻量注意力**、**跨模态融合（光学+SAR）** 让模型在算力受限的地面站或移动端上也能运行。

---

### 3️⃣ 医疗影像智能化  

| 论文 | 任务 | 创新点 | 实验/数据 |
|------|------|--------|-----------|
| **[4] Artificial Intelligence‑Based Opportunistic Coronary Calcium Screening in the Veterans Affairs National Healthcare System** | CAC 自动量化（非门控 CT） | **AI‑CAC**：基于 446 例专家分割的深度分割网络，覆盖 98 家 VA 医院、多个扫描协议 | 在 795 对比 CT 上 F1≈0.93（0/非0）
