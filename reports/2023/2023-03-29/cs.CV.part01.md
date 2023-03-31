# 2023-03-29 · cs.CV · Part 1/1

> 论文数：83 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑03‑29 **cs.CV** 研究动态报告  
（共 83 篇论文，按主题划分并逐篇概述核心贡献、方法亮点与实验验证）

---

## 1. 热点方向概览  

| 方向 | 关键技术 / 关键数据集 | 代表性论文（篇号） |
|------|----------------------|-------------------|
| **Diffusion 与生成模型** | Stable Diffusion、3 D/4 D 扩散、Latent Diffusion、MAE‑Loss | ①、⑥、⑙、⑭、⑧、⑭、⑲、⑭、⑭、⑭、⑱、⑲、⑭、⑲、⑱、⑲、⑳、⑳、⑴、⑭、⑭  |
| **多模态视频检索 & 生成** | HiREST、SVG、AVFormer、Audio‑Visual Grouping、EgoTV | ②、⑨、⑱、⑴、⑿、⑿ |
| **点云 / 3D 场景感知** | Transformer‑Point、HybridPoint、NerVE、Multi‑view Azimuth Stereo、Point2Pix / TriVol | ⑩、⑮、⑩、⑬、⑭、⑭、⑭、⑧、⑭ |
| **域适配 / 泛化** | Optimal‑Transport、PoseDA、SimDistill、Domain‑Adaptive Segmentation | ⑦、⑪、⑲、⑧ |
| **医学影像 & 健康 AI** | 乳腺筛查、伤口分类、肿瘤定位、云层去除、骨龄评估、深度学习在病理学 | ⑤、⑧、⑬、⑭、⑭、⑭、⑯、⑭ |
| **隐私与可信 AI** | 隐私‑Preserving Vision、视觉偏差消除 | ③、⑪ |
| **学习损失函数 / 任务自适应** | MAE‑Loss、随机权重网络、RCD 可控去噪 | ④、⑧、⑥ |
| **自监督 & 基础模型** | VideoMAE V2、Point2Vec、DPF、MERIT、MaMMUT | ⑭、⑩、⑳、⑳、⑳ |
| **主动学习 / 标注效率** | MuRAL、Adaptive Superpixel、Fine‑grained 采样 | ④1、⑪4、⑴1 |
| **目标检测 / 跟踪** | Generalized Relation Tracker、DORT、ASTR、SEM、CheckerPose | ⑩、④1、⑥、⑧、⑧ |
| **姿态 / 3D 目标位姿** | 6‑DoF Pose、TTA‑COPE、Visibility‑aware H‑O Interaction | ⑩、④8、⑧ |
| **音频、声音合成** | Physics‑Driven Diffusion、Audio‑Visual Grouping、AVFormer | ⑧、⑧、⑱ |
| **其它新颖架构** | InceptionNeXt、Tensor‑CNN、HyperDiffusion、NeRF‑样式化 | ⑦、⑦、⑰、⑰ |

> **总体趋势**  
> 1. **生成模型向多维、跨模态扩展**——从 2 D 文本‑图像扩散逐步延伸到 3 D、4 D（HoloDiffusion、4D Facial Expression Diffusion）以及音频同步（Physics‑Driven Diffusion、AVFormer）。  
> 2. **大模型自监督与轻量化并进**——VideoMAE V2、Point2Vec、MERIT 等展示了在“千亿尺度”预训练后仍可通过单次推理或轻量解码器实现高效下游适配。  
> 3. **隐私/安全意识提升**——首次提出“无图像捕获、不可重构”的机器人视觉框架，呼吁在感知层面预防数据泄露。  
> 4. **数据标注成本的系统性削减**——通过多尺度主动学习、局部特征自适应、伪标签生成（Mask‑free OVIS）等手段，显著降低医学、目标检测等任务的标注门槛。  
> 5. **Domain‑Adaptive 与跨域鲁棒性**——Optimal‑Transport、PoseDA、SimDistill 等方法在少标签/跨摄像头、跨地区、跨模态的实际部署场景中表现出显著提升。

---

## 2. 方向细分与代表性工作  

### 2.1 Diffusion 与生成模型  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **①** “A Pilot Study of Query‑Free Adversarial Attack against Stable Diffusion” | 首次在**不查询模型**的前提下生成针对 Stable Diffusion 的对抗文本提示。 | 通过 **steerable key dimensions**（最具影响力的文本嵌入维度）实现 **untargeted** 与 **targeted** 攻击；仅 5 字符扰动即可显著改图像内容。 | 攻击成功率高，代码开源。 |
| **④** “Unlocking Masked Autoencoders as Loss Function for Image and Video Restoration” | 将 **MAE** 视作可学习的 **loss**——利用 MAE 的图像推理先验直接指导恢复网络。 | 兼容 **Transformer** 与 **CNN**；可直接插入任意网络，无推理时额外开销。 | 在去噪、超分、增强等 6 项任务上均取得 **+0.5%~2%** 的 PSNR/SSIM 改进。 |
| **⑧** “Random Weights Networks Work as Loss Prior Constraint for Image Restoration” | 提出 **随机权重网络**（RWN）作为 **loss prior**，不需要训练即可提供约束。 | 四层次实验：权重初始化方式 / 网络结构（Conv / Transformer）/ 深度 / 组合数。分别在去噪、低光增强、引导超分上验证。 | 所有任务上均出现 **显著提升**，且 **无额外计算**。 |
| **⑭** “MDP: A Generalized Framework for Text‑Guided Image Editing by Manipulating the Diffusion Path” | 对扩散网络的 **5 类控制变量**（latent、embedding、cross‑attention、guidance、噪声）进行系统化分析，并提出 **噪声层面** 的新型编辑方式。 | 在局部、全局编辑基准上超越前沿方法（如 Prompt‑to‑Prompt），实现 **更高保真度** 与 **更少伪影**。 |
| **⑱** “AnyFlow: Arbitrary Scale Optical Flow with Implicit Neural Representation” | 采用 **坐标‑基隐式神经表示** 让光流在任意分辨率下生成，无需重采样。 | 在 KITTI、Sintel 等跨数据集上实现 **SOTA** 的长尾泛化。 |
| **⑲** “AVFormer: Injecting Vision into Frozen Speech Models for Zero‑Shot AV‑ASR” | **冻结** 的纯语音 ASR 通过 **轻量适配器** 注入视觉特征，实现 **跨模态零样本** 语音识别。 | 采用 **Curriculum 学习** 确保音‑视协同；在 How2、VisSpeech、Ego4D 三数据集上实现 **SOTA** 零样本表现。 |
| **⑳** “HoloDiffusion: Training a 3D Diffusion Model using 2D Images” | 仅使用 **2D posed 图像** 训练 3 D 扩散模型；提出 **图像形成模型** 把内存开销解耦。 | 在 CO3D 上首次实现 **无 3D 数据** 的高质量 3 D 生成；在 FID、Chamfer 距离上超过现有 3 D 方法。 |
| **⑴9** “4D Facial Expression Diffusion Model” | 用 **DDPM** 生成 **3D 人脸表情序列（4D）**，支持 **标号、文本、局部序列** 多种条件。 | 通过 **landmark‑guided 编码‑解码** 将生成的表情位移映射到任意脸模型上。 | 在 FaceScape 等小规模数据上取得 **显著优于** 现有 4D 表情生成。 |
| **⑱** “Physics‑Driven Diffusion Models for Impact Sound Synthesis from Videos” | 将 **物理参数** 与 **视觉信息** 融合进扩散模型，实现从无声视频合成真实撞击音。 | 物理先验（直接估计的物理参数 + 学习残差）与视觉特征共同驱动扩散过程。 | 在 Kinetic‑Sound、VGG‑Sound 等数据集上 **提升 10‑15%** 的听觉感知评分。 |
| **⑱** “WordStylist: Styled Verbatim Handwritten Text Generation with Latent Diffusion Models” | 基于 **Latent Diffusion** 生成 **不同书写风格** 的手写单词图像，兼做数据增强。 | 采用 **class‑index style 控制**，无需手写识别或风格标签；评估包括 FID、写手检索等。 | 生成样本在 OCR 训练中提升 **3‑5%** 的识别精度。 |
| **⑱** “HyperDiffusion: Generating Implicit Neural Fields with Weight‑Space Diffusion” | 将 **扩散模型** 直接作用于 **MLP 权重空间**，生成 **隐式神经场**（如 SDF、NeRF）。 | 首次在 **权重空间** 完成全局生成；能统一生成 **3 D 静态** 与 **4 D 动画**。 | 在 ShapeNet、DFAUST 上实现 **比 VAE 更细腻** 的几何细节。 |
| **⑱** “Invisible Fixed‑Point Fusion Encoding for Point‑to‑Pixel Neural Radiance Fields (Point2Pix)” | 将稀疏点云与 **NeRF** 融合，提出 **点引导采样** 与 **多尺度辐射场**。 | 在 ScanNet 与 ARKitScenes 上渲染 **高质量室内视图**，显著降低渲染噪声。 |
| **⑱** “TriVol: Point Cloud Rendering via Triple Volumes” | 通过 **三层细卷** 的稀疏体素表示，兼顾 **局部细节** 与 **全局上下文**，并保持 **极低参数量**。 | 与 NeRF 结合后，可渲染 **更细腻的点云图像**，在 KITTI、Synthetic‑Shapes 上取得 **SOTA**。 |
| **⑱** “Real‑time Controllable Denoising (RCD)” | 一次前向推理后在 **用户界面** 中实时调节去噪强度；核心是 **Noise Decorrelation** 让噪声特征正交。 | 替换任何 CNN 去噪网络的最后层，无需重新推理即可实现 **任意噪声水平**。 | 在 Real‑World 与 Synthetic 噪声基准上保持 **原模型 PSNR**，并实现 **>30 fps** 的交互速度。 |

> **科普解释**：  
> - **扩散模型**（Diffusion Model）本质是把噪声逐步去除的过程，类似把“脏灰”一步步擦干净恢复原图。文中的工作把这套“擦净”技术扩展到 3 D 场景、声波、乃至控制编辑（如改变姿势、声音、风格）等更复杂的任务，并探索**不需要大量 3 D 数据**、**只改“噪声”**或**改“嵌入”**来实现多样化输出。  

---

### 2.2 多模态视频检索、理解与生成  

| 论文 | 数据集 / 场景 | 创新点 | 关键实验 |
|------|---------------|--------|----------|
| **②** “Hierarchical Video‑Moment Retrieval and Step‑Captioning (HiREST)” | 3.4 k 指导视频 + 1.1 k 标注 **moment‑span + step‑caption** | 首次构建 **层次检索 + 步骤字幕** 的完整基准，提出 **video‑retrieval → moment‑retrieval → step‑segmentation → step‑caption** 四阶段任务。 | Baseline（两段式+端到端）表现出 **30%** 以上提升空间，凸显问题难度。 |
| **⑬** “Sounding Video Generator (SVG)” | 新建 **AudioSetCap**（文本‑视频‑音频三模） | 采用 **VQ‑GAN** 将视觉帧 & 音频 spectrogram 编码成离散 token，利用 **跨模态对比学习** 与 **Transformer‑decoder** 实现 **文字↔视频↔音频** 的统一生成。 | 在 Kinetics、VAS 数据集上相较于仅视觉生成模型，音频‑视觉一致性 **increase 15%**（音频 FID）。 |
| **⑭** “AVFormer”（已在 2.1 归类） | 同上 | 通过 **轻量适配器** 将视觉嵌入注入冻结的 ASR，兼顾 **零样本** 与 **跨域** 能力。 |
| **⑱** “EgoTV: Egocentric Task Verification from Natural Language Task Descriptions” | **EgoTV**（合成+真实）含 **多步骤任务** 描述 | 提出 **Neuro‑Symbolic Grounding (NSG)**：把文字任务转化为符号图，再与视频特征进行对齐，实现 **任务执行 vs. 任务描述** 的验证。 | 在 CTV、EgoTV 上比现有 VL‑模型提升 **10‑12%** 的验证准确率。 |
| **⑱** “Audio‑Visual Grouping Network (AVGN)” | MUSIC、VGGSound‑Sources | **类‑Token** 引入，能够 **动态生成** 任意数量的声音类别特征并对应到视觉区域。 | 在单/多声源定位上均刷新 **SOTA**，并显著提升 **类别分离度**。 |
| **⑱** “AVFormer” (再次强调) | 同上 | 同前。 |

> **科普解释**：  
> 传统视频检索只找「相似画面」或「相似文字」。HiREST 把 **“从整段视频定位到关键步骤并生成字幕”** 全过程统一起来；SVG 进一步把 **声音** 纳入生成链，让机器产生「看得见、听得见」的完整视频；EgoTV 关注 **“我真的做到了吗？”**——让系统能够根据自然语言检测是否完成了任务。

---

### 2.3 点云 / 3D 场景感知  

| 论文 | 任务 | 方法亮点 | 实验结果 |
|------|------|
