# 2024-04-10 · cs.CV · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑04‑10 cs.CV 每日研究动态报告  
**文献数量：70 篇**（第 1/1 部分）  

---

## Ⅰ 热点方向概览  

| 序号 | 主要研究方向 | 代表性子主题 |
|------|--------------|--------------|
| 1 | **扩散（Diffusion）生成模型** | 高效训练、NSFW 内容抑制、交叉模态编辑、细粒度颜色/结构控制、拖拽编辑、场景布局编辑、3D 生成等 |
| 2 | **多模态融合 / 数据同化** | Score‑based Latent Assimilation、文档伪造检测、跨光谱人像再识别、双目/单目 3D 目标检测、跨视角异常检测、开放词汇映射 |
| 3 | **视觉‑语言大模型（VLLM/LLM）** | LLaMA → 视觉（iLLaMA）、高分辨率文档助手（HRVDA）、情感常识推理、跨域适配、知识引导外科室建模 |
| 4 | **3D 重建、点云处理与稀疏感知** | 低分辨率 LiDAR → 稠密点云、贝叶斯 NeRF、稀疏点‑到‑稠密云、无标注点云完成、稀疏查询‑驱动端到端自动驾驶 |
| 5 | **医学影像与临床辅助** | 医疗报告短语定位与可视化、无监督可见‑红外 ReID、连续学习医学多标签、半监督医学分割、胎儿脑超声标准面检测 |
| 6 | **安全防伪与攻击检测** | 文档呈现攻击（DPAD）、视频形变攻击检测（V‑MAD）、图像质量指标对抗防御、对抗性拖拽编辑、防止 NSFW 生成 |
| 7 | **新颖损失函数与训练技巧** | CPG Loss（语义分割梯度）、Beta Mixture Model 伪标签修正、稀疏全局匹配 VFI、边缘细化的 Asymmetric Blending、基于 ADMM 的子空间聚类 |
| 8 | **大规模/跨数据集训练与通用化** | Multi‑Camera 3D 检测的弱‑强诱导、统一开放词汇映射（O2V‑Mapping）、多模态大模型的微调（HRVDA、BRAVE） |

---

## Ⅱ 生成式模型与扩散模型的最新进展  

### 1. 训练效率与数值求解  
- **[1] Efficient Denoising using Score Embedding in Score‑based Diffusion Models**  
  - 通过在 **Fokker‑Planck 方程** 上数值求解提前得到 **score**（梯度对数密度），将其 **嵌入图像**，再在 **slice Wasserstein 距离** 条件下进行训练。实现 **训练 epoch 大幅削减**，并且 **所需图像数量显著下降**。实验表明在保持生成质量的情况下，训练速度提升明显。  

### 2. 内容安全与 NSFW 防护  
- **[4] SafeGen**  
  - 采用 **文本无关的显式视觉屏蔽**，在扩散模型内部消除 **色情视觉表征**，从根源阻挡对抗性提示。四个数据集和大规模用户调研显示 **99.4 %** 的色情内容被成功移除，且对正常图像质量几乎无影响，优于 8 种基线。  
- **[61] GoodDrag**  
  - 通过 **AlDD（Alternating drag‑denoise）** 框架在扩散采样中交替执行 **拖拽** 与 **去噪**，并引入 **运动监督** 以保留原始特征。提供了 **Drag100** 数据集与 **Dragging Accuracy Index**、**Gemini Score** 两项评测指标，实验验证在视觉保真度和编辑稳定性上均居领先。  

### 3. 文本‑驱动的细粒度控制  
- **[22] Tuning‑Free Adaptive Style Incorporation (ASI)**  
  - 提出 **Siamese Cross‑Attention (SiCA)** 将单通道注意力分成 **内容** 与 **风格** 双轨；再用 **AdaBlending** 在特征层面完成结构一致的风格迁移。对比传统“prompt‑拼接”方式在结构保真度上提升显著。  
- **[56] Move Anything with Layered Scene Diffusion**  
  - 在 **Diffusion 采样期间** 同步对 **不同空间层** 进行去噪，实现 **移动、缩放、克隆、层级风格编辑** 等操作。无需额外训练，兼容任何文本‑图像扩散模型，推理时间 < 1 s。  

### 4. 多模态信息注入  
- **[10] SpikeNVS**  
  - 将 **Spike Camera**（神经形态相机）捕获的 **spike 流** 视作纹理真值，引入 **Texture‑from‑Spike (TfS) loss**，在 **NeRF** 与 **3D Gaussian Splatting** 的新视点合成中提升细节保真度。提供真实的 **spike‑RGB** 数据集，证明在合成质量上优于基于事件相机的方案。  
- **[29] Fine color guidance in diffusion models**  
  - 重写 **guidance 方程**，在整个扩散过程中保持 **高幅度颜色引导**，实现 **不需要微调** 即可对生成图像的全局色彩进行精确控制。随后将该颜色引导用于 **极低比特率图像压缩**，显著提升压缩后图像的真实感与细节。  

### 5. 3D 场景的扩散生成  
- **[33] DreamScene360**  
  - 使用 2D 扩散模型生成 **全景图**，随后通过 **Gaussian Splatting** 将其提升为 **360° 3D 场景**。关键在于 **单视角深度对齐 → 点云 → 3D Gaussian 中心** 的闭环优化，以及 **语义/几何约束** 对不可见区域的补全。  
- **[58] RealmDreamer**  
  - 通过 **2D inpainting diffusion** 为未知区域提供低方差监督，结合 **深度 diffusion** 进行几何蒸馏，实现 **单图或单文本** 生成高质量 3D 场景，实验表明在用户调查中偏好率 88‑95 %。  

### 6. 低资源 3D 生成与点云补全  
- **[20] ComPC**  
  - 在 **测试时** 利用 **2D 预训练 diffusion** 的 **Gaussian Splatting** 推断，实现 **零训练** 的点云补全。包括 **Partial Gaussian Initialization**、**Zero‑shot Fractal Completion** 与 **Point Cloud Extraction** 三大技术，显著优于传统类别‑受限的补全方法。  
- **[25] UDiFF**  
  - 首次在 **unsigned distance fields (UDFs)** 上做 **Wavelet‑Diffusion**，通过 **数据驱动学习的最优小波变换** 将 UDF 表示压缩至频域，能够生成 **开口表面**（如树枝、布料）并支持文本条件。  

---

## Ⅲ 多模态融合、数据同化与跨域感知  

### 1. 跨模态数据同化（地球系统）  
- **[3] Deep Generative Data Assimilation in Multimodal Setting (SLAMS)**  
  - 将 **Score‑based diffusion** 与 **物理模型同化** 融合，使用 **卫星遥感影像 + 地面站观测** 对 **垂直温度剖面** 进行 **全局校准**。在低分辨率、噪声、稀疏数据环境下仍保持鲁棒性，首次在真实数据上展示 **深度生成同化** 的可行性。  

### 2. 文档伪造（DPAD）与法医痕迹  
- **[2] Multi‑modal Document Presentation Attack Detection With Forensics Trace Disentanglement (MMDT)**  
  - 通过 **自监督分离‑再合成网络** 提取 **再捕获痕迹**，并在 **Transformer 骨干** 中加入 **多模态适配层** 融合 **RGB** 与 **痕迹特征**。在三个基准数据集上实现 **显著领先**，且可视化证明对不同文档布局的适应性。  

### 3. 可见‑红外跨光谱 ReID  
- **[5] Unsupervised Visible‑Infrared ReID via Pseudo‑label Correction and Modality‑level Alignment (PRAISE)**  
  - 引入 **Beta Mixture Model** 对 **伪标签噪声** 做概率估计并加入 **感知项** 进行对比学习；随后构造 **可见‑红外配对潜在特征**，对两模态的 **标记函数** 进行对齐，实现 **跨模态身份判别** 与 **模态不变性**。实验在两大基准上超过所有无监督方法。  

### 4. 多摄像头 3D 检测（Scale‑BEV）  
- **[8] Scaling Multi‑Camera 3D Object Detection through Weak‑to‑Strong Eliciting**  
  - 采用 **弱‑强专家**（在不同子集上微调的专家）学习 **单目退化感知**，再通过 **复合蒸馏** 融合 **2D 基础模型** 与 **任务特定信息**；并提出 **数据集合并策略** 解决摄像头数量/参数不一致问题。实验在多数据集联合训练基准上实现 **显著提升**。  

### 5. 开放词汇 3D 场景映射  
- **[23] O2V‑Mapping: Online Open‑Vocabulary Mapping with Neural Implicit Representation**  
  - 采用 **体素‑语言 + 体素‑几何特征** 构建 **开放词汇场**，支持 **局部在线更新**；使用 **基础分割模型** 提取 **对象级语言特征**，并通过 **空间自适应体素调整** 与 **多视图权重选择** 保持 **视角一致性**。实验在 **4D‑OR** 数据集上超越现有 SOTA。  

### 6. 立体匹配与几何细节保留  
- **[24] MoCha‑Stereo**  
  - 引入 **Motif Channel Correlation Volume (MCCV)** 捕获特征通道中的 **几何结构**；并通过 **Reconstruction Error Motif Penalty (REMP)** 融合 **误差频谱** 对 **全分辨率视差** 进行细化。公开测试在 **KITTI‑2015/2012** 领跑。  

### 7. 多标签医学持续学习  
- **[26] Multi‑Label Continual Learning for the Medical Domain: A Novel Benchmark**  
  -
