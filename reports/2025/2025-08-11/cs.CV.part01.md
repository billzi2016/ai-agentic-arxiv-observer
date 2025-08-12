# 2025-08-11 · cs.CV · Part 1/1

> 论文数：118 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑11 计算机视觉（cs.CV）每日研究动态报告  
**总篇幅：约 4700 字**（信息密度高，覆盖全部 118 篇论文）

---

## Ⅰ. 本日热点方向概览  

| 序号 | 方向 | 主要技术特点 | 代表性论文 |
|------|------|--------------|------------|
| 1 | **基础模型与跨域/跨模态鲁棒性** | Vision foundation model（DINOv2、ViT）+ 层级/对比学习 → 域漂移、内部域泛化 | [1]、[6]、[12]、[13] |
| 2 | **多模态扩散模型（Diffusion Transformers）与编辑/生成** | MM‑DiT 统一注意力、Prompt‑based 编辑、少步/多视角编辑、4D 内容生成 | [2]、[11]、[19]、[25]、[34]、[38]、[55]、[71]、[104] |
| 3 | **医学影像与健康诊断** | 细粒度分割、去标识化、噪声标签学习、异常检测、解释型检测 | [3]、[5]、[6]、[9]、[15]、[23]、[36]、[48]、[49]、[79] |
| 4 | **3D 内容生成、重建与渲染** | 4D Gaussian Splatting、局部自回归、动态高斯、动态图谱记忆 | [11]、[18]、[30]、[31]、[64]、[76]、[88]、[100]、[105] |
| 5 | **视觉语言模型（VLM）适配、解释与安全** | Test‑time adaptation cache、LayerNorm 微调、解释框架、输出重定向 | [12]、[13]、[50]、[114] |
| 6 | **虚拟试穿、图像合成、Occlusion 控制** | 训练‑free 渲染、结构先验、动态 Gaussian、LoRA‑MoE | [4]、[25]、[27]、[61]、[70] |
| 7 | **AI 安全、可信与防御** | 深度伪造检测解释、主动防御持久化、隐私保护、Jailbreak 评估 | [16]、[42]、[68]、[71]、[89]、[115]、[116] |
| 8 | **轻量化与高效模型** | GAPNet、SAGOnline、CBDES MoE、Grouped Speculative Decoding | [14]、[52]、[34]、[73]、[100] |
| 9 | **新数据集与标注方法** | UniSVG、PBD5K、DoorDet、RSVLM‑QA、Tex80M、TriReWeight | [37]、[43]、[31]、[65]、[117]、[33] |
|10 | **其他创新** | 零样本学习（Proto‑Guided Curriculum）、强化学习驱动、时序建模、元学习 | [39]、[40]、[45]、[56]、[57]、[78]、[98] |

> **核心趋势**：  
> 1）**Foundation Model + 专业层级结构** 成为跨域、跨模态鲁棒性的首选范式。  
> 2）**Diffusion Transformers**（MM‑DiT、DiT 系列）已取代 U‑Net，成为图像/视频编辑、4D 内容生成的主流骨干。  
> 3）**Test‑time Adaptation（TTA）** 与 **Cache‑Based 动态更新** 在 VLM 零样本场景中展现出显著提升。  
> 4）**解释性/安全性**（如 DF‑P2E、VISOR、Two‑Stage Deepfake 防御）在实际部署需求驱动下快速成熟。  
> 5）**轻量化/边缘部署**（GAPNet、CBDES MoE、SAGOnline）正从学术走向工业落地。  
> 6）**大规模、跨域数据集**（UniSVG、PBD5K、Tex80M）继续为模型预训练提供新标尺。

---

## Ⅱ. 方向细分与代表性工作

### 1️⃣ 基础模型与跨域/跨模态鲁棒性  

| 论文 | 核心贡献 | 方法亮点 | 实验场景 |
|------|----------|----------|----------|
| **[1] Mitigating Domain Drift in Multi Species Segmentation with DINOv2** | 将 **DINOv2** 作为特征骨干，结合层级税onomic 推断，实现 herbicide 试验中多物种、跨季节、跨设备、跨传感器的稳健分割。 | - 采用 **hierarchical inference**，在细粒度分类失效时仍能给出科/类层级的有意义预测  <br>- 在德国/西班牙 2018‑2020 数据上 F1 从 0.52→0.87，极端 shift（无人机）仍保持 0.44 vs 0.14。 | 多国（德/西/美）田间实验、2023 年新季节/设备、2024 年无人机航拍。 |
| **[6] Domain Generalization of Pathological Image Segmentation** | 提出 **WSI‑level聚类 + Patch‑level 对比学习**，只用单医院内部数据即可捕获患者、组织厚度等内部域漂移。 | - WSI‑level 特征聚类生成伪“域标签”。<br>- 两阶段对比学习（WSI‑level → Patch‑level）显著压缩跨域特征间距。 | 病理切片，跨中心（医院）无额外标注。 |
| **[12] Adaptive Cache Enhancement for Test‑Time Adaptation of Vision‑Language Models** | **ACE** 动态缓存：为每一类别维护高置信度/低熵样本，阈值随 **零样本统计** 自适应更新。 | - 动态类‑特定阈值 + EMA + exploration‑augmented 更新。<br>- 兼容 CLIP、BLIP 等任意 VLM。 | 15 个 OOD 基准，平均提升 3%+。 |
| **[13] Exploiting Layer Normalization Fine‑tuning in Visual Transformer Foundation Models** | 发现 **LayerNorm 参数漂移** 能反映源‑目标域差异，提出 **FSR**（Fine‑tuning Shift Ratio） 与 **λ** 负相关的 **rescaling** 机制。 | - 只调 LayerNorm → 参数量极小；<br>- 在自然图 & 病理图 ID/OD 场景均提升。 | ResNet‑ViT、自然/病理数据。 |

> **共性**：均围绕 **预训练大模型**（ViT/DINOv2/CLIP）在 **缺乏跨域标注** 的情况下，通过 **结构化推理**、**对比学习**、**自适应缓存** 或 **层级参数调节** 使模型在 **真实部署** 中保持高鲁棒性。  

> **差异**：  
> - [1] 侧重 **层级生物学先验**（科、目、属）。  
> - [6] 利用 **WSI 内部聚类** 捕获内部变异。  
> - [12] 通过 **缓存策略** 在 **TTA** 场景提升零样本适配。  
> - [13] 只调 **LayerNorm**，提供轻量化微调方案。  

---

### 2️⃣ 多模态扩散模型（Diffusion Transformers）与编辑/生成  

| 论文 | 核心贡献 | 方法亮点 | 关键实验 |
|------|----------|----------|----------|
| **[2] Exploring Multimodal Diffusion Transformers for Enhanced Prompt‑based Image
