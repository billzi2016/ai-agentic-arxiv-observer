# 2025-11-12 · cs.CV · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑12 cs.CV 当日研究动态报告  
（共 75 篇论文，全文中文，保留所有英文专有名词、模型、数据集、方法名称）

---

## 一、总体概览  

本日的 **Computer Vision**（cs.CV）板块呈现出 **四大热点**：  

| 热点 | 关键技术/概念 | 代表性论文（编号） |
|------|--------------|-------------------|
| 1️⃣ 3D 视觉与姿态/人体建模 | 结构感知的 State‑Space Model、Diffusion‑guided动作推理、光谱/压力感知检测 | 1、8、33、50 |
| 2️⃣ 多模态与视觉‑语言模型（VLM） | LLM‑引导的结构先验、零-shot/跨域适配、Hallucination 缓解、对抗防御 | 6、20、21、29、30、36、38、66 |
| 3️⃣ 知识蒸馏 & 跨模态/多教师 | Asymmetric Cross‑modal Distillation、RichKD、Dual‑Teacher Distillation、ACKD、Cross‑modal Teacher Fusion | 5、41、49、55 |
| 4️⃣ 模型压缩、量化与硬件落地 | Low‑bit VLM 量化（SPEED‑Q）、VisNet 生物启发、FPGA‑加速生成码流、Diff‑FCHM 交叉压缩 | 4、10、11、39、44、74 |

其它方向（医学影像、遥感、文档/表格理解、对抗攻击、生成模型加速、数据集建设等）也有大量细分工作，显示出 **多模态、边缘部署和生成式 AI** 正在交叉渗透。

以下分主题逐篇解读，并在每个主题后给出 **新颖方法**、**值得关注的趋势**。

---

## 二、3D 视觉与姿态/人体建模  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|------|----------|----------|--------------|
| **1** | **SasMamba**: A Lightweight Structure‑Aware Stride State Space Model for 3D Human Pose Estimation | 将 **State Space Model (SSM)** 与 **Skeleton Structure‑Aware Spatiotemporal Convolution** 融合，首次在 3D Pose 任务中保持 **线性复杂度** 且显式保留骨骼空间结构。 | - **SAS‑SSM**：局部关节交互卷积 + 多尺度 stride‑scan；<br>- 参数量仅为同类混合模型的 **1/4**；<br>- 代码开源。 | Human3.6M、MPI‑3DHP（与**SasMamba**对比）。 |
| **8** | **HitoMi‑Cam**: Shape‑Agnostic Person Detection Using Spectral Characteristics of Clothing | 通过 **服装光谱反射率** 替代形状特征，实现 **形状无关** 的实时人物检测，适用于资源受限 Edge 设备。 | - 在 **253×190** 像素、无 GPU 环境下 **23.2 fps**；<br>- 在搜索‑救援模拟中 AP = 93.5%，显著超过最强 CNN（AP = 53.8%）。 | 人物检测基准（自建合成+实景） |
| **33** | **PressTrack‑HMR**: Pressure‑Based Top‑Down Multi‑Person Global Human Mesh Recovery | 首次利用 **压力感知垫** 进行 **多人全身 Mesh** 恢复，突破视觉遮挡与隐私限制。 | - **Tracking‑by‑Detection**：压力信号分割 → 单人 HMR；<br>- 新建 **MIP** 数据集（多人体交互压力）；<br>- MPJPE = 89.2 mm、WA‑MPJPE₁₀₀ = 112.6 mm。 | 自建 MIP 数据集 |
| **50** | **DreamPose3D**: Hallucinative Diffusion with Prompt Learning for 3D Human Pose Estimation | 将 **Diffusion** 轨迹与 **动作意图 Prompt** 融合，实现 **时序一致** 的 3D Pose 预测，并在 **Human3.6M**、**MPI‑3DHP** 达到 SOTA。 | - 动作 Prompt 通过 2D Pose 自动抽取；<br>- **Kinematic Joint Affinity** 融入 Self‑Attention；<br>- **Hallucinative Pose Decoder** 生成时序连贯姿态。 | Human3.6M、MPI‑3DHP、棒球广播数据集（跨域）。 |
| **46** | **OUGS**: Active View Selection via Object‑aware Uncertainty Estimation in 3DGS | 为 **3D Gaussian Splatting** 提供 **对象级不确定性** 估计，基于 **Gaussian 参数协方差** 传播到渲染 Jacobian，配合语义分割 mask 实现 **目标导向的视角采集**。 | - 物体不确定性得分显著提升目标 reconstruction 效率；<br>- 与传统场景级不确定性相比 **10%‑15%** 收敛更快。 | 3DGS 基准（Synthetic & Real Scenes）。 |

### 新颖方法亮点  

1. **结构感知的 SSM**（SasMamba）首次在时间序列上保留空间拓扑，开启 **轻量化全局建模** 的新路径。  
2. **光谱‑基检测**（HitoMi‑Cam）与 **压力感知**（PressTrack‑HMR）展示了 **非视觉信号**（光谱、触觉）在人物检测中的可行性，为 **隐私‑友好** 场景提供了替代方案。  
3. **Prompt‑驱动的 Diffusion Pose**（DreamPose3D）把高层语义（动作意图）直接注入生成过程，解决了传统基于几何的模糊性。  
4. **对象级不确定性**（OUGS）将 **参数层面的统计不确定性** 映射到渲染误差，显著提升主动视角选择的 **信息增益**。

### 趋势预测  

- **多模态感知**（光谱、压力）将继续渗透 3D 人体/姿态任务，尤其在 **隐私要求** 和 **极端光照** 场景。  
- **Prompt‑augmented Diffusion** 可能成为 **跨模态运动推理** 的标准，这与 VLM 趋势相呼应。  
- **主动采集** 与 **不确定性驱动** 的结合（如 OUGS）将在 **稀疏视角重建** 与 **小样本 3DGS** 中获得更多关注。

---

## 三、多模态与视觉‑语言模型（VLM）  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|------|----------|----------|--------------|
| **6** | **LLM‑Guided Probabilistic Fusion for Label‑Efficient Document Layout Analysis** | 将 **LLM（如 Llama‑3‑70B）** 的结构化文本先验与视觉检测的 **逆方差融合** 融合，实现 **仅 5% 标注** 仍能达到 **88‑90 AP**。 | - **实例自适应门控**；<br>- 隐私友好的开源 LLM 可直接部署；<br>- 与 **LayoutLMv3** 对齐。 | PubLayNet、DocVQA。 |
| **20** | **T‑Rex‑Omni**: Integrating Negative Visual Prompt in Generic Object Detection | 首次在 **open‑set** 检测中引入 **负视觉 Prompt**，并通过 **Training‑free Negating Negative Computing (NNC)** 与 **Negating Negative Hinge (NNH)** 在 **LVIS‑minival** 长尾 scenario 中 AP_r = 51.2。 | - 双向 Prompt Encoder 处理正负视觉示例；<br>- 零-shot 检测表现逼近基于文本 Prompt 的方法。 | COCO、LVIS。 |
| **21** | **Owl**: Causally‑Grounded Dual‑Path Attention Intervention for Object Hallucination Mitigation in LVLMs | 通过 **结构因果图** 将 **视觉注意力** 与 **文本注意力** 视为中介，引入 **VTACR** 指标衡量视觉‑文本贡献比例，针对 **低 VTACR** 场景进行 **层级注意力干预** 与 **双路径对比解码**。 | - 实现 **POPE**、**CHAIR** SOTA 降低 hallucination；<br>- 代码开源。 | VQA‑style LVLM benchmark。 |
| **29** | **UL‑TTA**: Ultra‑Light Test‑Time Adaptation for Vision‑Language Models | 完全 **无梯度** 的 **logit‑层贝叶斯更新**（原型、先验、温度）在 **DomainNet、ImageNet‑R/A/V2/Sketch** 上提升 CLIP 零-shot Top‑1 **+4.7%**，且 **ECE‑下降 20‑30%**。 | - **选择性样本过滤** + **闭式贝叶斯更新**；<br>- 极低计算开销（<8% 延迟）。 | 多域基准。 |
| **36** | **Towards Trustworthy Dermatology MLLMs**: Benchmark & Multimodal Evaluator | 建立 **DermBench**（4k 真实皮肤图+诊断叙述）与 **DermEval**（参考‑自由评估器）两套体系，实现 **对齐专家评分误差 ≤0.25**。 | - 自动化、多维度（诊断、罕见性、风险）评估；<br>- 支持大模型（LLaVA、LLaMA‑Vision）对比。 | 皮肤科图文数据。 |
| **38** | **Spatial Information Bottleneck** for Interpretable Visual Recognition | 从 **信息论** 角度证明 **Vector‑Jacobian Product (VJP)** 为 **最小充分统计**，推出 **S‑IB** 通过 **前景‑背景互信息约束** 改善梯度解释可视化，同时提升分类精度。 | - 与 **Grad‑CAM、SmoothGrad** 等解释方法兼容；<br>- 实验覆盖 5 个基准，提升 foreground concentration 约 **15%**。 | 图像分类（CIFAR‑10、ImageNet）。 |
| **66** | **Test‑Time Spectrum‑Aware Latent Steering** for Zero‑Shot Generalization in VLMs | 在 **文本嵌入的谱子空间** 中抽取 **主语义方向**，通过少量 **样本级 shift 参数** 最小化预测熵，实现 **8× 推理加速**、**12× 内存节省**，在 **ImageNet‑R** 上提升 2.3% top‑1。 | - 完全 **推理‑时**、不改变模型权重；<br>- 与 **Prompt‑tuning** 对比显著更轻量。 | 多域零样本基准。 |
| **68** | **From Street to Orbit**: Training‑Free Cross‑View Retrieval via Location Semantics and LLM Guidance | 采用 **预训练视觉编码器（DINOv2）** + **LLM（GPT‑4）** 生成 **地理语义标签**，结合 **网页检索 + 地理编码**，在 **Zero‑Shot** 条件下超越有监督基线。 | - 完全无需额外训练；<br>- 可自动构建大规模 street‑to‑satellite 数据库。 | Street‑2‑Satellite 数据集。 |
| **69** | **CAR‑Scenes**: Semantic VLM Dataset for Safe Autonomous Driving | 以 **GPT‑4o‑辅助** 的 **28‑类层级标签** 标注 5,192 张城市驾驶图像，提供 **属性共现图**、**基线 VLM**（Qwen2‑VL‑2B）性能评估。 | - 支持 **危害评估**、**场景检索**；<br>- 公开 **prompt、后处理** 脚本。 | Argoverse、Cityscapes、KITTI、nuScenes。 |
| **72** | **LE‑CapsNet**: A Light and Enhanced Capsule Network | 在 **3.8M 参数** 下实现 **CIFAR‑10** 76.73%（4× Faster）以及 **AffNIST** 94.3%（优于原 CapsNet）。 | - 轻量化路由机制；<br>- 对仿射变换更鲁棒。 | CIFAR‑10、AffNIST。 |

### 新颖方法亮点  

1. **负 Prompt 与负向知识蒸馏**（T‑Rex‑Omni）开启了 **对抗式视觉提示** 的新范式。  
2. **因果‑驱动的双路径注意力**（Owl）首次用 **结构因果图** 系统化解释并干预 **Hallucination**，为 **LLM‑视觉对齐** 提供了理论支撑。  
3. **极轻量的 Test‑time 适配**（UL‑TTA、STS）证明 **logit‑层贝叶斯** 与 **谱空间微调** 足以抵消跨域分布漂移，摆脱大模型微调的算力瓶颈。  
4. **LLM‑驱动的文档布局融合**（LLM‑Guided Fusion）展示了 **结构化语言先验** 在 **低标注成本** 场景的价值。  

### 趋
