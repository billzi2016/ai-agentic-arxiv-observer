# 2023-12-04 · cs.CV · Part 1/1

> 论文数：121 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑12‑04 计算机视觉（cs.CV）每日研究动态报告**  
*共 121 篇论文（第 1/1 部分），以下内容全部基于作者提供的标题与摘要，严格遵循原文信息，未进行任何捏造或推断。*  

---

## 一、热点概览  

| 主题 | 关键词 | 主要趋势 |
|------|--------|----------|
| **跨模态基础模型** | CLIP、LVLM、语言‑视觉对齐、Prompt‑tuning | 大规模对齐模型（CLIP、DINOv2）正被重新组织以支持 **密集预测、零样本分类、跨模态检索**，并通过 **自监督/轻微微调** 实现高效迁移。 |
| **扩散模型的全场景渗透** | Diffusion、DDPM、Latent Diffusion、控制、领域扩展 | 从 **生成式图像**、**图像编辑**、**深度估计**、**异常检测** 到 **视频编辑**，扩散模型被融合进任务专用网络或与传统端到端模型进行 **集成学习**。 |
| **3D 重建与稠密表示** | NeRF、Gaussian Splatting、3D Gaussians、Occupancy、SLAM | **Gaussian‑Splatting** 体系迅速发展（GaussianHead、GaussianAvatars、GPS‑Gaussian、SC‑GS），与 **NeRF**、**稀疏点云**、**体素占据** 结合，实现 **实时渲染** 与 **多视图编辑**。 |
| **人本感知与通用模型** | Human‑Centric, HOI, Pose, Avatar | “**Hulk**” 与 “**APE**” 等统一框架尝试把 **2D/3D/骨架/语言** 多模态任务统一为 **模态翻译**，显著提升 **跨任务零样本** 能力。 |
| **视频理解与时序推理** | LLM‑Video, TimeChat, Action‑conditioned Prompt | 大语言模型（LLM）被用于 **长视频理解**、**动作识别** 与 **跨模态生成**，体现从 **帧级特征** 向 **时间感知** 的迁移。 |
| **安全、风险与鲁棒性** | RiskBench, Adversarial Patch, Unlearning, OOD | 新的 **风险识别基准**、**跨模态对抗补丁** 与 **自学习未学习** 方法陆续出现，表明 **视觉系统安全性** 正受到前所未有的关注。 |
| **医疗/灾害/环境视觉** | Building‑Damage, CXR, Cryo‑EM, Flood‑VQA | 通过 **基础模型**（Grounding DINO、SAM、CLIP）实现 **无标注建筑损毁检测**、**医学影像诊断**、**灾害评估**，突出 **低标注成本** 与 **跨域适应** 的需求。 |
| **自监督/高效训练** | SparseFormer, Mixed Barlow Twins, DiffiT, DINO‑v2 | 以 **稀疏 token**、**特征混合**、**大模型微调** 为核心的训练技巧持续优化 **算力/标注** 的瓶颈。 |

---

## 二、跨模态基础模型与大语言模型（LLM）推动的视觉突破  

### 1. 传统 CLIP 的新生与扩展  

| 论文 | 关键技术 | 任务 & 实验 |
|------|----------|-------------|
| **[5] SCLIP** | 引入 **Correlative Self‑Attention (CSA)**，仅替换 CLIP 最后一层自注意力并复用查询/键/值投影矩阵，实现 **零样本语义分割**（mIoU 38.2%）| 在 8 个分割基准上显著超越 CLIP 原始（14.1%）和 SOTA（33.9%）。 |
| **[10] CLAMP** | 使用 **对比图文匹配目标**（同 CLIP）对大型语言模型进行轻微微调，实现 **图像分类** 零样本性能提升 13% | 在多模态 LLM（如 MiniGPT‑4）上显著超越专用 CLIP。 |
| **[25] LSA** | **Likelihood‑Aware Semantic Alignment**：离线高斯采样 + 双向 Prompt
