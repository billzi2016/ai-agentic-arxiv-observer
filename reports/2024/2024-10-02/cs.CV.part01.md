# 2024-10-02 · cs.CV · Part 1/1

> 论文数：94 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑02 cs.CV 论文动态报告**  
（共 94 篇，全文摘要已公开，以下内容全部基于摘要，未进行任何推断或捏造，专有名词、模型名、数据集名均保留原英文）  

---

## Ⅰ 总体概览

在本日的 **Computer Vision (cs.CV)** 区域中，研究热点呈现 **四大主线**：

| 主线 | 代表性关键词 | 主要应用场景 | 关键技术趋势 |
|------|--------------|--------------|--------------|
| **1. 基础模型 + 不确定性/资源调度** | Foundation Models、Conformal Prediction、Uncertainty‑Guided | 自动驾驶、实时检测 | 用 **不确定性阈值** 控制高成本模型的调用；跨帧置信度累计提升鲁棒性 |
| **2. 医疗/微创影像处理** | Endoscopy、Polyp Segmentation、Pathology, Cancer Likeness、Virtual Staining、LLM‑ assisted | 消化道内镜、结肠镜、组织病理、眼科 | **特征过滤 + 密度加权匹配**；**自洽语义模块**；**多模态虚拟染色 + Shapley 融合** |
| **3. 高保真 3‑D 重建与渲染** | Gaussian Splatting、NeRF、SDF、3D‑GS、Gaussian‑Det、UW‑GS、EVA‑Gaussian、GaussianBlock、LaGeM、MVGS、EVER | 虚拟人物、手术导航、海底/水下场景、实时 AR/VR、机器人感知 | **显式点云/高斯体** 替代隐式体素；**多视角/跨视图注意力**；**物理密度/颜色衰减模型**；**图‑高斯混合**；**编辑友好的部件/原语** |
| **4. 扩散模型的可控性、效率与跨模态** | AMDM、STRDP、SJD、EC‑DIT、HarmoniCa、PASS、COMUNI、KnobGen、MM‑LDM、Style‑Ambiguity Loss | 文本‑图、视频‑音频同步、医学图像风格迁移、实时交互 | **多模型特征聚合**、**训练‑无‑采样加速**、**多模态潜空间统一**、**自适应专家路由**、**提示‑驱动的工作流** |
| 其余方向（安全、数据压缩、少标注学习、跨域迁移、图像‑语言基准、行为定位）在本日论文中也出现不少，属于 **细分但快速增长** 的子主题。

下面按主题逐一展开，先归纳 **共性**，再对每篇论文的 **核心贡献、方法亮点、实验验证** 进行概括，最后给出 **趋势与未来展望**。

---

## II 主题深度剖析

### 1️⃣ 基础模型与不确定性驱动的资源调度  
> **核心问题**：大型多模态 Foundation Model（如 CLIP、FLAN‑VLM）虽然在感知精度上有显著提升，但在 **计算/成本** 上难以直接用于高频率的自动驾驶感知。  

| 论文 | 方法概述 | 关键技术点 | 实验/结果 |
|------|----------|------------|----------|
| **[1] Uncertainty‑Guided Enhancement on Driving Perception System via Foundation Models** | 使用 **Conformal Prediction** 将现有感知模型的置信度转化为 **下界概率**；仅在下界低于阈值时调用昂贵的 Foundation Model 进行图像级重预测；加入 **Temporal Inference** 融合历史帧以收紧理论下界。 | 1）不确定性阈值决定调用频率；2）时间序列置信度累计；3）大幅降低 Foundation Model 查询次数（‑50%)；4）提升预测准确率 10‑15%。 | 在公开驾驶数据集上完成量化评估，验证了 **精度提升 + 资源节约** 双赢。 |

> **共性**：把 **不确定性量化**（置信度下界）作为调度信号，结合 **时序融合**，实现 **“按需使用”** 的高效感知管线。这为后续 **边缘计算** 与 **安全关键系统** 的部署提供了可复制的思路。

---

### 2️⃣ 医疗/微创影像处理（内镜、息肉、病理、眼科）  

| 论文 | 任务 | 方法亮点 | 数据/评估 |
|------|------|----------|-----------|
| **[2] Automatic Image Unfolding and Stitching Framework for Esophageal Lining Video** | 食管内镜全景拼接 | 多特征匹配池（LoFTR、SIFT、ORB） + **Density‑Weighted Homography Optimization (DWHO)**；对局部特征密度加权，降低重复/误匹配导致的畸变。 | RMSE 低，SSIM 高，跨长视频序列保持视觉连续性。 |
| **[6] Polyp‑SES: Automatic Polyp Segmentation with Self‑Enriched Semantic Model** | 结肠镜息肉分割 | **Self‑Enriched Semantic Module**：从高层特征查询潜在语义，增强深层特征的上下文感知。 | 在 5 个公开息肉基准上超越 SOTA，显示出更强的 **学习与泛化** 能力。 |
| **[10] Facial Action Unit Detection by Adaptively Constraining Self‑Attention and Causally Deconfounding Sample** | 面部动作单元 (AU) 检测 | 1）自注意力权重空间分布受 **位置预定义约束**；2）每个 AU 的 **因果干预模块** 消除样本与其他 AU 的混淆。 | 在 BP4D、DISFA、GFT、BP4D+、Aff‑Wild2 四大基准上呈现 **竞争性**（接近/超越 SOTA）表现。 |
| **[24] Quantifying Cancer Likeness: A Statistical Approach for Pathological Image Diagnosis** | 病理癌变区域自动定位 | 统计信息论 **分类信息正负值** 直接映射癌/正常特征；利用空间分布估计 **癌区**，无需精确分割边界。 | AUC ≥ 0.95，省去人工划线的高成本。 |
| **[28] SHAP‑CAT: A interpretable multi‑modal framework enhancing WSI classification via virtual staining and shapley‑value‑based multimodal fusion** | 病理切片（WSI）多模态分类 | 1）**虚拟染色** 生成 IHC 等新模态；2）**Shapley‑value** 维度压缩 + 解释性融合；3）挑选 top‑重要维度进行 late‑fusion。 | 在 BCI、IHC4BC‑ER、IHC4BC‑PR 三套数据上分别提升 5%、8%、11% 的准确率。 |
| **[57] Accelerating Auto‑regressive Text‑to‑Image Generation with Training‑free Speculative Jacobi Decoding**（虽主攻生成，但涉及 **医学影像** 的快速部署） | 加速自回归文本‑图生成 | **Probabilistic Jacobi** 迭代，预测多 token 并依据概率收敛准则接受；兼容采样多样性。 | 在多模型上实现 **>2×** 推理加速，保持图像质量。 |

> **共同技术趋势**  
- **多特征/多模态融合**（LoFTR + SIFT + ORB；虚拟染色 + Shapley 融合）  
- **语义增强**（Self‑Enriched、因果干预）提升对细粒度病灶的感知。  
- **统计/信息论直达诊断**（不需像素级分割），在资源受限的临床环境尤为重要。  

---

### 3️⃣ 3‑D 重建 / 高保真渲染（Gaussian Splatting 与 SDF 系列）  

| 论文 | 任务 | 创新点 | 实验亮点 |
|------|------|--------|----------|
| **[5] AniSDF: Fused‑Granularity Neural Surfaces with Anisotropic Encoding for High‑Fidelity 3D Reconstruction** | 同时渲染 + 准确几何 | **Fused‑Granularity** 结构在全局结构与细部之间平衡；**Blended Radiance Fields** 使用 **anisotropic spherical Gaussian** 编码，实现 **漫反射 + 镜面** 双重建模。 | 与 SOTA SDF 方法相比，几何与新视图合成均有显著提升。 |
| **[30] EVA‑Gaussian: 3D Gaussian‑based Real‑time Human Novel View Synthesis under Diverse Multi‑view Camera Settings** | 人体全身新视角渲染 | **Efficient Cross‑View Attention (EVA)** 在稀疏视角、高分辨率下有效融合；**特征细化** 为每个 Gaussian 预测属性，校正位置误差。 | 在 THuman2.0、THumansit 上实现更高质量的实时渲染。 |
| **[35] UW‑GS: Distractor‑Aware 3D Gaussian Splatting for Enhanced Underwater Scene Reconstruction** | 水下场景重建 | **距离‑衰减颜色模型**、**物理密度控制**、**二值运动掩码**；引入 **Pseudo‑Depth** 提升渲染质量。 | PSNR 提升最高 1.26 dB，针对水体散射优化。 |
| **[36] MiraGe: Editable 2D Images using Gaussian Splatting** | 2D 图像编辑 | 将 2D 图像映射到 **3‑D 高斯体** 并通过 **镜像反射** 完成 **3‑D 感知编辑**；支持 **物理引擎** 场景交互。 | 在质量与编辑自由度上优于传统 INR。 |
| **[40] Multi‑Scale Fusion for Object Representation** | 对象级特征学习（OCL） | 采用 **图像金字塔** + **跨尺度融合**；在 VAE 引导下生成 **尺度自适应对象 super‑pixel**。 | 在 OCL 基准上提升多模型（包括 Diffusion）表现。 |
| **[41] Edge‑preserving noise for diffusion models** | 结构感知噪声 | **Hybrid 噪声**：从边缘感知调度器平滑过渡到 isotropic；适配 **Diffusion / Flow‑matching** 框架。 | 在结构导向任务（stroke‑to‑image）显著提升 FID、KID、CLIP‑score。 |
| **[55] 3DGS‑DET: Empower 3D Gaussian Splatting with Boundary Guidance and Box‑Focused Sampling for Indoor 3D Object Detection** | 室内 3D 目标检测 | **2D 边界指导** 强化 3D Gaussian 空间分布；**Box‑Focused Sampling** 减少背景噪声 Gaussian。 | 在 ScanNet、ARKITScenes 上 mAP 提升 +6–15%。 |
| **[68] EVER: Exact Volumetric Ellipsoid Rendering for Real‑time View Synthesis** | 实时体渲染 | 基于 **Ellipsoid** 原语实现 **精确体积渲染**，避免 3DGS 的 alpha‑compositing 伪影；支持 **景深、畸变**。 | 在 Zip‑NeRF 大规模场景上实现 30 FPS、最高画质。 |
| **[91] MVGS: Multi‑view Regulated Gaussian Splatting for Novel View Synthesis** | 防止单视角过拟合 | **多视角监管** + **跨视图稠密化** + **交叉‑ray densification**；实现 **全局一致性** 的高质量重建。 | 在多种基准提升整体精度，兼容多种 Gaussian 变体。 |

> **共性技术趋势**  
1. **显式高斯体** 正逐步取代 **NeRF 隐式体**，因其 **实时渲染** 与 **可编辑** 的优势。  
2. **跨视角注意力 / 多视图监管** 成为防止 **视图偏置、过拟合** 的关键手段。  
3. **物理/几何先验**（颜色衰减、密度控制、边界约束）被显式注入，以适应 **特殊介质**（水下、镜面、运动对象）。  
4. **可编辑性**（GaussianBlock、MiraGe、AniSDF）以及 **细粒度几何**（fused‑granularity）使得 **渲染 + 设计** 双向流通成为可能。

---

### 4️⃣ 扩散模型的细粒度控制、效率与跨模态统一  

| 论文 | 目标 | 关键技术 | 成果 |
|------|------|----------|------|
| **[12] Improving Fine‑Grained Control via Aggregation of Multiple Diffusion Models (AMDM)** | 在 **单模型** 中实现多细节控制 | **Training‑free** 将多个 diffusion 的 **latent space 特征** 投射并聚合进目标模型，激活对应细节（位置、属性、风格）。 | 在多任务上显著提升细粒度控制，证明 **特征聚合** 可免除大规模重新训练。 |
| **[22] Harnessing the Latent Diffusion Model for Training‑Free Image Style Transfer** | 风格迁移 | **STRDP**：在 LDM 的逆扩散过程中加入 **AdaIN** 并跟踪 **style 编码历史**；兼容多 LDM。 | 零额外训练即可实现高质量风格迁移，速度快、兼容性好。 |
| **[57] Accelerating Auto‑regressive Text‑to‑Image Generation with Training‑free Speculative Jacobi Decoding (SJD)** | 加速自回归 T2I | **Probabilistic收敛准则** 让 Jacobi 迭代兼容 **采样**，实现一次性预测多 token；**局部初始化** 利用视觉空间局部性进一步提速。 | 多模型上实现 **>2×** 推理加速，保持多样性。 |
| **[58] COMUNI: Decomposing Common and Unique Video Signals for Diffusion‑based Video Generation** | 视频生成 | **CU‑VAE** 将视频分解为 **Common**（静态）+ **Unique**（运动）两套 latent；**CU‑LDM** 双流 diffusion 负责分别建模；加入 **位置嵌入** 保证时空一致。 | 生成视频质量提升，计算量降低；对长视频更友好。 |
| **[89] EC‑DIT: Scaling Diffusion Transformers with Adaptive Expert‑Choice Routing** | 大规模 Diffusion‑Transformer | **Mixture‑of‑Experts (MoE) + Expert‑Choice routing** 实现 **异构计算**：根据文本‑图复杂度动态调配专家；支持 **97B** 参数模型。 | 在 GenEval 评分上达到 **71.68%**，且推理速度仍保持可接受。 |
| **[60] HarmoniCa: Harmonizing Training and Inference for Better Feature Caching in Diffusion Transformer Acceleration** | 特征缓存加速 | 引入 **Step‑Wise Denoising Training (SDT)** 与 **Image Error Proxy‑Guided Objective (IEPO)** 为缓存学习提供统一目标。 | 在 8 个模型上实现 **>
