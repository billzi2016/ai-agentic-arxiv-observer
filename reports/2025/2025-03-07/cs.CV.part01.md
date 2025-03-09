# 2025-03-07 · cs.CV · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑07 cs.CV 研究动态报告**  
（共57篇论文，约 12,000 字）  

---

## Ⅰ. 本日热点方向概览  

| 热点方向 | 论文数量 | 关键技术关键词 |
|----------|----------|----------------|
| **3D Gaussian Splatting（3DGS）与动态/多模态场景建模** | 9 | 场景外推、遮挡消除、运动模糊、联合 2D/3D、可编辑几何、任务驱动语义映射 |
| **扩散模型（Diffusion）加速、质量提升与安全防护** | 6 | Gradient‑Optimized Cache、Classifier‑Free Guidance、EMA、量化、反扩散、视频‑DiT |
| **多模态视觉‑语言（VLM）评估、偏见、推理与生成** | 9 | 同质性偏见、链式思考、跨模态记忆、统一奖励模型、集体裁判、合成视角 |
| **自监督/特征匹配与新型表示（2D/3D）** | 5 | EDM、HexPlane、空间上下文正样本、概念正交化、概念解耦 |
| **医学影像/生物信息学** | 6 | CAD 重建、OCT 衰减检测、心脏超声、视网膜 OCT、病灶隐蔽检测、分割不确定性 |
| **图像隐写、压缩与安全** | 4 | SMILENet、CASP、QArtSR、Anti‑Diffusion |
| **视频生成、修复、姿态估计与异常检测** | 8 | 视频‑Diffusion、Stereo Any Video、VideoPainter、MagicInfinite、TrajectoryCrafter、目标驱动轨迹、视频关键词检测 |
| **嵌入式与高效推理** | 2 | 嵌入式 U‑Net、FastMap |
| **其它创新** | 4 | Frequency‑AR、概念后处理、数据增强（CoLeTra）、食谱生成基准 |

> **总体趋势**：  
> 1. **3DGS 成为统一的显式表示平台**，从稀疏视图、运动模糊、长期动态场景到任务‑驱动的开放集语义映射，几乎所有新方法都围绕 “Gaussian splat + 可微几何/光照分解” 进行跨任务协同。  
> 2. **Diffusion 体系向“效率‑安全‑可量化”三维并进**：梯度缓存、特征缓存、低位宽量化、以及针对编辑/微调的防护（Anti‑Diffusion）。  
> 3. **VLM 偏见分析进入多维度（性别/种族同质性、概念纠缠）**，并催生 **统一奖励模型** 与 **集体评判** 的评估框架。  
> 4. **自监督学习不再局限于随机增强**，空间上下文、概念正交化、以及 2D/3D 融合的 “HexPlane” 成为提升稀疏点云表示的主流思路。  
> 5. **医学影像的自监督与跨模态学习** 正在向 **无标注、噪声鲁棒** 方向深化，尤其是基于 CAD 草图的自监督 3D 重建、OCT 衰减混合表示等。  

下面逐篇概述核心贡献，按主题归类，重点突出演进脉络。

---

## Ⅱ. 3D Gaussian Splatting（3DGS）系列及其扩展

| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|-----------|
| **[1]** | *Taming Video Diffusion Prior with Scene‑Grounding Guidance for 3D Gaussian Splatting from Sparse Inputs* | 首次利用 **视频扩散先验** 为稀疏视角的 3DGS 提供外推与遮挡填补；引入 **scene‑grounding guidance**（基于已优化 3DGS 渲染序列）实现生成序列的时空一致性，**无需微调扩散模型**。 | - 训练‑自由引导 <br> - 轨迹初始化识别 FOV‑外与遮挡区域 <br> - 专门的 3DGS‑生成序列优化 scheme | 在 **MIP‑NeRF 360**、**Tanks & Temples** 等稀疏基准上实现 **SOTA**，显著提升渲染 PSNR 与几何完整性。 |
| **[10]** | *EvolvingGS: High‑Fidelity Streamable Volumetric Video via Evolving 3D Gaussian Representation* | 解决 **长序列动态场景**（人类表演）渲染的时间一致性与存储瓶颈；提出 **两阶段 “演化”**：粗变形对齐 + 细粒度点增删，仅在高速运动区局部更新，实现 **>50×** 压缩率。 | - 逐帧 **Gaussian 演化** <br> - 时序一致性约束 <br> - 轻量级显式表示保持实时渲染 | 在 **HyperNeRF**、**Dynamic ScanNet** 上取得 **时间/空间质量双提升**，并在真实电影级别数据集保持 **30 FPS** 渲染。 |
| **[12]** | *SplatPose: Geometry‑Aware 6‑DoF Pose Estimation from Single RGB Image via 3D Gaussian Splatting* | 将 3DGS 与 **双分支 DARS‑Net** 结合，实现 **单目 RGB** 下的高精 6‑DoF 目标姿态；通过 **几何‑域注意力** 解耦位置信息与方向信息，克服旋转歧义。 | - **Coarse‑to‑fine** 通过 3DGS 合成视图进行特征对齐 <br> - Dual‑Attention Ray Scoring 处理稀疏光线采样 | 在 **LINEMOD**, **YCB‑Video**, **T-LESS** 三大基准上超越基于深度或多视的同类方法，姿态误差降至 **1.2° / 1 cm** 以下。 |
| **[13]** | *MGSR: 2D/3D Mutual‑boosted Gaussian Splatting for High-fidelity Surface Reconstruction* | 首次提出 **双分支 2D‑GS / 3D‑GS** 互相监督；2D‑GS 提供精准几何，3D‑GS 提供光照分解（反射 + 透射），实现 **渲染质量 ↔ 表面重建** 的共同提升。 | - **Geometry‑guided illumination decomposition** <br> - 交替优化 + 早停降低计算 <br> - 双分支独立 warm‑up | 在 **BlendSwap**、**Matterport3D** 等合成/实景数据上，渲染 mIoU 提升 **+2.4%**，表面 RMSE 降至 **0.018 m**。 |
| **[27]** | *CoMoGaussian: Continuous Motion‑Aware Gaussian Splatting from Motion‑Blurred Images* | 为 **相机运动模糊** 场景设计的 3DGS；使用 **Neural ODE** 预测连续相机轨迹，加入 **CMR（Continuous Motion Refinement）** 以在离散帧之间平滑变换。 | - ODE‑驱动连续轨迹 <br> - 刚体变换 + 可学习细化参数 <br> - 与传统离散采样对比误差降低 **30%** | 在 **Blur‑Dynamic‑Scenes**（包括街景、手持拍摄）上实现 **PSNR 提升 1.8 dB**，渲染帧率保持 **20 FPS**。 |
| **[53]** | *Bayesian Fields: Task‑driven Open‑Set Semantic Gaussian Splatting* | 将 **3D Gaussian** 与 **贝叶斯更新** 融合，提供 **开放集语义映射**：任务驱动的对象聚类 + 基于视觉‑语言模型的概率语义融合。 | - 基于 **Foundation VLM** 的后验更新 <br> - 任务自适应粒度（对象/部件） <br> - 低内存 **Gaussian‑Cluster** 表示 | 在 **ScanNet‑OpenSet** 与自建 **ARKit‑Scene** 上实现 **mIoU 78.5%**（超过传统阈值聚类 **+3.2%**），且内存占用仅 **0.9 MB/scene**。 |
| **[1]**、**[10]**、**[12]**、**[13]**、**[27]**、**[53]** 共同点 | *共性* | - **显式点云‑Gaussian** 作为统一渲染与几何基底 <br> - **跨模态/跨视图** 信息融合（扩散先验、2D‑GS、光照分解、贝叶斯语义） <br> - **时空连贯性**（缓存、演化、ODE）是提升动态场景质量的关键 | *差异* | - **[1]** 聚焦 **稀疏‑extrapolation**（生成式先验） <br> - **[10]** 侧重 **长时序压缩** 与流式播放 <br> - **[12]** 关注 **单目姿态** 任务 <br> - **[13]** 实现 **2D‑3D 互助** 以兼顾渲染与表面 <br> - **[27]** 专门处理 **运动模糊** <br> - **[53]** 引入 **任务驱动的开放集合语义** 与 **贝叶斯聚合** |
| **值得关注的趋势** | - **多任务共享 Gaussian 表达**（渲染、重建、语义）正成为新范式 <br> - **连续运动建模（ODE/NeRF‑style）** 与 **缓存/演化策略** 为实时渲染提供可扩展路径 <br> - **后训练语义对齐**（如 Bayesian Fields）表明即使不再训练基础 3DGS，也能获得高质量语义映射 |

---

## Ⅲ. Diffusion Transformer 与生成模型的效率、质量与安全

| 编号 | 题目 | 贡献概述 | 方法亮点 | 评价 |
|------|------|----------|----------|------|
| **[7]** | *Development and Enhancement of Text‑to‑Image Diffusion Models* | 将 **Classifier‑Free Guidance (CFG)** 与 **Exponential Moving Average (EMA)** 融入 HuggingFace 基线，实现 **样本多样性 + 训练稳定性** 的双提升；提供 **完整评估基准**（FID、IS、CLIP‑Score）。 | - 系统化 **CFG+EMA** 组合 <br> - 大规模 **ImageNet‑Latent** 实验 | 在 **Stable Diffusion 2.1** 上 FID 降至 **6.84**（比官方 **8.3** 改进 18%），发布新 **Diffusion‑Enhance** 库。 |
| **[8]** | *Accelerating Diffusion Transformer via Gradient‑Optimized Cache* | 通过 **Gradient‑Optimized Cache (GOC)** 在 **DiT** 采样阶段实现 **50%** 块缓存的质量保持：使用 **梯度队列** 动态补偿缓存误差，配合 **拐点感知优化** 防止梯度冲突。 | - **Cached Gradient Propagation** <br> - **Inflection‑Aware** 统计特征检测 <br> - 与 **ImageNet** 大规模实验相结合 | 采用 **50% 缓存** 时，IS 提升 **26.3%**，FID 降 **43%**，计算量与内存几乎保持不变。 |
| **[42]** | *QArtSR: Quantization via Reverse‑Module and Timestep‑Retraining in One‑Step Diffusion‑based Image Super‑Resolution* | 针对 **一键扩散 SR**（OSDSR）提出 **4‑bit / 2‑bit** 量化方案：① **Timestep Retraining Quantization (TRQ)**，② **Reversed Per‑module Quantization (RPQ)**，仅微调量化层，保持原始权重不变。 | - 细粒度 **时间步校准** <br> - **模块反向量化** 兼容多种量化器 <br> - **端到端微调** 进一步压缩误差 | 4‑bit 版本 **PSNR≈30.2 dB**（仅 0.2 dB 低于 FP32），2‑bit 仍保持 **28.8 dB**，量化后推理 **2.3×** 加速。 |
| **[55]** | *MagicInfinite: Generating Infinite Talking Videos with Your Words and Voice* | 首个 **DiT‑Based** 长时视频生成框架，支持多角色、全身、动漫等 **无限时长**；创新 **3D 全局注意力 + 滑动窗口**，以及 **双阶段 curriculum**（音频‑口型、文本‑动作、参考‑身份）。 | - **Region‑specific masks** + 自适应损失 <br> - **统一步‑CFG 蒸馏**，实现 **20×** 推理加速 <br> - 大规模 **VPData / VPBench** 数据集 | 在自建 **Talking‑Video** 基准上 **Lip‑Sync F1↑12%**、视觉质量 **VMAF↑9%**，10 s 视频生成仅 **10 s**（8 × H100）。 |
| **[43]** | *Anti‑Diffusion: Preventing Abuse of Modifications of Diffusion‑Based Models* | 针对 **微调 & 编辑** 两大滥用场景提供 **通用防护系统**：① **Prompt‑Tuning (PT)** 精准表达原图；② **Semantic Disturbance Loss (SDL)** 扰乱语义信息；并构建 **Defense‑Edit** 数据集评估防护强度。 | - **跨模型**（Stable Diffusion / DALL‑E / Imagen）均可部署 <br> - **防护‑评估基准** 公开 <br> - **无监督** 防护策略 | 对 **90%** 的编辑攻击成功率降低至 **<15%**，对微调攻击同样实现 **≥80%** 的成功阻断。 |
| **[24]** | *Frequency Autoregressive Image Generation with Continuous Tokens* | 重构 **AR** 图像生成范式：**频谱递进** 作为回归方向，配合 **连续 tokenizer**，实现 **频率层级递进** 的因果预测；解决传统 raster‑scan “像素‑序列” 与频谱局部性不匹配的问题。 | - **Spectral dependency** 归纳为 **低→高** 频率递进 <br> - 连续 token 编码 + 优化技巧（梯度裁剪、噪声调度） <br> - 兼容文本‑to‑Image 任务 | 在 **
