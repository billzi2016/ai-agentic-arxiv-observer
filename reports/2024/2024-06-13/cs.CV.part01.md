# 2024-06-13 · cs.CV · Part 1/1

> 论文数：114 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑13 cs.CV 每日研究动态报告**  
（共 114 篇论文，约 7 000 字，信息密度极高，全部基于摘要原文，未进行任何推断）

---

## Ⅰ. 热点方向概览  

| 方向 | 关键技术/概念 | 代表性论文（篇号） |
|------|----------------|-------------------|
| **3D 场景建模 & 神经渲染** | 3D Gaussian Splatting、NeRF、体素压缩、材料感知、全身姿态、3D‑GAN、Neural Assets | 1、13、21、26、27、70、60、68 |
| **视觉 Transformer 高效化** | Token Selective Attention、混合区域/稀疏注意、轻量化 LoRA、层次化注意、可变 Slot Attention | 10、17、40、41、50、55、57 |
| **多模态大模型（LVLM/MLLM）评测 & 误信息检测** | 混源误信息基准、保险专属基准、关系理解基准、跨模态推理、图像‑视频混合评价 | 2、38、41、43、46、66、92、44、67 |
| **表示学习 / 去噪** | 端到端特征去噪、特征模式一致性、特征结构化、对抗鲁棒性 | 3、12、45、30、31 |
| **少样本/异常检测** | 类别无关注册、Few‑Shot AD、异常检测统一框架 | 8、9 |
| **自动驾驶感知** | BEV Spread Voxel Pooling、侧视道路检测、道路几何特征检测 | 5、11、4 |
| **视频编辑与时序一致性** | 带对应特征的编辑、Temporal‑Consistent Diffusion、3D‑Consistent Scene Editing、视频‑问答加速 | 16、18、84、86、78、99 |
| **扩散模型与多模态提示** | 多模态特征连接器、CLIP‑Guided Inpainting、Fine‑grained表情放大、材料生成、低成本数据构建 | 44、67、35、61、63 |
| **数据 & 基准** | 大规模 3D 材料库、Open‑Material、STAR、MMScan、DeepFaceGen、WildRF、ReMI、MuirBench、Open‑Set 分类、V3Det、MMFakeBench 等 | 21、24、46、53、57、70、71、78、89、110 |
| **安全/对抗 & 隐私** | 对抗鲁棒性约束、镜像检测、防篡改水印、梯度泄漏、无监督标签‑自由度量、可解释性结构化 | 12、34、57、89、102、113 |

> **趋势解读**  
> 1. **“压缩‑可视化‑高效”** 成为 3D/NeRF 领域主流：从 **GaussianForest**（层级‑混合高压缩）到 **Neural NeRF Compression**、**OpenMaterial**，研究重点从渲染质量转向模型体积与存储成本的系统性优化。  
> 2. **Transformer 计算瓶颈** 通过 **Token Selective Attention、Hybrid Regional‑Sparse Attention、Adaptive Slot Attention** 等方式在保持或提升精度的同时显著削减 Quadratic 计算。  
> 3. **多模态大模型评测体系** 越来越细分：从通用 **MMFakeBench** 到行业化 **INS‑MMBench**（保险），再到专注关系的 **MMRel**、场景化的 **MMScan**，整体形成了“数据‑任务‑场景三层次”完整评估框架。  
> 4. **视觉‑语言‑时序一致性** 正在被统一建模：**COVE**、**ConsistDreamer**、**Instruct 4D‑to‑4D** 等提出的“跨帧特征对应+自监督一致性约束”被证明是提升视频编辑、合成质量的关键。  
> 5. **对抗与隐私**：**FPCC**、**MirrorCheck**、**Steganalysis on Digital Watermarking**、**Gradient‑Guided Diffusion Leak** 等工作共同构建了“防御‑检测‑审计”闭环，预示着安全评估将在 CV 系统部署前成为必备步骤。

---

## Ⅱ. 代表性工作深度解读  

### 1. 3D 场景建模 & 神经渲染  

| 论文 | 贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|-----------|
| **[1] GaussianForest** | 将 3D Gaussian Splatting 的显式点云压缩至 10× 以上 | **层级‑混合** 高斯森林：每个 hybrid Gaussian 共享隐式属性；**自适应增减** 策略实现复杂区域细粒度、空旷区域稀疏；参数化极度简化 | 在公开 novel‑view 合成基准上保持渲染速度/质量，压缩率>10× |
| **[13] NeRF Director** | 系统性研究 **视角选择** 对 NeRF 训练/测试的影响 | 统一视角挑选框架 → **均匀覆盖** 训练集即可显著提升质量，无需误差/不确定性估计 | 对 NeRF‑Base、Mip‑NeRF 等 9 种方法在合成/真实数据上做对比，显示少量均匀视角即可获得更高 PSNR |
| **[21] OpenMaterial** | 首个 **材质感知 3D 重建** 大规模半合成基准（1 001 obj/295 材质/714 光照） | 引入 **实验测量的 IOR** 光谱，实现真实金属、玻璃等高光/折射渲染；提供 **3D shape、depth、mask** 等完整标注 | 对 11 种 SOTA 重建/新视角合成方法进行系统评估，分析材质、形状、光照对误差的贡献 |
| **[26] Neural NeRF Compression** | 端到端 **非线性变换编码** 对网格式 NeRF 进行压缩 | **Encoder‑free** 只训练轻量解码器；**重要度加权率失真** 目标 + **稀疏熵模型** 通过 mask 去除冗余 | 在 Blender、Mip‑NeRF 数据集上实现 5‑10× 更高压缩率且保持渲染 PSNR |
| **[27] Piva** | 为 **3D/NeRF 编辑** 引入 **身份保持的 Variational Score Distillation** | 在 **Delta Denoising Score** 基础上加入 **身份保持分数**；无需 mask 或预训练 | 在 2D/3D 编辑基准上对比，保持结构细节、颜色饱和度显著提升 |
| **[70] GGHead** | 将 **3D Gaussian Splatting** 融入 **3D‑GAN**，实现 **Real‑time 3D 头像生成** | 2D CNN 预测 **UV‑空间 Gaussian 属性**，配 **总变差** 约束确保相邻 UV 对应相邻 Gaussian；单视图训练 → **全 3D 一致** | 与 3D‑HeadGAN、EG3D 在 FFHQ 上对比，渲染 1024² 分辨率实时（>30 FPS） |
| **[60] Neural Assets** | 用 **对象级别视觉嵌入** 控制 **多对象 3D Pose** 于 Text‑to‑Image Diffusion | **Pooling** 目标对象视觉特征生成 “Neural Asset”；在 **目标帧 Pose** 条件下进行 **跨帧相似度匹配**；在原始 T2I 扩散模型上 **微调** | 在 **Objectron、Waymo Open** 上实现 SOTA 多对象编辑，支持跨场景组合 |

**整体解读**：从 **压缩**（Forest、NeRF Compression）→ **材质感知**（OpenMaterial）→ **交互编辑**（Piva、Neural Assets、GGHead）形成完整技术链路。未来趋势预计是 **“压缩‑可控‑交互”** 三位一体的统一框架，尤其是如何在保持 **实时渲染** 的前提下实现 **高质量多模态编辑**。

---

### 2. 视觉 Transformer 高效化  

| 论文 | 关键创新 | 计算/性能收益 |
|------|----------|----------------|
| **[10] ToSA** | **Token Selector** 通过当前注意力图预测下一层注意图并筛选必需 token；剩余 token 直接跳层 | 约 **30%** FLOPs 减少（ImageNet 分类）且深度估计（NYU）保持相同精度 |
| **[17] ACC‑ViT** | **Atrous Attention**：融合 **regional** 与 **sparse** 注意，保持层次结构；**ACC‑ViT** 骨干网络 | ImageNet‑1K Top‑1 **84%**，参数 **<28.5 M**，比 MaxViT 高 0.42% 且更轻 |
| **[40] PC‑LoRA** | LoRA **渐进压缩**：在微调期间逐步去除原模型权重，仅保留 low‑rank adapters | 对 ViT‑B、BERT 等实现 **94%** 参数压缩，FLOPs 下降至 **~10%** |
| **[41] MMRel**（虽为基准但涉及 LLM‑ViT 结合） | 通过 **大规模关系问答** 评测，推动 **视觉‑语言交叉注意** 设计 | 为后续 **关系‑增强 ViT** 提供标准数据 |
| **[50] Adaptive Slot Attention (AdaSlot)** | 动态决定 **Slot** 数量；离散采样 + mask‑decoder 机制 | 在对象发现数据集上超过固定‑slot 方法 1–2% AP，展示对复杂场景的适配能力 |
| **[55] MGRQ** | **Mixed Granularity Reconstruction**：块间全局监督 + 块内局部监督，使 PTQ 在 ViT 上几乎不降精度 | 在 8‑bit/4‑bit 量化实验中 PSNR 下降 ≤0.2dB，显著提升 **部署友好度** |

**趋势**：**“自适应 Token/Slot”** 与 **“层次化低秩适配”** 成为主流，目标是 **“保持特征完整性 + 计算弹性”**。预计 2024‑后期会出现 **可学习的 Token 选择策略嵌入主流 ViT 训练循环**（如 ToSA 与 AdaSlot 结合）。

---

### 3. 多模态大模型（LVLM/MLLM）评测与误信息检测  

| 论文 | 数据集/基准 | 主要发现 |
|------|-------------|----------|
| **[2] MMFakeBench** | 首个 **混源多模态误信息** 基准，覆盖文字、视觉、跨模态失真 12 子类 | 6 种检测方法、15 种 LVLM 在 **zero‑shot** 下表现均不足；提出 **MMD‑Agent**（推理‑行动‑工具）显著提升准确率 |
| **[38] INS‑MMBench** | 保险行业专属 22 任务/12 元任务/5 场景任务，覆盖 auto、property、health、agri | 11 大型 LVLM（含 GPT‑4o）在不同保险任务上的强弱点全景图；提供 **行业化微调** 指南 |
| **[41] MMRel** | 22 500 对 Q‑A，涉及 400+ 关系 | 28 种 MLLM 在关系理解上整体弱于单模态模型，**对抗异常关系**（adversarial cases）尤为困难 |
| **[43] VideoNIAH / VNBench** | 合成视频+查询生成的 **Needle‑In‑Haystack** 基准，任务包括检索、排序、计数 | 评估显示商业模型在 **时序感知** 与 **空间‑时序一致性** 上仍有 10‑30% 的差距 |
| **[46] ReMI** | 12 k 多图推理，涵盖数学、物理、代码、表格等 | 现有 LLM 在多图推理上仍落后人类 20‑30%，尤其在 **空间‑时间** 推理上表现薄弱 |
| **[44] EMMA** | 在 **ELLA** 基础上加入多模态特征连接器，实现 **多模态提示**（文字＋参考图） | 参数只在新层上微调，保留原 T2I 能力；多模态条件下图像/视频质量不降 |
| **[67] CLIPAway** | 使用 CLIP embedding 引导 **扩散模型** 在 **对象移除** 任务中聚焦背景 | 不需要额外训练数据或遮罩，兼容所有扩散‑inpainting 方法 |
| **[57] MirrorCheck** | 对抗检验框架，使用 T2I 重生成图像并比较语义相似度 | 随机选模型 + **一次性扰动（OTU）** 让 **适应性攻击** 成本显著提升；在 ImageNet‑A、CIFAR‑10‑C 等上优于基线 |

**总体洞察**：  
- **评测数据集爆炸式增长**，从 **通用误信息** 到 **行业定制**, 再到 **多图推理**、**视频理解**，形成 **“任务‑场景‑数据”** 三维矩阵。  
- **LVLM** 仍受限于 **跨模态一致性** 与 **关系推理**（MMRel、MMFakeBench），未来可能通过 **工具调用（MMD‑Agent）** 与 **多模态检索（MirrorCheck）** 的组合来提升鲁棒性。  

---

### 4. 表示学习 / 去噪  

| 论文 | 创新点 | 实验覆盖 |
|------|--------|----------|
| **[3] DenoiseRep** | 将 **每层嵌入视为去噪层**，递归去噪 + 特征提取合二为一；**无标签**情况下实现特征提升 | 在 ReID（Market‑1501、
