# 2026-02-10 · cs.CV · Part 1/1

> 论文数：109 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑10 cs.CV 当日研究动态报告**  
（共 109 篇论文，全文基于摘要撰写，未进行任何推断或增补）

---

## 一、全局热点概览

| 序号 | 研究方向 | 代表性技术/关键词 | 关键趋势 |
|------|----------|-------------------|----------|
| 1 | 医学影像版权与防护 | **X‑Mark**、**OSI**、**AGMark** | 以 **样本特定、条件化噪声、黑盒验证** 为核心的水印/防伪技术快速成熟，已从自然图像扩展到高分辨率医学影像。 |
| 2 | 可解释/弱监督医学图像诊断 | **GAFR‑Net**、**Deep Modeling & Interpretation**、**WeakSupCon**、**Equilibrium Contrastive Learning (ECL)** | 通过 **图注意力 + 模糊规则**、**多任务一致性正则**、**对抗噪声鲁棒的对比学习**，实现有限标注下的高准确率与可解释性。 |
| 3 | 域适应、跨模态与少样本学习 | **Impact of DA**, **Bridging the Modality Gap in Roadside LiDAR**, **Singpath‑VL**, **LARA‑V**, **K‑Sort Eval**, **ArtifactLens** | **任务向量+层感知**、**Vision‑Language模型 (VLM) 零样本/少样本迁移** 成为通用解决方案；同时出现 **训练‑免费** 评估与检测框架。 |
| 4 | 3‑D 重建、体积推断与几何生成 | **Single‑Slice‑to‑3D (SAM‑3D benchmark)**、**Look‑Ahead / Look‑Back Flows**、**Stroke3D**, **Faster‑GS**, **CompSplat**, **ERGO** | 受 **Diffusion‑based Flow Matching** 与 **Gaussian Splatting** 的驱动，**单视角 → 体积**、**高速迭代优化**、**压缩感知** 成为热点；但仍受 **深度歧义 / 视角漂移** 限制。 |
| 5 | 大模型安全（幻觉、校准、评估） | **Attention‑to‑details**, **Scalpel**, **SAKED**, **SchröMind**, **AGMark**, **K‑Sort Eval**, **ArtifactLens** | 采用 **注意力‑引导、几何约束、后验校正、可解释抽象层** 多维手段，系统化抑制 **LVLM 幻觉**，并提供 **高效、可信的评估**。 |
| 6 | 轻量化/硬件适配与能效 | **LARV**, **AdaTSQ**, **IDPruner**, **From Lightweight CNNs to SpikeNets**, **Energy‑Efficient Fast Object Detection**, **BabyMamba‑HAR** | **层‑感知缩放、时序‑敏感量化、视觉令牌稀疏、稀疏脉冲网络** 等方法显著降低功耗，使 CV 模型在边缘/IoT 上可部署。 |
| 7️⃣ | 新数据集与基准 | **Fine‑T2I**, **MieDB‑100k**, **SciFlow‑Bench**, **UVP Scoping Review + Index**, **SceneChain‑12k**, **RVMS‑Bench**, **ARk**, **PMMA**, **PMMA**, **PMMA** | 为 **文本‑图像微调、技术图表解析、视觉污染、跨域检索、轮椅检测** 等提供了 **大规模、开放、结构化** 的基准，推动了跨任务统一评估的趋势。 |

> **非专业读者科普**：  
> - **水印**是给图像“隐形签名”，只有拥有秘钥的模型才能辨认；  
> - **幻觉**指模型在生成文字时“凭空捏造”与图片不符的信息；  
> - **Gaussian Splatting**是一种把 3‑D 场景拆成无数小高斯体的表示，计算更快、渲染更真实；  
> - **Domain Adaptation (DA)**就是让在一种数据上训练好的模型，快速适应另一种数据分布。  

---

## 二、医学影像方向（共 18 篇）

### 2.1 数据版权与防护
| 论文 | 核心贡献 | 方法亮点 | 应用场景 |
|------|----------|----------|----------|
| **X‑Mark** (1) | 首个 **针对胸片的样本特定、干净标签 water‑mark**，实现 100% 检测率、误报率下降 12% | 条件 U‑Net 生成显著区域内微扰；拉普拉斯正则实现 **尺度不变**；黑盒模型行为特征检测 | 医院、科研机构的医学影像数据所有权保护 |
| **OSI** (21) | **一次反演** 提取 **Gaussian Shading** 型水印，速度提升 20×、容量翻倍 | 将水印抽取转化为二分类学习，微调自扩散模型 | 快速追溯生成式医学图像（如合成 CT） |

### 2.2 可解释诊断与弱监督学习
| 论文 | 目标 | 创新点 | 实验结果 |
|------|------|--------|----------|
| **GAFR‑Net** (3) | 乳腺癌组织切片分类 | **图注意力 + 可微分模糊规则** 构建人类可读 “IF‑THEN” 诊断逻辑 | 在 BreakHis、Mini‑DDSM、ICIAR2018 上均优于 SOTA（跨放大倍率） |
| **Deep Modeling & Interpretation** (4) | 膀胱癌图像分类 & 解释性 | 13 种最新 **CNN / ViT** 大模型全评估，加入 **GradCAM++** 与 **Test‑time Aug** | ConvNext 精度约 60%（泛化差），ViT 校准更好，未出现“一刀切”解决方案 |
| **WeakSupCon** (19) | 病理切片 patch 表征学习 | **弱监督对比学习** 融入 bag‑level 病理标签，无需伪标签 | 在 BreakHis、Mini‑DDSM 等数据集上提升 MIL 效果，优于自监督对比学习 |
| **Equilibrium Contrastive Learning (ECL)** (22) | 长尾/不平衡医学图像分类 | 同时对 **类均值 & 分类器** 做几何对齐，平衡 **类原型** 贡献 | 在 ISIC‑2019、LCCT 两医学长尾数据集上领先 SOTA 超 2%+ |

### 2.3 半监督 & 多任务协同
| 论文 | 方法 | 关键技术 | 结果 |
|------|------|----------|------|
| **DBiSL** (7) | **双向协同学习** 的全可微分半监督框架 | 将 **伪标签 + 不确定性估计** 融入四大 SSL 组件 | 在两个 3‑D 医学分割基准实现 SOTA，提供统一 SSL 设计思路 |
| **Fully Differentiable Bidirectional Dual‑Task Synergistic Learning** (7) | 同上（更侧重双向交叉） | 将 **回归 ↔ 分割** 的交互实现在线化 | 同上 |

### 2.4 域适应、跨模态与少样本
| 论文 | 研究点 | 主要发现 |
|------|--------|----------|
| **Impact of DA** (6
