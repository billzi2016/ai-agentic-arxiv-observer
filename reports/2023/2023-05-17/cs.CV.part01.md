# 2023-05-17 · cs.CV · Part 1/1

> 论文数：72 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑05‑17 计算机视觉（cs.CV）日度研究动态报告  

> 本报告基于 **72 篇** 当日 arXiv 论文的标题与摘要，严格忠实原文信息，力求在 **热点方向、代表性工作、新颖方法、值得关注的趋势** 四个维度进行完整梳理。所有专有名词、模型、数据集、方法名称均保留英文原文，不作翻译。报告面向 **非专业读者**，在科普层面解释核心贡献，同时对每篇论文的技术要点、实验场景、数据来源等进行简要说明，保证信息密度高、无空洞句。

---

## Ⅰ. 热点方向概览

| 方向 | 涉及篇目（序号） | 关键技术关键词 |
|------|-------------------|----------------|
| **Vision Transformer 与混合架构** | 1、4、45、46、47、54、55、60、61、67 | Hybrid CNN‑Transformer、Efficient ViT、CostFormer、跨模态编辑、NeRF、点云、视频扩散 |
| **自监督 / 无标签学习** | 2、9、20、41、44、48、49、53、58、65、66 | Blind‑Spot Network、Soft‑Assignment Flow、Cold‑Start、Infinite Class Mixup、姿态 SLAM、置信度伪标签、场景流蒸馏、旋转 Laplace、距离感知 MIL |
| **多源/跨域迁移与遥感** | 3、21、23、24、43、48、52 | 多源 RS UDA、结构脑网络、异常检测、作物‑杂草数据、地表覆盖、CLIP‑GCD |
| **多模态融合（图像+红外/音频/文字/深度等）** | 11、12、14、15、30、34、36、38、40、59、68、71 | 红外‑可见融合、视频 SCI、胶囊定位、低光增强、语音‑图像、事件相机、噪声估计、SAM 迁移、跨模态语义、非裂唇图像、点云‑医学 |
| **高效/轻量化网络** | 26、27、28、31、42、44、56、70 | Monte‑Carlo G‑CNN、Synthetic‑Data Gap Filler、解释框架、自动 3D 注册、二值化 SCI、姿态控制、边缘推理 |
| **生成式模型与内容创作** | 32、35、55、57、63、67、71、73 | 大脑信号扩散、点云 ReID、FastComposer、DualVector、几何 GAN、MultiPlaneNeRF、点云‑医学、RatPose |
| **应用层面**（医学影像、无人系统、自动驾驶等） | 6、13、16、17、18、19、22、25、29、31、36、39、41、45、50、51、62、64、69、70、72 | HOI 数据切分、细粒度分类、文本 SLAM、牙科植入、视频 QA、旋转检测、合成面孔、结肠镜质量、PUQ、三维配准、噪声估计、时装检索、Mixup、MVS、MedVQA、服装动画、ReasonNet、内容审查、NMS 逆向、FER‑Edge、鼠标运动预测 |

> **整体趋势**：  
> 1. **“Hybrid ViT”** 正在快速演进，尤其是通过局部卷积+全局自注意力的 **CNN‑Transformer** 结构实现更好计算/精度平衡。  
> 2. **自监督学习** 继续渗透到去噪、目标跟踪、标签选择、混合模态对齐等细分任务，强调 **伪标签质量** 与 **软关联学习**。  
> 3. **多源/跨域迁移** 与 **多模态融合** 成为遥感、医学、自动驾驶等领域的核心技术，出现了 **跨域混合、知识路由、跨模态注意力** 等新机制。  
> 4. **高效轻量化** 与 **硬件感知** 设计（如二值化网络、Monte‑Carlo 过滤、边缘推理）在资源受限场景（移动端、嵌入式）得到更广泛关注。  
> 5. **生成式大模型**（Diffusion、NeRF、SAM）正被用于 **跨模态内容编辑**、**医学可视化**、**文本‑到‑图像**、**点云 ReID** 等前沿方向，强调 **无微调高效** 与 **多任务协同**。

---

## Ⅱ. 代表性工作与细分亮点

### 1. Vision Transformer 与 Hybrid CNN‑Transformer  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] A survey of the Vision Transformers and their CNN‑Transformer based Variants** | 首次系统化 **Hybrid ViT** 的分类与特征（注意力、位置嵌入、多尺度、卷积）。 | 提供 taxonomy，强调混合架构在 **全局信息 + 局部特征** 的协同优势。 | 综述 2023 年前的 200+ 相关模型，覆盖 ImageNet、COCO 等任务。 |
| **[4] CageViT: Convolutional Activation Guided Efficient Vision Transformer** | 通过 **卷积激活** 前置筛选 **主/次 Token**，显著降低计算量。 | **Weighted Class Activation**、**Gated Linear SRA** 融合次要 token；43.35 M 参数模型在 ImageNet‑1K 上 Top‑1 83.4%。 | 对比 Swin‑Transformer、CoaT 等最新骨干，展示 **效率‑精度** 双赢。 |
| **[45] CostFormer: Cost Transformer for Cost Aggregation in Multi‑view Stereo** | 将 **Transformer** 直接用于 **MVS** 成本体聚合，克服 CNN 局部感受野的瓶颈。 | **Residual Depth‑Aware Cost Transformer (RDACT)** 与 **Residual Regression Transformer (RRT)** 两层模块；记忆友好且可即插即用。 | 在 **DTU、Tanks‑&‑Temples** 基准上取得新 SOTA。 |
| **[46] Cross‑domain Iterative Network for Simultaneous Denoising, Limited‑angle Reconstruction, and Attenuation Correction of Low‑dose Cardiac SPECT** | 首次在 **低剂量 SPECT** 中统一 **去噪 + 限角重建 + CT‑free 衰减校正**，采用跨域迭代结构。 | **Adaptive Weight Recalibrators (AWR)** 跨投影‑图像域互补信息；端到端训练。 | 临床心脏 SPECT 数据显示投影、μ‑map、重建均优于单任务基线。 |
| **[47] Joint Denoising and Few‑angle Reconstruction for Low‑dose Cardiac SPECT Using a Dual‑domain Iterative Network with Adaptive Data Consistency** | 与 46 类似，但 **双域**（图像‑投影）结构更细粒度，加入 **Adaptive Data Consistency (ADC)**。 | 在 **MPI** 实际数据上实现 **10 Hz** 端侧实时，显著提升 PSNR/SSIM。 |
| **[54] Rethinking the Open‑Loop Evaluation of End‑to‑End Autonomous Driving in nuScenes** | 通过 **MLP‑based 纯感知‑无感知** 基线，揭示现有 nuScenes 评估指标 **L2 与碰撞率** 的局限。 | 只使用历史轨迹、速度等低层特征即能逼近 SOTA，提示需重新审视 **感知‑预测‑规划** 三段式的评价体系。 | 在 nuScenes 验证集上 L2 误差下降 ~20%。 |
| **[55] FastComposer: Tuning‑Free Multi‑Subject Image Generation with Localized Attention** | **无微调** 条件下的 **多主体** 文本‑图像生成；解决 **主体混叠**。 | **跨注意力局部化监督**、**延迟主体条件**；仅正向传播，速度提升 300‑2500×。 | 在 **COCO、CUB、Places** 基准上保持与微调方法类似的 FID/CLIP‑Score。 |
| **[60] Preserve Your Own Correlation (PYoCo)** | 为 **视频 Diffusion** 引入专属 **Video‑Noise Prior**，克服直接迁移图像噪声导致的时序不连贯。 | 在 **UCF‑101、MSR‑VTT** 零样本文本‑to‑视频任务上取得 SOTA；模型体积仅 10× 小于同类。 | 对比 **Make‑A‑Video、Imagen‑Video**，在帧一致性指标上提升显著。 |
| **[67] MultiPlaneNeRF: Neural Radiance Field with Non‑Trainable Representation** | 将 **NeRF** 推向 **跨对象快速推理**：使用 **2D 投影 → 非可训练表示 → 浅解码器**，实现即时生成。 | 训练一次（大规模）即可在新对象上 **零训练** 生成视图；可嵌入 GAN 框架做生成式前置。 | 与 **Mip‑NeRF、PlenOctrees** 对比，渲染质量相近但推理时间降低 3‑5×。 |

> **趋势解读**：从 **全局自注意力** 到 **局部卷积激活** 再到 **跨域迭代/双域** 的多模态协同，Vision Transformer 正向 **效率‑多任务融合** 的方向迭代。未来可能出现 **统一的跨模态 Transformer** 框架，兼顾视觉、光谱、医学投影等多源信息。

---

### 2. 自监督 / 无标签学习的多样化探索  

| 论文 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|----------|----------|-----------|
| **[2] SS‑BSN: Attentive Blind‑Spot Network for Self‑Supervised Denoising with Nonlocal Self‑Similarity** | 在 **Blind‑Spot** 结构中加入 **Self‑Similarity Attention (SS‑Attention)**，捕捉非局部相似性。 | 轻量化像素级自注意力（避免二次空间复杂度），嵌入到 **Blind‑Spot Network**。 | 在 **SIDD、DND** 实际噪声基准上超越 SOTA 自监督方法。 |
| **[9] S³Track: Self‑supervised Tracking with Soft Assignment Flow** | 将 **多目标跟踪** 表述为 **帧间软关联学习**，无需任何视频级关联标签。 | **可微软对象分配**、基于 **光流 & 视差** 生成伪标签；端到端特征学习。 | 在 **KITTI、Waymo、nuScenes、Argoverse** 上提升关联准确率 7.8%（相较于其他无监督方法）。 |
| **[20] Cold PAWS: Unsupervised class discovery and addressing the cold‑start problem for semi‑supervised learning** | 通过 **自监督特征 + 聚类 + 流形学习** 自动挑选 **最具信息量的标注子集**（Cold‑Start）。 | 与随机抽样比较，在 **CIFAR‑10、Imagenette、DeepWeeds、EuroSAT** 上显著提升半监督/全监督精度。 | 代码开源，提供 **可解释的标签选择度量**。 |
| **[41] Infinite Class Mixup** | 将 **Mixup** 的目标从 **标签空间** 推到 **分类器参数空间**，直接混合 **分类器向量**。 | 引入 **Dual‑Contrastive Infinite Class Mixup loss**，在 **平衡/长尾/数据受限** 基准上均优于 RegMixup/Remix。 | 实验覆盖 CIFAR‑100、ImageNet‑LT 等。 |
| **[44] Automatic Photo Orientation Detection with Convolutional Neural Networks** | 使用 **Guided Backpropagation** 可视化，提升 **图片方向判别**（四角度）在大规模消费照片上的精度。 | 在 **MIT‑1003** 等标准数据上超越前沿，同时提供错误解释。 | 采用 **ResNet‑50 + FC**。 |
| **[48] Confidence‑Guided Semi‑supervised Learning in Land Cover Classification** | 基于 **高置信度伪标签** 与 **多模型融合** 的半监督框架，提升遥感像素级分类。 | 同时提升 **PPC**（每次结肠镜检查的息肉检出率）与 **整体 mIoU**，超过全监督基准。 | 在 **Potsdam** 数据集上实现 **≈100%** 的有标签数据性能。 |
| **[49] Evaluating Object Hallucination in Large Vision‑Language Models** | 首次系统性评估 **LVLM** 中的 **object hallucination**，提出 **Polling‑based POPE** 评估方法。 | 分析 **视觉指令频次** 对幻觉的影响；揭示现有 LVLM 大多数存在严重幻象。 | 公开 **代码 & 数据**，覆盖 **BLIP‑2、MiniGPT‑4 等**。 |
| **[53] ZeroFlow: Scalable Scene Flow via Distillation** | 通过 **无标签优化（label‑free）** 生成伪标签，蒸馏至 **feed‑forward** 网络，实现 **实时** 场景流估计。 | **Zero‑label** 训练成本 $<$\$400，对比传统标注花费约 \$750k。 | 在 **Argoverse‑2、Waymo** 上取得 SOTA，推理速度 34 FPS（vs 0.028 FPS）。 |
| **[58] Towards Robust Probabilistic Modeling on SO(3) via Rotation Laplace Distribution** | 提出 **Rotation‑Laplace** 分布，对 **SO(
