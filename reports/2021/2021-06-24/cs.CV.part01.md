# 2021-06-24 · cs.CV · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑06‑24 cs.CV 每日研究动态报告  

**全文概览**  
本报告对 2021 年 6 月 24 日在 arXiv cs.CV 类别（共 46 篇）发表的论文进行系统梳理。按照研究主题划分为八大热点方向，逐篇提炼核心贡献、技术要点、实验设置与应用场景，并在每个方向内先概括共性，再对各篇工作进行差异化说明。报告面向 **非专业读者**，在保持严格忠实原文信息的前提下，提供通俗的解释和科研价值评估。

---

## 1. 多模态感知与融合  

### 1.1 方向概述  
近年来，**视觉‑语言‑声音**等多模态信息的联合建模成为提升认知系统鲁棒性的关键。该方向的共性在于：

| 关键技术 | 常见策略 | 典型任务 |
| -------- | -------- | -------- |
| **跨模态特征对齐**（Transformer、Cross‑Attention） | 采用预训练大模型（如 VinVL）或多任务学习，将不同模态映射到统一语义空间 | VQA、语音‑手语、视觉‑语言检索 |
| **对抗训练 / 生成式对齐** | 引入判别器或生成器，提高跨模态一致性或对抗鲁棒性 | VQA 对抗鲁棒、深度‑DoF 生成 |
| **多传感器融合**（LiDAR + 相机、光谱） | 在特征层或决策层进行层级融合，或使用几何约束 | 自动驾驶 3D 检测、行星 UAV 定位 |

### 1.2 代表性工作  

| 编号 | 题目 | 关键创新 | 任务 & 数据 | 实验亮点 |
| ---- | ---- | -------- | ------------ | -------- |
| **[8] Towards Automatic Speech to Sign Language Generation** | 首次在 **连续语音 → 手语** 端到端任务上使用 **多任务 Transformer**，辅以 **跨模态判别器** 和 **语音‑文本** 辅助任务。 | - 直接从自然语音生成手语姿势序列；<br>- 收集并公开 **印度手语** 数据集（包含语音、文字、手语视频）。 | 语音 → 手语姿态生成；对比基线表明优势。 |
| **[23] A Transformer‑based Cross‑modal Fusion Model with Adversarial Training for VQA Challenge 2021** | 基于 **VinVL** 的视觉‑语言融合模型加入 **对抗训练**，提升在 **VQAv2** 上的鲁棒性。 | 通过 FGSM‑style 攻击增强模型稳健性，加入两项实现技巧（数据增强、学习率调度），最终取得 **76.72%** 的测试集准确率。 |
| **[24] Unsupervised Learning of Depth and Depth‑of‑Field Effect from Natural Images with Aperture Rendering GANs** | 将 **光圈渲染** 融入 **GAN**，利用焦点线索在无标注图像上学习 **深度 + DoF**，并提出 **DoF 混合学习** 与 **中心焦点先验** 两大技巧。 | 无监督学习，适用于 **花、鸟、面部** 等自然图片；可迁移至其他 3D 表示学习 GAN。 |
| **[35] Handling Data Heterogeneity with Generative Replay in Collaborative Learning for Medical Imaging** | 在 **协同学习**（多机构去中心化训练）中引入 **生成式回放**：辅助的 **生成对抗网络** 汇聚各客户端的知识，缓解数据分布不均。 | 对糖尿病视网膜病变分类和骨龄预测任务均显著提升（分别 +4.88% 和 ‑49.8% MAE）。 |
| **[36] GaussiGAN: Controllable Image Synthesis with 3D Gaussians from Unposed Silhouettes** | 用 **自监督 3D anisotropic Gaussians** 表示对象，配合 **透视相机模型** 与 **每幅图像的变换**，在仅有 **未标定多视图遮罩** 的情况下实现高质量 3D 重建与图像合成。 |
| **[40] Video Swin Transformer** | 将 **Swin‑Transformer** 的局部窗口注意力迁移到 **时空**，实现 **局部性 inductive bias**，显著提升视频动作识别效率（Kinetics‑400 Top‑1 84.9%），预训练数据与模型规模仅约 1/20。 |
| **[41] DnS: Distill‑and‑Select for Efficient and Accurate Video Indexing and Retrieval** | 采用 **教师–学生蒸馏** + **选择网络**，在不同检索需求间动态分配轻量或重型学生模型，实现 **20× 加速、240× 存储压缩**，且检索精度几乎不降。 |

### 1.3 趋势与启示  

1. **跨模态对齐的统一框架**：Transformer 已成为默认的跨模态骨干网络，未来可能围绕 **预训练统一模型（如 CLIP）** 进一步提升少量标注任务的表现。  
2. **对抗与生成式技术的结合**：对抗训练在 VQA、深度‑DoF 等任务中被证明能提升鲁棒性，预示着 **生成‑判别双向协同** 将在多模态学习中更普遍。  
3. **协同学习中的生成式回放**：在数据隐私受限的医疗场景，**生成对抗回放** 为跨机构模型共享提供了新思路，值得关注其在大规模跨域医学影像中的扩展。  

---

## 2. 文本感知与图像文字处理  

### 2.1 方向概述  
文本在自然场景中的检测、定位与消除是 OCR 与增强现实的核心。2021‑06‑24 章节的论文主要围绕 **任意形状文本检测**（[2]）、**文本去除**（[22]）和 **文本信息抽取**（[13]）展开，呈现以下共性：

- **两阶段 / 多阶段** 设计：粗定位 → 精细几何/语义提炼。  
- **几何感知模块**：如 **GeoAlign**、**FOX**、**RegionMS**，用于将不规则文字框转化为统一表示。  
- **关键‑值匹配** 方式（VIE）或 **注意力驱动**（深度伪造检测）来提升对细粒度信息的捕获。  

### 2.2 代表性工作  

| 编号 | 题目 | 创新点 | 任务 & 数据 | 实验亮点 |
| ---- | ---- | ----- | ------------ | -------- |
| **[2] All You Need is a Second Look: Towards Arbitrary‑Shaped Text Detection** | 提出 **NASK**（Need A Second looK），由 **TIS**（第一阶段实例分割）+ **GeoAlign**+**FOX**（第二阶段几何属性提取）构成，实现 **粗‑细两层检测**。<br>引入 **GSCA**（Group Spatial‑Channel Attention）提升特征表达。 | 任意形状文本检测（Total‑Text、SCUT‑CTW1500、ICDAR 2015） | 在三大基准上均超过最新 SOTA。 |
| **[22] PERT: A Progressively Region‑based Network for Scene Text Removal** | 首创 **RegionMS**（Region‑based Modification Strategy）显式指引去除，仅对 **文本区域** 进行修改；采用 **多阶段平衡去除**，每步均匀推进去除过程。 | 场景文字去除（不需要对背景进行全局修改） | 在不使用对抗损失的前提下，达到 **71 FPS**，参数下降 25%，显著超越已有方法。 |
| **[13] MatchVIE: Exploiting Match Relevancy between Entities for Visual Information Extraction** | 将 VIE（视觉信息抽取）建模为 **键‑值匹配图神经网络**，利用 **Num2Vec** 处理数值不稳定性，侧重 **实体间相关性** 而非单独分类。 | 文档图像（发票、收据）信息抽取 | 在公开数据集上显著超越传统序列标注／多模态分类基线。 |
| **[10] Detection of Deepfake Videos Using Long Distance Attention** | 针对 **细粒度伪造检测**，提出 **长距离注意力**（Long Distance Attention）在空间和时间维度生成 **全局感受视野的注意力图**，提升对微小伪造痕迹的捕获。 | Deepfake 视频二分类 | 在多个公开数据集上实现 SOTA，验证长距离注意力对细粒度定位的有效性。 |

### 2.3 趋势与启示  

- **从单阶段到多阶段**：文本检测与去除均倾向于 **粗‑细层级**，以降低单网络对尺度变化的敏感性。  
- **显式几何约束**：GeoAlign、FOX、RegionMS 等模块通过 **几何变换或目标感知的局部修改**，显著提升不规则文字的定位与去除质量。  
- **跨任务迁移**：MatchVIE 的键‑值匹配思路在 VIE 与 **表格结构化** 等任务中具备迁移潜力；同样的 **注意力机制** 也被用于 Deepfake 检测，显示出跨任务、跨模态的通用价值。  

---

## 3. 视频理解、超分辨与生成  

### 3.1 方向概述  
视频数据的 **时空建模** 与 **高效渲染** 在自动驾驶、AR/VR 与内容检索等场景需求旺盛。2021‑06‑24 章节出现以下共性技术趋势：

| 技术关键词 | 应用场景 | 典型实现 |
| ---------- | -------- | -------- |
| **长时跨尺度自参照**（Long‑term self‑exemplars） | Video 超分辨 | [7] |
| **Transformer‑based 端到端预测** | 视频未来帧生成 | [32] |
| **局部窗口注意力**（Swin） | 视频动作识别 | [40] |
| **Hybrid 渲染 + 超分辨** | Monte‑Carlo 渲染加速 | [9] |
| **知识蒸馏 + 动态选择** | 大规模视频检索 | [41] |
| **高维 NeRF**（HyperNeRF） | 动态场景渲染 | [39] |

### 3.2 代表性工作  

| 编号 | 题目 | 创新点 | 任务 & 数据 | 实验亮点 |
| ---- | ---- | ----- | ------------ | -------- |
| **[7] Video Super‑Resolution with Long‑Term Self‑Exemplars** | 引入 **跨帧跨尺度自参照**（long‑term cross‑scale aggregation），并配备 **多参考对齐模块**，充分利用远距离帧的相似补丁。 | 视频 SR（CarCam、Waymo Open） | 超越最新 SOTA，展示长距自参照在细节恢复中的优势。 |
| **[32] FitVid: Overfitting in Pixel‑Level Video Prediction** | 将 **参数利用率** 作为突破口，设计 **FitVid** 使模型在常见视频预测基准上 **严重过拟合**（但不产生过拟合灾难），并通过 **图像增强** 缓解。 | 视频帧预测（4 个基准） | 在所有评测指标上均刷新 SOTA，证明“适度过拟合”对高质量预测的重要性。 |
| **[40] Video Swin Transformer** | 将 **Swin‑Transformer** 的窗口注意力扩展到时空，保持局部感受野，兼顾 **更小模型/更少预训练** 与 **高精度**（Kinetics‑400 Top‑1 84.9%）。 | 视频动作识别 | 以约 1/20 的预训练数据量与 1/3 模型规模实现 SOTA。 |
| **[9] Fast Monte Carlo Rendering via Multi‑Resolution Sampling** | 结合 **低分辨率‑高采样** 与 **高分辨率‑低采样** 两个渲染结果，利用 **深度 CNN 超分辨** 把两者融合为等效高采样渲染，显著提升速度。 | Monte‑Carlo 渲染去噪 | 在自建 BCR 与 Gharbi 数据集上更快且保持高质量，优于最先进去噪方法。 |
| **[41] DnS: Distill‑and‑Select for Efficient and Accurate Video Indexing and Retrieval** | **蒸馏+选择器**：从强教师网络蒸馏出多个轻量学生，**Selector** 在推理时为每段视频挑选最合适的学生，实现 **性能‑效率可调**。 | 大规模视频检索（5 个公开数据集） | 在保持与教师相近的 mAP 情况下实现 20× 加速、240× 存储压缩。 |
| **[39] HyperNeRF: A Higher‑Dimensional Representation for Topologically Varying Neural Radiance Fields** | 将 **NeRF** 嵌入 **更高维超空间**，通过 **切片** 表示每个时间瞬间，实现对 **拓扑变化**（如物体分裂/合并）的自然建模。 | 动态场景插值 & 新视角合成 | 相比 Nerfies 在插值误差降低 4.1%，新视角 LPIPS 降 8.6%。 |

### 3.3 趋势与启示  

1. **跨时空长程信息利用**（自参照、长距离注意力）已成为提升视频 SR 与伪造检测的关键手段。  
2. **局部性建模**（窗口注意力、Hybrid 渲染）在保证 **计算效率** 的同时，仍能保持或提升精度，预示未来视频 Transformer 将继续融合 **卷积式局部感受野**。  
3. **
