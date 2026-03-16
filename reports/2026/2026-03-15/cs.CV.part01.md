# 2026-03-15 · cs.CV · Part 1/1

> 论文数：81 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑15 cs.CV 每日研究动态报告  

**总览**  
本日共收录 81 篇 cs.CV（计算机视觉）论文，主题横跨 **生成模型‑扩散、跨模态大语言模型（MLLM）安全与适应、医学影像诊断、三维重建与场景理解、视频理解与交互、传感器融合与任务专用融合、鲁棒性/安全/适应性、以及新数据集/基准** 等热点方向。下面按技术脉络分块梳理，每一块先概述共性趋势，再列出代表性工作及其创新亮点，力求完整覆盖每篇论文的核心贡献、方法要点、实验对象或潜在应用场景。

---

## 1️⃣ 生成模型 & 扩散（Diffusion）新进展  

### 1.1 一步生成 vs. 多步扩散的公平基准  
- **[3] “Setting‑Matched and Semantics‑Scaled Benchmarking of One‑Step Generative Models …”**  
  - 对 8 种“一步”模型（MeanFlow、Improved MeanFlow、SoFlow）与多步基线（RAE、Scale‑RAE、Stable Diffusion 3.5、FLUX.1）在 **ImageNet‑val、ImageNet‑V2、reLAIONet（自建 OOD 数据集）** 进行统一评估。  
  - 揭示 **Classifier‑Free Guidance（CFG）** 在少步 regime 下会出现 **FID 改善但文本‑图像对齐下降** 的现象，提出 **csFID / psFID** 与 **csIS / psIS** 两套**语义加权**评估指标，以区分视觉质量与语义对齐的权衡。  

- **共性趋势**：一步模型的 **推理成本** 明显更低，但评测必须统一 **采样步数** 与 **CFG**，否则误导结论。该工作提供了公开的 **reLAIONet** OOD 基准，后续研究可直接对标。

### 1.2 生成模型的检测与安全  
- **[12] “FIND: A Simple yet Effective Baseline for Diffusion‑Generated Image Detection”**  
  - 通过 **在真实图像上加入高斯噪声** 创建合成“伪生成”样本，使用 **二分类网络** 替代繁琐的 **重建误差** 检测方式。  
  - 在 **GenImage** 基准上提升 **11.7%** 检测性能，且推理 **126×** 加速。  

- **[43] “PixelREPA: Representation Alignment for Just Image Transformers”**  
  - 发现 **Representation Alignment (REPA)** 对 **Just‑Image‑Transformer (JiT)** 失效的原因是 **信息不对称**（高维图像空间 vs. 低维语义目标）。  
  - 提出 **PixelREPA**：对齐目标进行 **像素级变换** 并用 **Masked Transformer Adapter** 强化对齐，显著提升 **FID** 与 **Inception Score**，并加速收敛。  

- **[75] “Spectrum Matching: a Unified Perspective for Superior Diffusability in Latent Diffusion”**  
  - 提出 **Spectrum Matching** 理论：潜在空间的 **功率谱** 需要 **平坦**（Encoding Spectrum Matching）并保持 **解码时的频谱对应**（Decoding Spectrum Matching）。  
  - 在 **CelebA** 与 **ImageNet** 上验证此假设可提升扩散生成质量。  

### 1.3 多模态/条件生成的突破  

| 论文 | 关键技术 | 任务/数据 |
|------|----------|-----------|
| **[9] ChArtist** | 基于 **Diffusion Transformer (DiT)**，引入 **Skeleton‑based spatial control** 与 **Subject‑driven control**；采用 **Spatially Gated Attention** | 自动生成 **图表‑图片** 融合的 **pictorial charts**（30k 对齐数据） |
| **[16] CamLit** | 单一 **Video Diffusion** 同时控制 **相机轨迹** 与 **环境光**；输出 **novel‑view + relit + albedo** 帧 | 单张输入图像 → 多视角、光照可变视频 |
| **[21] DiFlowDubber** | **离散流匹配 (Discrete Flow Matching)** + 两阶段训练：零‑shot TTS + **Content‑Consistent Temporal Adaptation**；实现 **口型同步** 与 **表情‑语音对应** | 视频配音（双语、表情对应） |
| **[30] 4D Synchronized Fields** | **Gaussian splatting** + **对象‑分解运动** + **语言‑条件化场**；实现 **统一几何‑运动‑语义** 表示，并支持 **open‑vocabulary 时态查询** | 4D 场景 reconstruction（HyperNeRF） |
| **[34] Early Failure Detection & Intervention in Video Diffusion** | **Real‑time Inspection (RI)** 将潜在转为 **中间视频预览**，用 **文本‑视频对齐 scorer** 快速判断失败；若失败则执行 **分层早退出干预** | 大模型 **CogVideoX‑5B** 与 **Wan2.1‑1.3B** 生成的 480p/49‑frame 视频 |
| **[37] AvatarForcing** | **一‑步流式扩散**，使用 **局部‑未来滑动窗口**，并加入 **双锚点 (style / temporal)** 强化 **连续流**；通过 **两阶段蒸馏** 获得 **实时 34 ms/帧** 生成 | 实时 **talking avatar**（1.3 B 参数） |
| **[61] Dark‑Matter Cluster Mapping** | 训练 **Diffusion prior** 在 **DarkClusters‑15k**（15k 对应质量‑光度图）上，结合 **弱/强透镜约束** 进行 **物理驱动的质量重建** | 天文学：星系团质量图像重建 |
| **[65] LatSearch** | **Latent Reward‑Guided Search**：在去噪轨迹上插入 **中间奖励模型**（质量、运动、对齐），实现 **Resampling + Pruning**；显著提升 **VBench‑2.0** 生成质量 | 视频扩散模型（Wan2.1） |

**共性趋势**  
- **多条件、跨模态控制**（相机、光照、文本、语义）正从独立模块向 **单一统一 Diffusion** 框架汇聚。  
- **实时/低延迟**（AvatarForcing、CamLit）与 **轻量化推理** 成为实际部署的关键。  
- **安全/检测**（FIND、PixelREPA、Spectrum Matching）和 **评估诊断工具**（csFID/psFID、RI）共同推动生成模型的 **可解释性** 与 **可信度**。

---

## 2️⃣ 跨模态大语言模型（MLLM）与视觉‑语言安全/适应  

### 2.1 注意力分散与感知退化  
- **[2] “Deeper Thought, Weaker Aim”**  
  - 通过分析 **多步推理** 中视觉注意力在 **VQA** 任务的 **分散与漂移**，提出 **视觉区域引导注意力 (VRGA)**：基于 **信息熵‑聚焦准则** 选取视觉头并 **重加权**，实现 **无训练** 的注意力校正。  
  - 在视觉定位与推理准确率上取得显著提升，并提供 **可解释的注意力热图**。

### 2.2 安全提示与结构化压缩  
- **[11] “Safety‑Potential Pruning”**  
  - 观察到安全提示只激活 **稀疏子网络**，提出 **Safety‑Potential Pruning**：一次性剪枝 **低响应权重**，放大 **安全相关激活**，无需重新训练。  
  - 在 3 种 VLM 架构与 3 种 jailbreak 基准上，攻击成功率下降 **最高 22%**，保持正常任务性能。  

- **[68] “ASAP: Attention‑Shift‑Aware Pruning”**  
  - 针对 **LVLM** 的 **注意力
