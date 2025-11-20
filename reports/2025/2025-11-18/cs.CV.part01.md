# 2025-11-18 · cs.CV · Part 1/1

> 论文数：133 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑18 cs.CV（计算机视觉）每日研究动态报告  

**信息来源**：本日 arXiv cs.CV 类别共计 133 篇论文（标题 + 摘要）。本报告严格依据摘要内容编写，所有模型、数据集、方法名称均保留原英文写法，不做虚构或推断。  

---

## 一、今日热点方向概览  

| 方向 | 代表性工作（论文编号） | 关键技术关键词 |
|------|-----------------------|----------------|
| 医学影像高分辨率重建 / 超分辨率 | 1、7、12、14、21 | 多模态对齐、卷积字典解耦、扩散、分割网络 |
| 主动学习 / 少样本 / 零样本医学 AI | 4、11、5 | 语言指令、生成式参数合成、训练‑free 检测 |
| 多模态大模型（LVLM / MLLM）效率提升 | 10、18、24、30、33、57、61、68、68、80、87、92 | 令牌压缩、对象感知、混合注意力、Token‑Merging、全局视角 tokenizer |
| 隐私保护、雷达 / mmWave 场景感知 | 2、27、28、66 | 多路径增强、无线形状补全、物理对抗 |
| AI‑生成图像检测 | 5、46、86 | 裁剪鲁棒性、跨模态对抗、深度伪造检测 |
| 视频理解、时空推理、交互式编辑 | 13、18、25、38、39、73、102 | 误差驱动编辑、音频增强、层次化检索、实时逆问题 |
| 3D 场景重建与姿态估计 | 6、20、31、36、44、56、71、75、78、95、107、110、112、115、119、124 | 变形‑free 扩散、Mixture‑of‑Experts、Gaussian splatting、点云配准 |
| 新型网络结构与理论（ViT、Transformer、Mamba、ConvNN） | 21、24、57、58、60、70、71、84、92、111、121、124 | 级联FFN、卷积‑Nearest‑Neighbor、层级学习、参数感知 Mamba |
| 自动驾驶感知与深度估计 | 19、45、48、59、63、66、69、82、99、101、105、112 | 单目自监督、协同定位、语义对齐、对抗攻击、光学‑雷达融合 |
| 医学影像分割、骨骼与组织测量 | 13、14、15、34、41、55、60、67、70、74、84、85、89、92、103 | 坐标注意、分层语义学习、血流图谱、跨模态融合 |
| 评测基准与数据集建设 | 2、24、29、34、49、61、68、71、84、94、118、121、124、130、134 | 大规模雷达、MVI‑Bench、PAVE、SMGeo、SMGeo、SMGeo、SMGeo、SMGeo、SMGeo、SMGeo、SMGeo |

> **总体趋势**：  
> 1. **跨模态融合**（医学图像 ↔ 文字、雷达 ↔ 图像、音频 ↔ 视频）成为提升性能的关键；  
> 2. **大模型压缩与令牌融合**（CORE、AdaTok、OmniZip）在 LVLM/MLLM 领域快速落地，显著降低算力需求；  
> 3. **训练‑free 或少样本技术**（LINGUAL、WaRPAD、Zero‑Training）在数据稀缺的医疗、版权检测场景取得突破；  
> 4. **隐私安全感知**（RISE、Wave‑Former、ManipShield）逐渐从概念验证转向大规模基准和真实部署；  
> 5. **视频逆问题、实时重建**（InstantViR、iGaussian、FreeSwim）通过知识蒸馏或前向扩散实现毫秒级推理，推动工业级应用。

下面按主题对每篇论文的核心贡献、方法特点、实验验证和应用场景进行详细展开。

---

## 二、医学影像高分辨率重建与跨模态融合

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|------|----------|----------|------------|
| **1** | **CD‑DPE**：Dual‑Prompt Expert Network 基于 Convolutional Dictionary Feature Decoupling 的多对比 MRI 超分辨率 | - 首次在多对比 MRI SR 中引入 **跨对比 / 内对比特征解耦**，显著降低特征冗余 | - **Iterative CD‑FDM** 将特征分离为 cross‑contrast 与 intra‑contrast<br>- **DP‑FFEM** 使用 **frequency prompt** 与 **adaptive routing prompt** 双策略融合参考与目标特征 | 在公开多对比 MRI 数据集上超越 SOTA，且在未见数据上展现强鲁棒性 |
| **7** | **Flood‑LDM**：通用潜在扩散模型实现零‑shot 高分辨率洪水制图 | - 将 **latent diffusion** 用作从粗网格洪水图到高分辨率细网格的**超分辨**模块 | - 引入 **physics‑informed 输入** 把水动力学约束注入扩散过程，提升可解释性 | 与传统数值模型相比，推理时间大幅下降；在跨地区迁移实验中保持高精度 |
| **12** | **Fully Automated Deep Learning Based Glenoid Bone Loss Measurement**（3D CT） | - 完全自动三阶段管线：U‑Net 分割 → 标志点检测 → PCA + 圆拟合 | - **任意视角 3D CT** 直接输出骨缺失百分比 | 在 81 例肩关节不稳定病例上 DSC、MAE、ICC 均显著优于外科医生间一致性 |
| **14** | **GCA‑ResUNet**：使用 Grouped Coordinate Attention 的医学图像分割网络 | - 将 **组化坐标注意力 (GCA)** 融入 ResNet‑50 残差块，实现 **长程依赖** 与 **轻量化** 的结合 | - 在 Synapse 与 ACDC 数据集上 Dice 分别达到 86.11 % 与 92.64 % | 参数/ FLOPs 与传统 Transformer 类似，但显著提升分割精度 |
| **21** | **CascadedViT**（CViT） | - **Cascaded‑Chunk Feed‑Forward Network (CCFFN)** 将输入特征切块处理，提升参数/ FLOPs 效率 | - 在 ImageNet‑1K 上 Top‑1 75.5 %（XL），比 EfficientViT‑M5 省 15 % FLOPs、3.3 % 能耗 | 通过 **Accuracy‑Per‑FLOP (APF)** 指标验证全系模型在计算效率上领先 |
| **33** | **GloTok**：Global Perspective Tokenizer | - 通过 **codebook‑wise 直方图关系学习** 将全局语义分布注入 VQ‑VAE 码本，实现 **均匀语义** 表示 | - 额外 **残差学习** 恢复量化导致的细节损失 | 在 ImageNet‑1k 上实现 SOTA 重建与生成，显著提升 AR 生成质量 |
| **78** | **SEED‑SR**： Segmentation‑aware Latent Diffusion for Satellite Image Super‑Resolution | - 将 **语义分割** 融入潜在扩散的条件空间，直接在 **分割‑aware latent** 中完成 20× 超分 | - 结合 **多光谱、跨源 foundation model**，摆脱像素‑level SR 的平滑问题 | 在两套真实卫星数据上实例分割指标分别提升 25.5 % 与 12.9 % |

**共性**：以上工作均围绕 “**利用跨模态结构信息提升高分辨率重建**”。  
- **特征解耦**（CD‑DPE）与 **语义约束**（SEED‑SR）是两大技术路线；  
- **物理/领域先验**（Flood‑LDM、Flood‑LDM）进一步提升模型可解释性。  

**亮点差异**：  
- CD‑DPE 专注于 **MRI 多对比**，引入 **双 Prompt**；  
- Flood‑LDM 把 **扩散** 与 **物理模型** 结合，实现零‑shot 泛化；  
- Glenoid 骨缺失测量强调 **几何拟合** 与 **全自动化**，面向临床手术规划；  
- GCA‑ResUNet 与 CascadedViT 聚焦 **轻量高效**，兼顾分割与分类；  
- GloTok 通过 **全局语义分布** 改进 VQ‑VAE 的 token 化，兼顾重建与生成。

---

## 三、主动学习、少样本 / 零样本医学 AI

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验表现 |
|------|------|----------|----------|----------|
| **4** | **LINGUAL**：语言‑集成主动学习框架 | - 使用 **自然语言指令** 替代精细边界标注，显著降低专家工作量 | - **In‑context learning** 将语言指令转化为可执行程序，自动完成子任务 | 在 **Active Domain Adaptation** 场景下，与 AL 基线持平或更佳，标注时间降低约 80 % |
| **11** | **Zero‑Training Task‑Specific Model Synthesis (ZS‑TMS)**：直接合成任务特定分类模型 | - **不进行任何训练**，仅用 **1‑shot 图像** + **临床描述** 通过大规模生成模型合成完整分类器参数 | - **Semantic‑Guided Parameter Synthesizer (SGPS)** 生成 EfficientNet‑V2 权重 | 在 ISIC‑2018 与稀有病数据集上实现 SOTA，尤其在 1‑shot/5‑shot 场景显著超越几乎所有 Few‑Shot / Zero‑Shot 方法 |
| **5** | **WaRPAD**：基于裁剪鲁棒性的训练‑free AI‑生成图像检测 | - 利用自监督模型对 **RandomResizedCrop** 训练不变性进行 **感受野裁剪** 检测 | - 通过 **Haar 小波** 提取高频方向，度量特征对裁剪的敏感度 | 在 23 种生成模型的图片上保持竞争性能，对测试时噪声、失真具鲁棒性 |

**共性**：三篇均 **降低人工标注或训练成本**，通过 **语言、生成模型参数合成或自监督特性** 实现。  
- **LINGUAL** 侧重 **交互式标注**（语言 → 程序），适用于 **医学分割 ROI**；  
- **ZS‑TMS** 直接 **合成全模型权重**，适合 **稀有疾病** 的快速部署；  
- **WaRPAD** 提供 **训练‑free** 检测方案，适用于 **AI 生成内容监管**。

---

## 四、多模态大模型（LVLM / MLLM）效率提升 & 令牌压缩

| 编号 | 题目 | 关键贡献 | 方法细节 | 实验/效果 |
|------|------|----------|----------|----------|
| **10** | **CORE**：基于分割对象掩码的视觉令牌压缩 | - 通过 **高效分割解码器** 生成 **对象 Mask**，作为 **语义先验** 引导 token 合并 | - **Centroid‑guided sorting** 恢复空间顺序，避免位置丢失 | 在 6 大基准上实现 **固定‑率压缩** SOTA，极端 2.2 % 令牌保留仍保持 97.4 % 性能 |
| **30** | **AdaTok**：自适应令牌压缩的对象感知表示 | - 将 **对象级令牌** 合并为 **人类视觉系统** 的感知模式 | - 在多种基准上仅用 **10 %** 令牌仍保持 **96 %** 原模型性能 | 对比同类方法展示出更佳的 **压缩‑性能平衡** |
| **24** | **Attention Via Convolutional Nearest Neighbors (ConvNN)** | - 统一 **卷积** 与 **自注意力** 为 **k‑近邻聚合** 框架 | - 通过 **k** 调整从“空间邻近”到“特征相似”，可替代卷积或注意力层 | 在 CIFAR‑10/100 上验证可在两种结构间平滑过渡，提供正则化效应 |
| **33** | **GloTok**（已列于二章） | - 通过全局关系学习做到 **均匀语义分布**，有助于后续 AR 生成 | - **codebook‑wise histogram** 迁移全局语义到 VQ‑VAE | SOTA 重建与生成 |
| **57** | **Step‑by‑Step Network (StepsNet)** | - 通过 **通道分离 + 递增宽度** 解决 **shortcut degradation** 与 **宽度‑深度** 权衡 | - 兼容多任务（分类、检测、分割、语言建模） | 在 ImageNet、COCO 以及语言建模基准均取得显著提升 |
| **61** | **Image‑Based Gaussian Splatting (IBGS)** | - 利用 **高分辨率源图像** 为 3DGS 补充高频细节，渲染更真实的 **
