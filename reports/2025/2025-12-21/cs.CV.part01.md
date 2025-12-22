# 2025-12-21 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑21 cs.CV 每日研究动态报告  

**总览**  
本日共收录 43 篇计算机视觉（cs.CV）最新预印本，涵盖 **多源迁移学习、医学影像、跨模态大模型、三维重建与几何推理、动作与视频理解、可解释性/公平性、安全与隐私、轻量化/高效推理** 等多个热点方向。下面按照主题对工作进行系统梳理，先给出每一大类的共性趋势，再逐篇说明核心贡献、方法细节、实验数据与亮点。

---

## 1. 热点方向概览  

| 方向 | 代表性工作 | 主要技术创新 | 典型实验/数据集 |
|------|------------|--------------|------------------|
| **多源/跨域迁移 & 鲁棒性** | (1) Hierarchical Bayesian Framework for Multisource Domain Adaptation；(11) Adversarial Robustness in Zero‑Shot Learning；(14) SmartSight；(32) VDC | 层次贝叶斯先验、对抗攻击新型概念级别扰动、基于时序注意力塌陷的无训练成本抑幻方法、基于验证支配性的 hallucination 纠正 | Daily‑DA RGB 视频（多域人体动作）、常用 ZSL Benchmarks、VRIPT‑HAL、VideoMMMU |
| **医学影像与临床决策** | (2) MEDALIGN、(4) Hybrid CNN‑Transformer for PAS，(16) brat，(20) Breast Cancer Recurrence MIL，(34) Brain‑Gen，(43) CNN‑Malaria + SHAP/LIME | 对齐蒸馏 + CLIP、CNN‑ViT 融合、跨视图报告对齐 transformer、Multiple‑Instance Learning、EEG‑→‑图像扩散、可解释性 XAI | Daily‑DA、1 133 例 MRI、80 000 例 MRI‑报告、210 例乳腺切片、公开 EEG/Stimulus 数据 |
| **跨模态大模型（MLLM / LVLM）** | (3) OpenView, (6) Restore‑R1, (7) Text2Graph VPR, (8) PTTA, (13) PMPGuard, (21) M³‑Verse, (24) InSight‑o3, (28) ICAC, (30) TempoMoE, (33) EchoMotion, (38) CrashChat, (40) FiNDR, (41) Δ‑LLaVA | OOV‑VQA 数据生成管线、强化学习+LLM 视觉反馈、文本‑图谱 VPR、纯文本动画生成、噪声伪匹配检索、跨时空状态理解基准、通用视觉搜索、音频‑视频跨模态控制、节拍‑MoE、双模态运动‑视频扩散、交通事故多任务分析、词表‑自由细粒度识别、低秩视觉投影 | OpenView‑Dataset、OpenView‑Bench、MS‑COCO、Oxford RobotCar、MSLS、AMLID、M³‑Verse、RC‑VQA等 |
| **三维重建、几何推理与姿态估计** | (4) PAS Hybrid CNN‑ViT、(10) GPERT、(12) SplatBright、(17) Video‑Transformer for Multi‑view Geometry、(18) EcoSplat、(29) Eff‑GRot、(5) Commercial Vehicle Braking、(22) AMLID | 3D‑DenseNet + Vision‑Transformer、几何‑光度事件分支、物理光照‑Gaussian Splatting、视频 Transformer 直接迁移到光流/立体、可控 Gaussian 计数、单帧旋转预测、SIFT‑Trajectory+CAN‑CAN、RGB+LWIR 多光谱标注 | 1 133 MRI、Real‑world Event 数据集、公共 3DGS 基准、KITTI / Sintel、AMLID（12 078 张 RGB‑LWIR） |
| **动作/视频理解与生成** | (26) CAN、(21) M³‑Verse、(23) MAG、(31) FedVideoMAE、(14) SmartSight、(32) VDC、(28) ICAC、(30) TempoMoE、(33) EchoMotion | 多尺度时空注意力、跨状态多视角基准、记忆‑压缩‑生成框架、联邦自监督 + DP‑SGD、时序注意力塌陷抑幻、音频条件 3D 注意力、节拍‑MoE、双模态运动‑视频扩散 | Something‑Something V1/V2、Diving48、Kinetics‑400、UCF101、RWF‑2000、VRIPT‑HAL、VideoMMMU、HuMoVe |
| **可解释性、偏差检测与安全** | (35) VizDefender、(36) DeX、(39) OSCAR、(43) CNN‑Malaria+XAI、(34) Brain‑Gen、(25) IPCV、(41) Δ‑LLaVA | 水印定位 + LLM 意图推断、跨模态反事实解释、像素‑空间快捷学习量化、SHAP/LIME 可解释性、EEG‑→‑潜空间聚类、信息保持压缩、低秩视觉投影 | CelebA、CheXpert、ADNI、公开医学图像、RN‑3DGS、MS‑COCO |
| **轻量化/高效推理** | (15) AsyncDiff、(25) IPCV、(27) MaskFocus、(29) Eff‑GRot、(41) Δ‑LLaVA、(42) TCFormer | 异步时间步条件、邻域重建 + 注意力稳定、关键步 RL 优化、一次性旋转预测、低秩投影 + 专化 Transformer、5 M 参数 Counting Transformer | SD3.5、Flux、ImageNet‑1K、KITTI、COCO、ShanghaiTech、UCF‑QNRF |
| **新数据集与基准** | (22) AMLID、(21) M³‑Verse、(13) PMPGuard、(24) O3‑Bench、(9) EEG‑Style、(37) Medieval Docs、(12) SplatBright synthetic、(8) PTTA animation | 多光谱地雷、跨状态视频、遥感图文伪匹配、通用视觉搜索、EEG‑→‑图像、拉丁手稿、低光‑3D‑Gaussian、动画‑文本对 | 12 078 张 RGB‑LWIR、270 场景 2 932 问、RSICD/RSITMD/RS5M、15 000+ 手稿页、1 000+ 动画片段 |

---

## 2. 代表性工作深度解读  

### 2.1 多源域适应的层次贝叶斯框架 (Paper [1])  
- **核心贡献**：首次将 **层次贝叶斯模型** 引入 **多源域适应（MDA）** 的预训练阶段，利用不同源域分布相似性作为先验，对所有源模型共享隐变量进行联合优化。  
- **方法要点**：  
  1. 对每个源域建立独立的参数分布 \( \theta_s \)。  
  2. 引入全局超参数 \( \phi \) 表征源域间的相似性（高斯层次先验）。  
  3. 通过变分推断最大化 **ELBO**，实现端到端的预训练。  
- **实验**：在 **Daily‑DA RGB**（多域人体动作）上，与最新 MDA 方法相比提升 **17.29%** 的识别准确率，证明贝叶斯先验对跨域特征共享的显著促进。  

### 2.2 医学大视觉‑语言模型的对齐蒸馏 (Paper [2])  
- **问题**：Med‑LVLM 常出现 **幻觉**，源于视觉特征学习不足和注意力对关键诊断区域的错位。  
- **方法**：  
  - **MEDALIGN** 将一个 **领域专用 CLIP** 的对齐知识蒸馏到目标 Med‑LVLM。  
  - 两个蒸馏损失：① **空间感知视觉对齐 loss**（基于 token‑level 相似度矩阵），② **注意力对齐 loss**（引导注意力聚焦诊断区域）。  
- **结果**：在 **医学报告生成** 与 **医学 VQA** 基准上，BLEU、ROUGE、VQA 正确率均有 **3–8%** 提升；可视化注意力热图显示模型更加聚焦病灶部位。  

### 2.3 OpenView：跨视角（Out‑of‑View）VQA (Paper [3])  
- **创新**：首个系统级研究 **OOV**（视野外）视觉理解，针对全景图像生成 **多选 VQA**。  
- **技术路线**：四阶段管线 —— 1）全景采集 → 2）自由视角切片 → 3）基于自监督语言模型生成多选题目 → 4）构建 **OpenView‑Bench**（答案+推理链）。  
- **规模**：合成 **OpenView‑Dataset** 包含数万条高质量问答，覆盖真实世界多场景全景。  
- **性能**：在多模型（GPT‑4V、LLaVA‑13B 等）微调后，答案选择准确率从 **48.6%** 提升至 **64.1%**，推理链可解释性显著增强。  

### 2.4 混合 CNN‑Transformer 的 PAS 检测 (Paper [4])  
- **任务**：利用 **3D MRI** 自动诊断 **Placenta Accreta Spectrum（PAS）**。  
- **模型**：  
  - **3D DenseNet‑121** 捕获局部体素特征。  
  - **3D Vision Transformer (ViT)** 捕获全局空间上下文。  
  - 两者特征在 **特征拼接 + 全连接** 层融合。  
- **数据**：1 133 例 MRI 体积（多中心回顾性数据），独立测试集上 **84.3%** 的平均准确率，优于所有对比的单一 CNN、单一 ViT 结构。  

### 2.5 商业车辆刹车优化的 SIFT‑Trajectory 方法 (Paper [5])  
- **场景**：低速 “零速刹车” 误触发，源于 CAN 信号不准。  
- **系统**：在 **NVIDIA Jetson AGX Xavier** 上运行，利用盲区相机连续帧，通过 **自适应 CLAHE‑增强 SIFT** + **KNN‑RANSAC** 匹配，构建 **5‑帧滑动窗口** 的轨迹位移统计。  
- **创新**：双阈值状态决策矩阵 + OBD‑II 动态 ROI。  
- **结果**：在 32 454 段视频（1 852 辆车）中，静止检测 F1=99.96%，运动检测 F1=97.78%；实际部署后 **误刹车率下降 89%**，紧急刹车成功率 100%。  

### 2.6 Restore‑R1：强化学习驱动的高效图像修复 (Paper [6])  
- **瓶颈**：传统 LLM‑驱动的修复在 **工具调用回滚** 与 **迭代搜索** 上效率低。  
- **方案**：把修复过程建模为 **马尔科夫决策过程**，强化学习 **policy optimization** 决策每一步要调用的工具（去噪、去雾、去雨等），奖励由 **多模态 LLM** 提供的 **感知反馈**（对比文本描述与图像质量）。  
- **特性**：在 **无标签** 环境下训练（不需要 degradation 标签），推理时仅执行 **确定性工具序列**，显著削减推理时间。  
- **实验**：在多种混合降解基准（噪声+模糊+雨）上，与 SOTA 同类方法的 **Full‑Reference** 指标持平，在 **No‑Reference** 指标上领先 **5–12%**。  

### 2.7 Text2Graph V
