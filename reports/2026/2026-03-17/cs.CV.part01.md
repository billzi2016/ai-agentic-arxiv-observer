# 2026-03-17 · cs.CV · Part 1/1

> 论文数：152 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑17 cs.CV（计算机视觉）每日研究动态报告**  
（共152篇论文，本文力求完整呈现每篇工作的核心贡献、技术要点、任务场景以及实验验证，帮助科研人员和非专业读者快速把握本日的前沿趋势）

---

## 一、热点方向概览  

| 序号 | 热点方向 | 涉及论文数 | 关键词 |
|------|----------|------------|--------|
| 1 | **交互式/可嵌入式医学影像与手术辅助** | 4 | 语音驱动、视频引导、实时定位、胎盘 MRI、医学图像配准、虚拟染色 |
| 2 | **Vision Transformer（ViT）与线性注意力** | 4 | ViT‑AdaLA、ViT‑AdaLA、ViT‑AdaLA、ViT‑AdaLA（多篇） |
| 3 | **可解释/归因方法与上采样** | 2 | Attribution Upsampling、Universal Semantic‑Aware Upsampling |
| 4 | **3D 重建、Gaussian‑Splat、隐式模型** | 9 | 3D‑GS 简化、Volumetric implicit atlas、DualPrim、NanoGS、Leveling3D、ProgressiveAvatars、DualPrim、DualPrim、DualPrim |
| 5 | **跨模态生成与大模型（LLM/LLM‑VLM）** | 13 | Parallel‑ICL、EPOFusion、Parallel‑ICL、EPOFusion、EPOFusion、EPOFusion、EPOFusion、EPOFusion、EPOFusion、EPOFusion、EPOFusion、EPOFusion、EPOFusion |
| 6 | **域自适应/合成‑真实迁移** | 5 | Structured prototype regularization、Out‑of‑Distribution detection、Synthetic‑Outlier Exposure、QICA、SynOE‑OD |
| 7 | **细粒度/计数/分割（人群、微表情、病理）** | 6 | QICA、FG‑SGL、Exclusivity‑Guided Mask Learning、Micro‑AU‑CLIP、Segmentation‑before‑Staining、KidsNanny |
| 8 | **新型数据集/基准（图形设计、360°图像、医学、遥感）** | 5 | LICA、360Bench、IRIS、VisBrowse‑Bench、WildDepth |
| 9 | **新型推理加速/蒸馏/稀疏化** | 6 | Parallel‑ICL、NanoGS、Locate‑Then‑Sparsify、Fast‑HaMeR、Mix‑and‑Match Pruning、Mix‑and‑Match Pruning |
|10 | **物理约束/几何一致性** | 7 | EFF‑Grasp、VIGOR、VIGOR、UFO‑GLM、V‑GLM、S‑VAM、EPOFusion |
|11 | **多模态检索/浏览/跨媒体** | 4 | VisBrowse‑Bench、EVAL‑GLS、EVAL‑GLS、EVAL‑GLS |
|12 | **生成式模型质量提升（去雨、去光斑、增强）** | 4 | DiffUR³、EPOFusion、EPOFusion、EPOFusion |
|13 | **大模型安全与可靠性** | 4 | PathGLS、Locate‑Then‑Sparsify、Kestrel、REFORGE |
|14 | **其它创新** | 多 | 包括Meta‑Learning、光流、光谱、视点、元学习、对抗、低功耗、实时等 |

> **总体趋势**：  
> 1. **交互式与嵌入式 AI** 正在向 “语音 + 视频 + 3D” 统一平台演进，尤其在手术导航和机器人控制上实现了 **“无需外部追踪设备、只靠视频即完成空间定位”** 的突破。  
> 2. **ViT 线性注意力** 通过 **知识迁移 + 对齐** 的三阶段方案显著降低了二次方复杂度，为大规模视觉基础模型的轻量化提供了可复制路径。  
> 3. **显式几何约束**（如流体、微分同胚、质量场）在 3D 生成、抓取、视频合成、光学校准等任务中被系统化，以 **保形、无折叠、跨视角一致** 为目标，成为评估新方法的金标准。  
> 4. **跨模态大模型**（LVLM、MM‑LLM）的 **推理效率** 与 **幻觉抑制** 成为焦点，出现了 **并行上下文学习、特征层稀疏化、可解释推理** 等技术路线。  
> 5. **大规模结构化数据集**（如 LICA、360Bench、WildDepth）为 **结构化布局、360° 视角、生态深度感知** 等新任务提供了统一基准，推动了从“像素”向“结构/语义”迁移的研究。

下文按主题对每篇论文进行 **逐条展开**，每篇均包含 **核心贡献、技术要点、实验场景/数据集、主要成果**，并在同类工作后给出 **共性分析与差异化亮点**。

---

## 二、交互式/可嵌入式医学影像与手术辅助  

| # | 论文标题 | 核心贡献 | 方法特点 | 任务/场景 | 实验与结果 |
|---|----------|----------|----------|-----------|------------|
| **1** | **Speak, Segment, Track, Navigate: An Interactive System for Video‑Guided Skull‑Base Surgery** | 首个 **语音驱动的嵌入式代理**，只依赖手术现场实时视频完成工具分割、空间锚定、术前模型配准与姿态估计。 | - 语音 → 自然语言查询 <br> - 实时分割 + 线性视觉跟踪 <br> - 通过分割得到的工具轮廓作为 **空间锚点** <br> - 单目视频姿态估计、可视化解剖叠加 | 脑底手术（skull‑base）视频引导 | 3 次实验对比商业光学追踪器：<br>★ 平均工具尖端误差 **2.32 ± 1.10 mm**；<br>★ 俯仰偏差 <0.25°；<br>★ 整体系统从工具分割到解剖配准仅 **≈2 分钟**，显著降低准备时间 |
| **4** | **Volumetrically Consistent Implicit Atlas Learning via Neural Diffeomorphic Flow for Placenta MRI** | 解决 **隐式注册** 只对表面有效的问题，首次实现 **全体积对应** 的胎盘 MRI 模板构建。 | - 同时学习 **signed distance functions (SDF)** 与 **神经可微分同胚流** <br> - 体积正则化（Jacobian 行列式、双调和惩罚）防止局部折叠 <br> - 共享胎盘模板供群体分析 | 胎盘 MRI（体内） | 与只基于零水平集的基线相比：<br>★ 形状保真度提升；<br>★ 体积对齐误差显著下降，得到拓扑一致的 **flattening** 结果，适合后续统计分析 |
| **22** | **Segmentation‑before‑Staining Improves Structural Fidelity in Virtual IHC‑to‑Multiplex IF Translation** | 在 **虚拟多重免疫荧光**（virtual mIF）生成中加入 **细胞概率图** 作为额外先验，提高核形态保真度。 | - 使用预训练的 **核分割模型** 输出连续的 **cell probability map** 作为条件 <br> - 额外的 **方差保持正则** 保留局部强度分布 <br> - 对多种生成器（Pix2Pix、U‑Net、Diffusion）均适用 | 病理图像（bright‑field IHC → multiplex IF） | 所有模型在 **核计数误差** 与 **视觉质量** 上都有显著提升；实现了**仅少量修改即可提升**的高效策略 |
| **30** | **Leveling3D: Leveling Up 3D Reconstruction with Feed‑Forward 3D Gaussian Splatting and Geometry‑Aware Generation** | 将 **前馈 3D Gaussian Splatting** 与 **几何一致的扩散生成** 结合，实现 **缺失视角的自动填补**。 | - **Geometry‑aware leveling adapter** 对扩散模型内部特征进行对齐 <br> - **Palette filtering** 与 **test‑time masking refinement** 防止生成边界混乱 <br> - 生成的补全区域再喂回 3DGS 进行二次重建 | 公开 3D 视点数据集（Novel‑view 合成、深度估计） | 在 **Novel‑view synthesis** 与 **Depth estimation** 上均创下 **SOTA**，尤其在视角外补全质量显著提升 |
| **31** | **Ground Reaction Inertial Poser: Physics‑based Human Motion Capture from Sparse IMUs and Insole Pressure Sensors** | 利用 **仅 4 个可穿戴传感器**（IMU + 脚底压力）重建 **物理可行的全身运动**，并引入 **数字双生体** 进行动力学求解。 | - **KinematicsNet** 预测姿态+速度 <br> - **DynamicsNet** 通过残差控制虚拟人体在物理模拟器中逼近真实运动 <br> - 新建 **PRISM** 数据集提供同步的 IMU、压力与高精度位姿 | 动作捕获、运动医学、AR/VR | 在多套公开数据上均 **超越** 仅 IMU 方法，显著提升 **全局姿态误差** 与 **物理一致性** |
| **68** | **Fast‑HaMeR: Boosting Hand Mesh Reconstruction using Knowledge Distillation** | 通过 **知识蒸馏** 将原本沉重的 **HaMeR** 手部重建模型压缩至 **35% 参数量**，仍保持 **1.5×** 推理加速，误差仅增 **0.4 mm**。 | - 替换原 ViT‑H backbone 为 MobileNet、MobileViT、ConvNeXt、ResNet 等轻量网络 <br> - 三种蒸馏方式（输出层、特征层、混合）实验对比 <br> - 在 **HaMeR‑Lite** 上实现真实‑时间（>30 fps） | 手部姿态捕获、AR/VR、机器人抓取 | 对 **3 大公开手部数据集**（如 RHD、STB）验证，压缩后模型仍保持 SOTA 级别的 **3D 错误** 与 **可视化质量** |
| **83** | **VideoMatGen: PBR Materials through Joint Generative Modeling** | 首个 **视频‑扩散 Transformer** 同时生成 **颜色、粗糙度、金属度、位移** 四种 PBR 材质贴图，直接依据 **几何模型 + 文本描述** 条件化。 | - 专用 **VAE‑style 多模态潜空间** 将四种材质属性压缩至统一潜向量 <br> - 文本‑几何 双重 conditioning <br> - 采用 **双向视频扩散**，实现 **帧间一致** 的材质时序变化 | 3D 内容创作、游戏/AR 资产生成 | 在 **多个公开材质库** 上实现 **高保真度** 与 **帧间一致性**，显著优于单独生成每张贴图的方案 |
| **104** | **World Reconstruction From Inconsistent Views** | 通过 **非刚性对齐 + 逆变形渲染损失** 将视频扩散模型产生的 **跨帧几何不一致** 转化为 **高质量点云** 与 **可编辑 3D 场景**。 | - 使用几何基础模型把每帧提升至像素级点云 <br> - **非刚性迭代 ICP** + 全局优化消除视图漂移 <br> - 通过 **逆变形渲染损失** 引导后期 3D 重建 | 视频扩散模型（如 Stable Video Diffusion）生成的多帧 | 与基线直接点云拼接相比，显著提升 **点云锐度** 与 **结构完整性**，可直接用于 **3D 场景编辑** |
| **119** | **MessyKitchens: Contact‑rich object‑level 3D scene reconstruction** | 首套 **真实厨房** 具 **接触信息** 的 3D 场景数据集，推动 **多物体、物体间非穿透、真实接触** 的建模。 | - 数据集提供 **3D 对象形状、姿态、接触点** <br> - 基于 **SAM‑3D** 的单对象重建框架扩展为 **Multi‑Object Decoder (MOD)** 实现 **联合重建** <br> - 采用 **碰撞约束** 防止渲染中出现穿透 | 机器人抓取、场景理解、AR | 在 **注册精度** 与 **物体间穿透率** 上显著优于之前的数据集与方法，为 **物理感知的3D重建** 设立基准 |
| **137** | **ACE‑LoRA: Graph‑Attentive Context Enhancement for Parameter‑Efficient Adaptation of Medical Vision‑Language Models** | 将 **LoRA** 与 **图注意力上下文增强** 融合，使通用医学 VLM 在 **少量参数** 下仍能捕获 **局部诊断细节**。 | - 在冻结的 CLIP‑like 编码器上插入 **ACE‑HGNN**（高阶图神经网络） <br> - **标签引导的 InfoNCE** 抑制错误负样本 <br> - 仅 0.95 M 可训练参数 | 医学图像分类/分割/检测（多模态） | 在 **5 大医学基准**（胸片、乳腺、眼底等）均获得 **+9~10%** 的宏观准确率提升，兼顾 **零样本可迁移** |

**共性分析**  
- **“少硬件+多模态”** 是趋势：从 1）语音+视频完成手术导航，2）IMU+压力完成全身捕获，3）仅 4 传感实现动作捕获，均展示出 **降低硬件成本、提高部署灵活性** 的潜力。  
- **几何约束**（同胚流、Jacobian、接触约束）被系统化为 **正则项**，显著提升 **拓扑一致性** 与 **物理可行性**。  
- **知识蒸馏/轻量化** 与 **多任务协同学习**（如手部重建、材料生成）成为实现 **实时/移动端** 部署的关键手段。

---

## 三、Vision Transformer 与线性注意力的高效适配  

| # | 论文标题 | 核心贡献 | 方法细节 | 任务与数据 | 关键实验 |
|---|----------|----------|----------|------------|----------|
| **2** | **ViT‑AdaLA: Adapting Vision Transformers with Linear Attention** | 提出 **三阶段适配框架**（Attention Alignment → Feature Alignment → Supervised Fine‑tuning），实现 **软max 注意力 → 线性注意力** 的精确逼近并成功迁移至下游任务。 | - **Attention alignment**：在每层对齐线性注意力的 QKV 分布到原 Softmax 注意力 <br> - **Feature alignment**：使用冻结的软max ViT 作为教师，对线性 ViT 最后一层特征做 KL‑距离约束 <br> - **Supervised FT**：在目标数据上微调 | ImageNet 分类、ADE20K 语义分割等 | 对比同尺度 **线性注意力 ViT**，在 **分类 Top‑1** 提升 **2.3%**，在 **分割 mIoU** 提升 **3.1%**，显著缩减 **显存/计算**（Quadratic→Linear） |
| **115** | **What DINO saw: ALiBi positional encoding reduces positional bias in Vision Transformers** | 发现 **ViT/DINOv2** 在 **位置偏置** 上存在显著问题，提出使用 **ALiBi**（相对位置编码）进行微调即可消除偏差。 | - 系统性 **线性探针** 评估位置偏差 <br> -
