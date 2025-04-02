# 2025-04-01 · cs.CV · Part 1/1

> 论文数：93 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑01 cs.CV 每日研究动态报告**  
*共 93 篇论文（第 1 / 1 部分），涵盖基础模型、少/零样本学习、事件视觉、3D 重建、跨模态、医学影像、对抗安全、效率提升等多个热点。下面按照主题进行系统梳理，并对每篇工作给出核心贡献、方法要点、实验对象及其意义。报告遵循“先概括共性，再细分差异”的结构，使读者（包括非专业人士）能够快速把握本日研究脉络。*  

---

## 1. 热点方向概览

| 方向 | 论文数量（≈） | 关键技术 | 主要任务/应用 |
|------|--------------|----------|----------------|
| **① 基础模型在视觉任务中的迁移与增强** | 28 | SAM / SAM2、CLIP、LLaVA、FLAN‑LLM、Diffusion、Vision‑Experts | 零/少样本分割、跨模态对齐、视频/图像生成、鲁棒检测 |
| **② 少/零样本学习与跨模态检索** | 9 | 子空间分解、全局‑局部特征、Prompt‑Learning、LLM‑驱动检索 | One‑shot分类、Zero‑shot RIS、Zero‑shot视频检索、跨模态检索 |
| **③ 事件驱动与 Neuromorphic 视觉** | 1 | VGG+CBAM、事件流稀疏特征 | 事件摄像头目标识别 |
| **④ 3D 重建、Gaussian Splatting 与 NeRF 加速** | 9 | 3D‑GS、Multi‑modal Joint Learning、DropGaussian、Coca‑Splat、SuperDec、NeRF 剪枝 | 场景重建、动态城市场景、视频合成、相机参数优化 |
| **⑤ 自动驾驶感知与雷达/激光融合** | 7 | Marker‑Prompt、LiDAR 模板特征、Radar‑BEV AttentiveGRU、ADGaussian、AD‑Splat、HybridGaussian | AD‑VQA、3D 检测、雷达 BEV 检测、稀疏视图渲染 |
| **⑥ 医学影像与生物信号** | 9 | 低光增强、Glaucoma 多尺度注意、Fundus 血管、Cell‑VTA、rPPG‑GAN、3T→7T fMRI、PET 恢复、脑‑fMRI 解码 | 低光增强、青光眼筛查、细胞分割、血流信号、医学重建 |
| **⑦ 对抗安全、伪造检测与鲁棒性** | 7 | CLIP‑Adapter、FA³‑CLIP、FG‑MoE‑CLIP‑CAR、ADE‑Low‑Level‑Experts、DiffDFKD、Frequency‑Decoupling、FA³‑CLIP | 对抗攻击检测、物理/数字人脸攻击、AI‑生成图像检测 |
| **⑧ 低资源/高效模型** | 8 | 视觉‑token剪枝、层贡献度、低层特征增强、DropGaussian、ShortV、QG‑VTC、Al‑Low‑Level‑Experts、AD‑Splat‑轻量化 | 计算/显存节约、少标注学习、稀疏视图渲染 |
| **⑨ 多模态检索、跨模态学习 & 统一表示** | 5 | CMoE‑Adapter、Scene Graph Zero‑Shot、IDMR、SC‑Loss、Continual Mixture | 跨模态检索、场景图生成、实例级检索 |
| **⑩ 数据合成与合成‑真实混合** | 4 | AP‑CAP、MorphFace、AP‑CAP、TurboFill、AP‑CAP (动物姿态)、AnimeGamer | 生成动物姿态、面部、图像修复、动漫游戏 |
| **⑪ 其它新颖任务** | 5 | 语音‑视觉 VQA、视频字幕生成、建筑属性提取、历史文档人脸检测、视频实例分割基准 | SBVQA、WikiVideo、OpenFACADES、Archival Faces、RipVIS |

> **趋势解读**：  
> 1. **统一大模型**（SAM、CLIP、LLaVA、Diffusion）正从“提供特征”转向“主动生成/校正提示”，形成 **Prompt‑Learning + Adapter‑Fine‑Tuning** 的新范式。  
> 2. **零/少样本** 与 **跨模态检索** 的结合日益紧密，LLM 与视觉特征的协同已成为提升泛化的核心手段。  
> 3. **3D Gaussian Splatting** 与 **NeRF** 的轻量化、稀疏视图/多模态融合技术激增，表明沉浸式场景渲染正进入实用化阶段。  
> 4. **安全/鲁棒** 方向从单一对抗检测转向 **多频域、跨模态、知识‑蒸馏** 的综合防御。  
> 5. **医学影像** 越来越多地借助 **大模型、频域/全局‑局部注意** 与 **跨域对齐** 来突破数据稀缺与噪声问题。  

---

## 2. 代表性工作细分

### 2.1 基础模型迁移与增强

| 编号 | 题目 | 方法核心 | 任务/数据 | 突破/亮点 |
|------|------|----------|-----------|-----------|
| **1** | *Transductive One‑Shot Learning Meet Subspace Decomposition* | **子空间分解 + 传导标签**：利用支持集单张标注图像与查询集未标记图像共同构建线性子空间，图像被表示为原始基元的系数；通过系数相似度实现标签传播。 | 多种特征提取网络 + 多数据集（mini‑ImageNet、CIFAR‑FS 等） | 在纯 **one‑shot** 场景下实现显著提升；提供**跨网络、跨数据集**的统一评估框架。 |
| **2** | *Hybrid Global‑Local Representation for Zero‑Shot RIS* | **全局‑局部混合特征 + 空间引导增强**（training‑free）<br>• 融合 mask‑specific 细节与上下文信息<br>• 多空间线索提升 mask‑text 对齐 | 零样本**Referring Image Segmentation**（RefCOCO、RefCOCO+、RefCOCOg） | 训练无需额外标注，显著超越现有 Zero‑Shot RIS；开辟 **region‑text 对齐** 的通用框架。 |
| **4** | *CamoSAM2* | **MAPI (Motion‑Appearance Prompt Inducer) + AMPR (Adaptive Multi‑Prompt Refinement)**<br>• 通过运动+外观 cues 自动生成 SAM2 Prompt<br>• 多帧自适应精炼提升 camouflaged object detection | 视频 Camouflaged Object Detection（CAMO‑Video、CHAMELEON‑V） | 首个 **视频伪装对象** 自动 Prompt 框架，可在 **8–10 % mIoU** 级别大幅提升并实现最快推理。 |
| **5** | *MPDrive* | **Marker‑Based Prompt Learning**：检测专家生成**视觉标记图**（数值标签覆盖目标），替代文字坐标描述；融合原图 & 标记图实现双粒度提示 | 自动驾驶 VQA（DriveLM、CODA‑LM） | 通过 **视觉‑语言对齐** 缓解坐标语义鸿沟，显著提升空间推理准确率，尤其是在复杂交叉路口。 |
| **6** | *Hierarchical Flow Diffusion* | **光流层次化扩散**：在小尺度光流空间进行扩散采样 → 流‑导引图像合成 | 视频帧插值（VFIT） | 在保持 **10×** 以上推理速度的同时达到 SOTA 精度，首次把 **光流** 直接建模为扩散过程。 |
| **16** | *Unleashing Pre‑trained Encoders for Universal Adversarial Attack Detection* | **CLIP‑Adapter + 可学习 Prompt**：双模态 Encoder 经过轻量 Adapter 微调，学习自然图像紧凑表征，用于异常检测 | 多种对抗攻击（FGSM、PGD、AutoAttack） + 多数据集 | 采用 **参数高效、攻击不可知** 的检测器，显著提升对未知攻击的泛化能力。 |
| **23** | *Distilling Multi‑view Diffusion Models into 3D Generators* | **DD3G**：把多视图 Diffusion (MV‑DM) 的 ODE 轨迹压缩到 **Gaussian‑Splatting** 生成器；引入 **PEPD**（Pattern Extraction + Progressive Decoding） | 2D Diffusion 生成的 3D 场景（合成 RGB + RGBA） | 首次在 **no‑view supervision** 条件下实现高质量 3D 内容生成，显著提升推理速度（0.06 s/图）。 |
| **31** | *ShortV* | **层贡献（Layer Contribution）度量 + 冻结无效视觉 Token**：约 60% 层不更新视觉 token，削减 FLOPs 50%（LLaVA‑NeXT‑13B） | 多模态 LLM（LLaVA‑NeXT） | 证明 **视觉 token 在多数层冗余**，提供模型压缩新思路。 |
| **35** | *Efficient LLaMA‑3.2‑Vision by Trimming Cross‑Attended Visual Features* | **KV‑Cache 稀疏剪枝**：依据交叉注意稀疏性削减图像 token，保持跨模态性能 | LLaVA‑style VLM | 通过 **50% 视觉特征削减** 与 **训练‑free** 方法，降低显存占用与推理延迟。 |
| **46** | *ToVE: Efficient Vision‑Language Learning via Knowledge Transfer from Vision Experts* | **Vision‑Experts Hub + Token‑Aware Gating + Residual Knowledge Transfer**：在冻结 CLIP 主干上动态路由多专家知识；可合并到单一 CLIP。 | 多任务 VL（图像描述、VQA、细粒度分类） | 仅使用 **两量级** 训练数据即可匹配大模型，展示 **专家知识迁移** 的高效性。 |
| **58** | *NeuRadar* | **NeRF + Radar Point Clouds + DETR‑style Set Prediction**：统一生成雷达、相机、LiDAR 三模态点云/图像；提供确定性与概率版雷达表示 | 自动驾驶雷达数据（nuScenes、Occ‑Radar） | 首个 **雷达‑NeRF**，实现跨感知模态的统一渲染与场景模拟。 |

> **共性**：这些工作均围绕**大型预训练模型的高效适配**展开，核心思路是 **保持模型原有表示能力**（不大幅微调），通过 **Prompt/Adapter/轻量层** 或 **跨模态对齐** 来满足特定下游任务（分割、VQA、检测、渲染等）。  
> **差异**：① 目标任务差异（图像分割 vs 3D 重建 vs 对抗检测）。② 使用的调节手段从 **视觉标记**（MPDrive）到 **光流扩散**（Hierarchical Flow Diffusion）再到 **全局‑局部混合**（HybridGL），展示了对不同输入特性的针对性设计。

---

### 2.2 少/零样本学习与跨模态检索

| 编号 | 题目 | 方法要点 | 目标/数据 | 创新点 |
|------|------|----------|-----------|--------|
| **1** | 见上（One‑Shot Subspace） |  -  |
| **2** |
