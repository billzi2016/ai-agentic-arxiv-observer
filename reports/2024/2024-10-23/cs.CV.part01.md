# 2024-10-23 · cs.CV · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑10‑23 cs.CV 日度研究动态报告  
（共 57 篇论文，全文基于摘要原文撰写，未增添任何未出现的信息）

---

### 1. 当日热点方向概览  

| 序号 | 热点方向 | 关键技术 | 代表性论文（首次出现） |
|------|----------|----------|-----------------------|
| 1 | **医‑患隐私保护与多模态医学影像学习** | 个性化联邦学习（pFL）、可学习 Prompt、Dempster‑Shafer 不确定性量化、跨模态自监督、医学图像分割/问答 | ① *Which Client is Reliable?*、⑤ *SRA*、⑧ *Double Banking…*、⑭ *Surgical Scene Segmentation…*、⑲ *Gaze‑Assisted Medical Image Segmentation* |
| 2 | **扩散模型驱动的生成与恢复** | Diffusion Prior + MAP 推断、噪声精度自适应、概念增量学习（CIDM）、自监督扩散增强（DDA）、自适应时间步采样（AdaDiffSR、VR‑Splatting） | ⑥ *Diffusion Priors…*、⑨ *How to Continually Adapt…*、⑪ *Towards Effective Data‑Free Knowledge Distillation…*、⑬ *MIA‑DPO*、⑳ *AdaDiffSR*、⑳⑥ *VR‑Splatting* |
| 3 | **开放词汇/零样本感知** | 大规模开放词汇多目标追踪基准（OVT‑B）、Open‑Vocabulary Detection/Tracking、实体‑中心 CLIP、跨模态注意力对齐 | ⑦ *OVT‑B*、⑭ *EntityCLIP*、⑭ *Vision‑Language Tuning (ADEM‑VL)*、⑯ *YOLO‑Vehicle‑Pro* |
| 4 | **高效 3D 重建 & 渲染** | 3‑D Gaussian Splatting、NeRF‑加速、姿态敏感空间压缩、Hybrid foveated 渲染、4‑D Occupancy 生成 | ③ *PLGS*、⑱ *Efficient Neural Implicit Representation for 3D Human Reconstruction*、⑲ *HumanAvatar*、⑳⑥ *VR‑Splatting*、⑳⑧ *DynamicCity*、⑳⑦ *FreeVS* |
| 5 | **鲁棒性 / 安全 / 对抗** | 实时武器检测、对抗补丁真实世界评估、异常检测、AI 模型的卸载（Unlearning） | ⑤７ *Real‑Time Weapon Detection…*、⑤６ *Breaking the Illusion…*、④１ *Real time anomalies detection on video*、④３ *CLEAR* |
| 6 | **新基准/大规模数据集** | Plant Camouflage、Housekeeping‑CCD、PlantCamo、KhmerST、AVHBench、WorldSimBench、UnCLe、OVT‑B、CLEAR 等 | ⑩ *PlantCamo*、④ *HCDN*、⑤４ *KhmerST*、⑤５ *AVHBench*、④５ *WorldSimBench*、④６ *UnCLe* |
| 7 | **边缘/云‑端协同 & 实时部署** | 云‑边协同、轻量化模型、自动化渲染管线 | ⑯ *YOLO‑Vehicle‑Pro*、③２ *Blendify*、⑧ *AgenticIR*、⑨ *ROCKET‑1* |

> **科普提示**：  
> - **联邦学习（Federated Learning）** 让多方在不共享原始数据的前提下共同训练模型，适用于医院等对隐私有严格要求的场景。  
> - **Diffusion Model** 是一种通过逐步去噪来生成图像的生成模型，近年来被用于超分辨率、去噪、图像编辑等任务。  
> - **Open‑Vocabulary** 意味着模型能够识别/跟踪从未在训练集中出现过的类别，常借助大规模语言模型提供的语义支持。  
> - **NeRF / 3DGS** 属于“神经渲染”技术，前者质量高但慢，后者速度快但对标注噪声更敏感。

---

### 2. 代表性工作详细解读（按方向组织）

#### 2.1 医疗影像隐私、可靠性与多模态学习  

| 论文 | 任务 | 方法亮点 | 实验/数据 | 备注 |
|------|------|----------|-----------|------|
| **[1] Which Client is Reliable?** | 医疗视觉问答（VQA） | ① 将 **可学习 Prompt** 融入 Transformer，省去大规模计算；② 使用 **Dempster‑Shafer 证据理论** 量化不确定性，提升模型可靠性；③ “最大似然估计” 的跨客户端通信平衡准确率与不确定性 | 在多家医院（真实医学图像）上验证，展示了在不泄露隐私的前提下提升 VQA 性能 | 首个面向 **医学 VQA** 的可靠性‑联邦学习框架 |
| **[5] SRA** | 病理图像自监督预训练 | 提出 **Stain Reconstruction Augmentation (SRA)** 专为组织染色特性设计；结合 **MoCo v3** 与额外对比损失，形成 **SRA‑MoCo v3** | 在多个下游病理任务（分类、检索）上均超越标准 MoCo v3，且在数据量相同的情况下接近使用更大数据集预训练的模型 | 证明 **医学专属增强** 能显著提升自监督学习效果 |
| **[8] Double Banking on Knowledge** | 多模态半监督医学分割（2–4 种模态） | - **全模态统一网络**（任意数量模态均可输入）<br>- 两个可学习 “Bank”： **Modality‑Level Modulation Bank (MLMB)** 捕捉模态特定信息， **Modality‑Level Prototype Bank (MLPB)** 捕捉模态不变特征<br>- **Modality Prototype Contrastive Learning (MPCL)** 更新 Bank<br>- **Modality Adaptive Weighting (MAW)** 动态平衡不同模态学习速率<br>- **Dual Consistency** (图像层 & 特征层) 替代生成式伪标签 | 在 2‑to‑4 模态分割任务上（3 大公开数据集）超越 SOTA 半监督方法 | 解决了 **模态数目不固定**、**模态内部差异** 两大痛点 |
| **[12] Bridging the Gaps** | 半监督表情识别 (FER) | ① 大规模 **人脸识别** 数据预训练人脸重建模型，学习几何与表情区域特征；② 两阶段微调在标注稀缺的 FER 数据上；③ 基于 **IoU** 的 **Mixup** 数据增强，真实/虚拟图像权重随人脸匹配度自适应 | 在 **RAF‑DB、AffectNet、FERPlus** 上，仅使用 5%–25% 标注数据即可接近全监督 SOTA，显著提升数据利用率 | 跨任务迁移（FR → FER）展示了 **未标注大数据** 的价值 |
| **[34] Addressing Asynchronicity** | 多模态临床预测（EHR + CXR） | 使用 **潜在扩散模型** 生成 **个体化最新 CXR**（以历史 CXR 与时间序列 EHR 为条件），解决图像时效性不同步问题 | 在 **MIMIC** 数据集上，对比基线模型显著提升预测准确率 | 首个将 **扩散生成** 用于跨模态同步的临床任务 |
| **[35] Gaze‑Assisted Medical Image Segmentation** | 半监督医学分割 | 将 **人类视线（gaze）** 作为交互提示喂入 **MedSAM**（Segment Anything in Medical Images），通过 **gaze‑guided prompt** 微调 | 在 **WORD** 数据库（120 例 CT）上，Dice 分别为 85.8%（nnUNetV2）/86.7%（ResUNet）/81.7%（原 MedSAM）/90.5%（gaze‑MedSAM），后者领先所有对手 | 创新地把 **人类注意** 融入自动分割流程，提供了低成本交互式标注思路 |

> **趋势**：医‑患数据隐私仍是核心瓶颈，**Prompt‑based 联邦学习**、**跨模态自监督** 与 **个体化生成** 成为突破口。

#### 2.2 扩散模型的生成与恢复新范式  

| 论文 | 任务 | 创新点 | 实验表现 |
|------|------|--------|----------|
| **[6] Diffusion Priors for Variational Likelihood Estimation and Image Denoising** | 真实噪声去噪 | - **自适应似然估计**：独立、非同分布似然 + 噪声精度先验<br>- **变分贝叶斯** 动态推断噪声精度<br>- **局部高斯卷积** 校正噪声方差<br>- 结合 **MAP** 解在逆扩散过程中迭代 | 在多套真实噪声数据集上优于现有 diffusion‑based 方法，代码已开源 |
| **[9] How to Continually Adapt Text‑to‑Image Diffusion Models** | 概念增量学习（定制化） | - **概念巩固损失 + 弹性权重聚合** 防止旧概念遗忘<br>- **上下文可控合成**：利用区域特征与噪声估计在用户条件下调节图像上下文 | 在多种定制化任务上优于现有 CDM，显著降低 **catastrophic forgetting** |
| **[11] Towards Effective Data‑Free Knowledge Distillation via Diverse Diffusion Augmentation** | 数据无依赖知识蒸馏 | - 将 **Diffusion 模型** 作为 *后处理* 对合成数据进行自监督多样化增强（DDA）<br>- **余弦相似度过滤** 保证增强样本不偏离原数据分布 | 在 CIFAR‑10/100、Tiny‑ImageNet 上超过所有最新 DFKD 方法 |
| **[13] MIA‑DPO** | 多图像视觉
