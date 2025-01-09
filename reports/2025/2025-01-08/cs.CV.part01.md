# 2025-01-08 · cs.CV · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑08 cs.CV 日度研究动态报告**  
（共61篇论文）  

---

## Ⅰ．总体概览

本日的 arXiv 投稿集中体现了 **“高效感知‑生成‑多模态”** 三大技术趋势：

1. **模型压缩与数据蒸馏**——通过蒸馏、量化、稀疏化、弹性专家等手段，在保持或提升下游性能的前提下降低存储、计算和能源消耗。  
2. **多模态视觉‑语言大模型（VLM/MLLM）** 的“轻量化‑对齐‑自适应微调”成为热点，尤其在**自动驾驶、医学影像、视频理解**等特定场景的迁移学习中表现突出。  
3. **生成模型的高效训练／推理**（Diffusion、Gaussian Splatting、Mamba、Transformer‑Linear化）以及**真实世界噪声建模**（低光、Spike Camera、光学‑雷达融合）正推动从“科研原型”向“工业落地”快速转型。  

以下章节对每个热点方向进行详细梳理，先概括共性技术要点，再逐篇阐释核心贡献、实验设置和创新点。所有专有名词、模型名称、数据集名称均保留原文。

---

## Ⅱ．热点方向一：模型压缩、蒸馏与高效推理  

### 1. 共性技术脉络
- **目标**：在资源受限的嵌入式平台或大规模推理服务中，压缩模型体积、降低 FLOPs、减少能耗，同时保持（或提升）任务精度。  
- **核心手段**  
  - **生成式数据蒸馏**（Paper 1）通过 **self‑knowledge distillation** 与 **logit 标准化** 对齐，实现更精准的 synthetic‑data 分布匹配。  
  - **结构化稀疏 + 量化**（Paper 4）针对 LiDAR + 相机 3D 检测，引入 **semi‑structured pattern pruning** 与 **混合量化**，在 Jetson Orin Nano 上实现 5×+的压缩与近 2× 的能耗降低。  
  - **分布感知量化**（Paper 11）针对 **text‑to‑image diffusion**，提出 **Distribution‑aware Group Quantization (DGQ)**，在保持跨模态对齐的前提下实现 < 8 bit 量化，无需额外微调。  
  - **统一自适应压缩**（Paper 14）将 **latent subset selection** 与 **task‑specific delta‑tuning** 结合，兼顾 **人类感知** 与 **多任务机器视觉**（检测、分割等）。  
  - **通用编码 (UG‑ICM)**（Paper 31）使用 **CLIP** 对比监督，训练 **自监督** 编码器，单比特流即可在解码时分别满足 **人类观感** 与 **机器分析** 的需求。  
  - **训练效率提升**（Paper 47）提出 **Token Routing for Efficient Architecture‑agnostic Diffusion Training (TREAD)**，通过“早层 token 直接路由至深层”实现 **14×‑37×** 的收敛加速，同时提升 FID。  

### 2. 单篇亮点

| 编号 | 题目 | 关键技术 | 实验平台/数据 | 主要成果 |
|------|------|----------|---------------|----------|
| **1** | *Generative Dataset Distillation Based on Self‑knowledge Distillation* | 生成式蒸馏 + self‑KD；Logits 标准化 | 多种视觉分类基准（CIFAR‑10/100、ImageNet‑sub） | 最高 2.4% 准确率提升，超过现有 SOTA |
| **4** | *UPAQ: A Framework for Real‑Time and Energy‑Efficient 3D Object Detection in Autonomous Vehicles* | 半结构化 pattern pruning + mixed‑precision quantization | Jetson Orin Nano；PointPillar、SMOKE | 5.62× / 5.13× 参数压缩；1.97× / 1.86× 推理加速；2× 能耗下降 |
| **11** | *DGQ: Distribution‑Aware Group Quantization for Text‑to‑Image Diffusion Models* | 像素/通道 outlier 识别 + Prompt‑specific 对数量化 | MS‑COCO、PartiPrompts | 首次实现 4‑bit 量化，图片质量 & 文本对齐无显著下降 |
| **14** | *An Efficient Adaptive Compression Method for Human Perception and Machine Vision Tasks* | 自适应 latent 子集 + 参数‑efficient Delta‑tuning | VOC2007、COCO、UCF101、DAVIS等多任务 | 同时提升 1.5‑2× 机器任务 mAP，保持 PSNR/SSIM 人类感知 |
| **31** | *Unified Coding for Both Human Perception and Generalized Machine Analytics with CLIP Supervision* | CLIP 全局‑局部对照监督 + 条件解码 | 4 万+ 图像（COCO、ImageNet） | 单比特流在 12 项未见任务上均提升 3‑7% |
| **47** | *TREAD: Token Routing for Efficient Architecture‑agnostic Diffusion Training* | Token‑level路由；适配 Transformer、State‑Space (Mamba) | ImageNet‑256；Class‑conditional | 训练 400 K 步收敛至 FID 2.09（有条件），相较 DiT 加速 14‑37× |

**趋势洞察**：  
- **自监督 + 对齐** 成为压缩的“安全网”，即在压缩/量化时加入 **语义/跨模态对齐约束**（Logits 标准化、CLIP 对比、Prompt‑specific 量化），显著降低精度回落。  
- **跨任务/跨模态自适应**（Paper 14、31）显示，压缩体系正向 **统一编码** 方向发展，一个比特流可同时服务多种下游任务，降低数据管理成本。  

---

## Ⅲ．热点方向二：低光、噪声与跨域图像增强  

### 1. 共性技术脉络
- **目标**：提升 **下游识别/分割模型** 在现实噪声（低光、光学‑雷达混合、Spike Camera）条件下的鲁棒性，且不必须重新训练下游网络。  
- **主要手段**  
  - **全局‑像素双模块**（Paper 3）分别调节整体亮度与像素细节，实现 **前端可插拔** 的增强滤波。  
  - **光学‑雷达协同转移**（Paper 7）利用 **知识蒸馏 + 信息调节机制 (IRM)**，在云遮挡与 SAR 双模态下实现跨域特征平衡。  
  - **Spike Camera + CLIP 文本辅导**（Paper 25）通过 **SpikeCLIP** 融合场景文字描述，实现低光噪声下的 **无配对监督** 重建。  
  **压缩** 与 **噪声建模** 两大方向在同一天出现交叉，说明社区已意识到 **感知前端的质量直接决定高层任务性能**。  

### 2. 单篇亮点

| 编号 | 题目 | 创新点 | 数据/评测 | 关键结果 |
|------|------|--------|-----------|----------|
| **3** | *Recognition‑Oriented Low‑Light Image Enhancement based on Global and Pixelwise Optimization* | Global 亮度/色彩平衡 + Pixelwise 细粒度特征调节；可直接作为 **前端滤波** 进入已有模型 | Low‑light 版 ImageNet、COCO；使用预训练 ResNet‑50、YOLOv5 | 对预训练模型 mAP 提升 4‑7%，且无需再训练 |
| **7** | *Enhancing Scene Classification in Cloudy Image Scenarios* | **协同转移 + 信息调节机制**，自动平衡光学与 SAR 信息的贡献 | LRSC 数据集（模拟+真实云遮挡） | 在云遮挡场景下 Top‑1 提升 5.2%，显著优于仅使用 SAR |
| **25** | *Rethinking High‑speed Image Reconstruction Framework with Spike Camera* | **SpikeCLIP**：文本描述 + 未配对高质量图像做对齐监督；克服合成‑真实域差距 | 实际低光 Spike 数据 U‑CALTECH、U‑CIFAR | 纹理细节提升 1.8 dB PSNR；对下游目标检测 AP 提升 3% |
| **35** | *FatesGS: Fast and Accurate Sparse‑View Surface Reconstruction using Gaussian Splatting with Depth‑Feature Consistency* | 引入 **单视图深度排序 + 多视图特征一致性**，在极稀疏视角下仍保持表面完整性 | DTU / BlendedMVS（2‑5 视） | 速度提升 60‑200×，误差下降 30% |
| **48** | *GaussianVideo: Efficient Video Representation via Hierarchical Gaussian Splatting* | **层次化 Gaussian‑splats + Neural‑ODE 相机轨迹**，实现 **显存 < 2 GB** 的 30 fps 渲染 | 高速体育、低光摄像等 8 部视频 | 与 NeRF‑based 方法相比，PSNR 提升 0.9 dB，训练/推理时间降低 70% |
| **55** | *Tuning‑Free Long Video Generation via Global‑Local Collaborative Diffusion* | **全局‑局部协同去噪 + 噪声重初始化**，实现 **无需微调** 的长视频生成 | 长视频 (30‑120 s) 对比 DreamFusion、Make‑It‑Video | 时序一致性提升 12%（LPIPS），多样性提升 8% |

**趋势洞察**：  
- **前端增强 + 目标感知** 的“分离式”设计（如 Paper 3）正逐渐成为 **模型无关的标准插件**，适配范围从分类、检测到分割。  
- **跨模态信息调节**（Paper 7）以及 **文本‑视觉对齐**（Paper 25）展示了 **“语义先验”** 正向低光/噪声恢复提供有价值的约束。  

---

## Ⅵ．热点方向三：多模态大模型（VLM/MLLM）与轻量化微调  

### 1. 共性技术脉络
- **大模型体量猛增** → 参数高效微调（PEFT）与 **弹性专家** 成为关键。  
- **任务适配** 通过 **Prompt / Adapter / Register** 等小规模可学习模块实现；同时 **跨任务共享** （如 TADFormer、Eve、SVP） 常见。  
- **鲁棒/开放‑领域对齐**：在线高斯适配（OGA）与 **自监督 OTTA**、**跨模态对齐增强**（SVP、CoLVA） 把 **零样本/少样本** 能力推向新高度。  

### 2. 代表性工作（按子方向归类）

#### 2.1 参数高效微调（PEFT）  
| 编号 | 题目 | 方法 | 关键创新 | 评测 |
|------|------|------|----------|------|
| **9** | *TADFormer : Task‑Adaptive Dynamic Transformer* | **Task‑aware Prompting + Dynamic Task Filter (DTF)** | 根据输入上下文动态生成 task‑specific 参数；显著压缩至 **1/8** 全模型参数 | PASCAL‑Context 多任务 (分割/深度/边界) 提升 2.5% mIoU |
| **12** | *Eve: Efficient Multimodal Vision Language Models with Elastic Visual Experts* | 多层 **Elastic Visual Expert** 与 **语言保持** | 在 1.8 B 参数下超越 7 B LLaVA‑1.5；多任务统一训练 | VLM‑Bench 68.87%（SOTA） |
| **30** | *Feedback‑Driven Vision‑Language Alignment with Minimal Human Supervision* | **SVP**：小量手动选图 + self‑caption + grounding 反馈 | 只用 0.5 % 标注图像，即可在 6 项任务上提升 10‑14% | 小模型 (ViT‑B) 与大模型（Flamingo‑80B）差距缩小至 1× |
| **49** | *Leveraging Registers in Vision Transformers for Robust Adaptation* | **Register Token** + CLS 合并平均池化 | 对 OOD 场景提升 2‑4% top‑1，异常检测误报降低 2‑3% | ViT‑B/ViT‑L 多数据集验证 |

#### 2.2 在线/测试时自适应（OTTA）  
| 编号 | 题目 | 方法 | 关键点 | 成效 |
|------|------|------|--------|------|
| **16** | *Online Gaussian Test‑Time Adaptation of Vision‑Language Models* | **OGA**：视特征高斯建模 + MAP 估计，固定超参 | 与 Few‑Shot 结合提升显著；提出 **ETA** 评估指标 | 大多数基准比 SOTA 提升 1‑3% |
| **42** | *Test‑Time Optimization for Domain Adaptive Open Vocabulary Segmentation* | 自监督像素级目标函数 + 多嵌入文本学习 | 在专业域 OVSS（医学、遥感）实现 **+27% mIoU** | Plug‑and‑play 与 CLIP‑based SegFormer 组合 |

#### 2
