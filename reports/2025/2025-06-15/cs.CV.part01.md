# 2025-06-15 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑15 计算机视觉（cs.CV）研究动态报告  
**共计 39 篇论文**（第 1/1 部分），涵盖生成模型、跨模态大模型、医学/遥感图像分析、对抗鲁棒性、效率提升及基准/数据集建设等多个热点方向。下面按主题对整体趋势进行概览，随后逐篇列出核心贡献、技术亮点、实验设置与结果，最后提出值得关注的研究趋势与潜在机会。

---

## 1. 热点方向概览  

| 方向 | 代表性论文 (序号) | 主要技术突破 |
|------|-------------------|--------------|
| **A. 基于 Diffusion 与 3D 高精度重建的生成模型** | 1、7、10、14、20、30、35 | 将 Diffusion 与几何/物理先验（3D 手部网格、对象视图合成、Gaussian Splatting、State‑Space、Metropolis‑Hastings）深度耦合，实现细粒度三维几何恢复、动态场景渲染和高效采样。 |
| **B. 多模态大模型（VLM / MLLM）适应性、鲁棒性与加速** | 2、5、8、9、11、17、24、38 | ① 零/单 shot提示在医学细分任务的评估；② 对抗鲁棒的多模态 Prompt Tuning（NAP‑Tuning）；③ 动态模态调度（DMS、MA‑AFS）实现实例级权重分配；④ 任务‑感知模型/Token 调度（SP‑VLA）；⑤ 原生分辨率编码 & RC‑Bench；⑥ 结构化剪枝学习（LOP）；⑦ MLLM 在智能家居视频异常检测的基准（SmartHome‑Bench）。 |
| **C. 小目标 / UAV / 遥感检测** | 3、16、27、33、34、35 | 多尺度全局‑细节特征融合（MGDFIS）、海陆分割引导的船舶检测、Hybrid Retentive 变化检测、热时序采样的作物分类、结构保持的 Patch 解码、基于 Metropolis‑Hastings 的 Gaussian 重建。 |
| **D. 医学图像分割、超分辨率、去雾与伪造检测** | 6、14、15、21、23、29、31、36、32 | ① 结合自注意力与膨胀卷积的煤岩显微分割（DA‑VIT）；② Diffusion+State‑Space 融合的跨器官肿瘤分割（DSM）；③ 仅时间维度的红外小目标探测（DeepPro）；④ SMPL 法线图驱动的单视角纹理人形重建（SEHR）；⑤ 物理‑再雾生成的无配对去雾（Rehazy）；⑥ 大规模 RL 强化的医学 VQA（CAPO）；⑦ 对抗噪声抑制的伪造定位（ANSM）；⑧ 边界感知 Vision Transformer（BAVT）提升血管分割；⑨ 频域视角下的对抗鲁棒性分析。 |
| **E. 高效训练 / 推理 与资源受限部署** | 3、8、10、12、13、20、30、34、35 | ① 轻量化注意力 + 动态归一化（FusionLock‑TSS）；② 动作‑感知模型调度 + Token Pruning（SP‑VLA）；③ 多视图训练改进的 3DGS；④ 跨架构特征统一压缩（CAUFC）；⑤ 适应层级的 Adaptive Dropout；⑥ CUDA 加速的 2D Gaussian 播放（SwiftWRF）；⑦ 仅 65 s 完成 4K × 2100 × 97 帧视频修复（EraserDiT）；⑧ 结构保持 Patch 解码（SPP）提升 INR 视频压缩；⑨ Metropolis‑Hastings 采样降低 Gaussian 数量。 |
| **F. 基准、数据集与调研** | 2、17、18、22、25、38、33 | ① VLM 在组织学图像的细胞类型推理评估；② RC‑Bench 与 NativeRes‑LLaVA 评估分辨率鲁棒性；③ DLVS3‑HST‑V1 物理渲染的卫星姿态数据集；④ MIMIC 综述与开放问题；⑤ ComplexBench‑Edit 复杂指令图像编辑基准；⑥ SmartHome‑Bench 智能家居 VAD 基准；⑦ 热时序采样 T3S 跨年度作物映射。 |

---

## 2. 代表性工作详述（按方向归类）

### 2.1 基于 Diffusion 的三维几何与渲染
| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **1. 3D Hand Mesh‑Guided AI‑Generated Malformed Hand Refinement** | 提出 **3D 网格引导的 Diffusion 修复框架**，首次在 AI 生成图像的手部畸形问题上使用高精度 3D 手部网格。 | - 使用最先进的 3D 手部网格估计器提供细粒度几何指导。<br>- 设计 **Diffusion Inpainting** 通过 3D 网格约束生成细节完善的手部。<br>- 推理阶段的 **Double‑Check 算法** 提升网格估计鲁棒性。<br>- 额外的 **Hand Pose Transformation** 模块在无额外训练的前提下实现姿态迁移。 | 在自行收集并重新标注的 RGB+3D 手网格数据集上，定量指标（LPIPS、FID）显著优于深度‑导向方法，且姿态保持误差低于 3°。 |
| **7. GenMOJO: Generative 4D Scene Gaussian Splatting with Object View‑Synthesis Priors** | 首次将 **对象级 Diffusion 先验** 融入 **Deformable 3D Gaussian Splatting**，实现从单目多对象视频到 4D 动态场景的生成。 | - 场景拆分为对象‑级 Gaussian，利用对象扩散模型填补视角盲区。<br>- **Joint Gaussian Splatting** 保持交叉遮挡一致性。<br>- 可微分变换桥接对象‑中心坐标与全局相机坐标。 | 在公开的 **DynamicScenes** 数据集上，新视角 PSNR 提升 1.2 dB，3D 点轨误差下降 15%。用户实验显示感知真实性提升。 |
| **10. Efficient multi‑view training for 3D Gaussian Splatting** | 解决 3DGS 单视图 mini‑batch 训练梯度方差大的瓶颈，引入 **多视图训练** 与 **3D‑distance‑aware D‑SSIM** 损失。 | - 改造光栅化流程，仅额外渲染 2–3 张视图提升效率 2×。<br>- **自适应密度控制** 兼顾多视图学习。 | 在 **Mip‑NeRF360**、**Tanks & Temples** 上，渲染 PSNR 提高 0.6 dB，收敛迭代数降低 30%。 |
| **14. DSM: Unleashing Diffusion and State Space Models for Medical Image Segmentation** | 将 **Diffusion** 与 **State‑Space (Mamba)** 组合，用于 **未见肿瘤类别** 分割。 | - 两套 **Object Queries**（器官‑查询、肿瘤‑查询）在注意力解码器中协同。<br>- 采用 **Diffusion‑guided Feature Fusion** 与 **CLIP 文本嵌入** 把语言知识引入分割头。 | 在四个公开肿瘤分割数据集（包括 MRI、CT）上，mIoU 超过 78%，对未标注类别的召回率提升 12%。 |
| **20. SwiftWRF: Rasterizing Wireless Radiance Field via Deformable 2D Gaussian Splatting** | 首次将 **Gaussian Splatting** 引入 **无线电辐射场**（WRF）建模，实现 **>100k fps** 的光谱合成。 | - 2D Gaussians 通过轻量 MLP 学习随移动的变形。<br>- CUDA rasterization 高效渲染。 | 在真实室内 5.8 GHz 场景，AoA 与 RSSI 预测误差分别降低 0.8 dB 与 2.1 dB，速度比 NeRF‑based 方法快 500 倍。 |
| **30. EraserDiT: Fast Video Inpainting with Diffusion Transformer Model** | 将 **Diffusion Transformer (DiT)** 与 **Circular Position‑Shift** 融合，实现 **大尺度遮挡视频** 的时空一致修复。 | - 利用 DiT 长时序建模保持全局一致性。<br>- **Circular Position‑Shift** 在推理时循环平移位置编码，强化长期依赖。 | 2160 × 2100 × 97 帧视频 65 s 完成（单 H800），在 VOT‑Inpaint 基准上 SSIM 提升 0.06，用户主观评分提升 0.9/5。 |
| **35. Metropolis‑Hastings Sampling for 3D Gaussian Reconstruction** | 将 **贝叶斯采样（Metropolis‑Hastings）** 替代 3DGS 启发式密度控制，实现自适应 Gaussian 增删。 | - 依据多视图光度误差与不透明度构造 **重要性得分**。<br>- 采样接受率控制的 **动态稀疏化**。 | 在 **Mip‑NeRF360** 上，Gaussian 数目下降 38%，渲染质量 (PSNR) 与原方法持平，收敛迭代数缩短 22%。 |

> **科普小结**：  
> Diffusion 模型本质上是“从噪声生成图像”的过程。将其与 3D 几何约束（手部网格、对象 Gaussian、State‑Space 动态）结合后，模型不再只能生成平面图像，而是能够在 **空间‑时间** 上保持一致的 **三维结构**，从而在 VR/AR、医学可视化、遥感等领域实现更真实、更可靠的重建。

---

### 2.2 多模态大模型的适应性、鲁棒性与加速
| 论文 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **2. Evaluating Cell Type Inference in Vision Language Models** | 首次系统评估 **GPT‑4.1、Gemini 2.5 Pro** 等通用 VLM 在 **组织学细胞分类** 上的零‑/单‑shot表现。 |
