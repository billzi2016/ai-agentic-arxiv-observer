# 2024-11-28 · cs.CV · Part 1/1

> 论文数：89 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑28 cs.CV 每日研究动态报告  

**数据来源**：本日 arXiv cs.CV 板块共 89 篇论文（标题 + 摘要），全部依据原文撰写，未进行任何捏造或推断。  

---

## 1. 本日研究热点概览  

| 序号 | 热点方向 | 关键技术/模型 | 代表性工作 |
|------|----------|--------------|-----------|
| 1 | **多模态 3D 感知与跟踪** | 多传感器融合、两阶段轨迹生成、跨模态校正、3D‑GS、稀疏视角重建 | CrossTracker、RIGI、SVGS、InstanceGaussian、3D‑WAG、360Recon、UrbanCAD |
| 2 | **扩散模型创新与安全** | 变分推断、随机采样、跨注意力约束、混合精度量化、对抗净化、文本‑图像一致性 | VIPaint、Self‑Cross Diffusion Guidance、IR‑Diffusion、Z‑STAR+、DreamBlend、AMO Sampler、MPQ‑Diff、Random Sampling for Diffusion‑based Adversarial Purification |
| 3 | **大模型 + 少样本 / 自监督** | 多视图归一化、频域微调、语言‑视觉映射、跨模态对齐、无标签微调 | MVFormer、FreqFit、NoLA、Talk2DINO、VARCO‑VISION、GEOBench‑VLM、Libra、EFSA |
| 4 | **高效分割与检测** | 多提示 SAM、自动 Prompt‑生成、动态注意力、跨视角关系、半监督一致性 | COMPrompter、EfficientTAMs、Det‑SAM2、Dynamic Attention & Bi‑directional Fusion、GTPC‑SSCD、Co‑Learning、MaskRIS |
| 5 | **3D 场景理解 & 重建** | 3D 高斯喷溅 (3D‑GS) 扩展、波纹嵌入、点云补全、稀疏视角 3D‑计数、全局 4D 分割 | SVGS、InstanceGaussian、PCDreamer、3D‑WAG、Counting Stacked Objects、TRASE、HOT3D、AGS‑Mesh |
| 6 | **视频/时序生成与控制** | 统一视频‑图像生成框架、轨迹注意力、时空记忆、自动化 Prompt/工具库、长时序一致性度量 | SPAgent、Trajectory Attention、RollingDepth、MSG Score、Open‑Sora‑Plan、TRASE、T2SG、Video Set Distillation |
| 7 | **跨域适应、鲁棒性提升** | Test‑time Adaptation (TTA) + Learnable BN、双阶段自监督、事件相机 TAP、视觉‑语言跨谱对齐 | Improving Batch Normalization with TTA、ADUGS‑VINS、TAMT、ETAP、Cross‑Spectral Attention、RIGID‑enhanced detection |
| 8 | **行业/应用驱动** | BIM 自动化、SDG 6 监测、医学数据增强、工业异常检测、自动化 QR、影像隐私/偏见分析 | Textured As‑Is BIM、Seeing SDG 6 from space、Data Augmentation with Diffusion Models for Colon Polyp Localization、Automatic Prompt Generation for Zero‑Shot Image Anomaly Detection、Face2QR、Perception of Visual Content: Differences Between Humans and Foundation Models |

> **总体趋势**：  
> 1. **跨模态融合继续深化**：从摄像头‑LiDAR 双流到图像‑点云‑平面几何的三模态，出现了专门的两阶段轨迹校正框架（CrossTracker）以及基于 **3D‑GS** 的不确定性感知（RIGI）。  
> 2. **扩散模型从“生成”向“理解/编辑/安全”迁移**：VIPaint 将变分推断加入扩散逆过程，Self‑Cross 通过交叉‑自注意力抑制主题混合，随机采样和 DiffAP 提出 **鲁棒的对抗净化** 方案，MPQ‑Diff 把 **混合精度量化** 融入扩散采样，显著提升推理效率。  
> 3. **大模型微调的高效化**：FreqFit 通过频域特征层的微调提升 ViT PEFT；NoLA 把 DINO 的视觉特征与 CLIP‑LLM 文本特征紧耦合，实现 **无标签的 zero‑shot 分类**；Talk2DINO 让自监督视觉 backbone 直接服务 OVS。  
> 4. **“Prompt‑first” 设计成为主流**：COMPrompter、Det‑SAM2、MaskRIS、Dimension Tailor 等均围绕 **Prompt/Prompt‑生成 + 多模态对齐** 进行创新，显示了大模型在 **可解释、可控** 场景的落地趋势。  
> 5. **3D‑GS 系列模型实现从**“渲染/新视点” → **“语义/几何统一”** 的跨越，如 SVGS 在颜色空间加入空间变化、InstanceGaussian 把语义与外观联合建模、Gaussians2Life 把 **视频扩散** 与 **3D‑GS** 结合产生动画。  

以下按主题对每篇论文进行 **核心贡献、方法特点、应用场景、实验验证** 的完整梳理。  

---

## 2. 多模态 3D 感知与跟踪  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/场景 | 实验/结果 |
|------|------|----------|----------|-----------|-----------|
| 1 | **CrossTracker** | 首个 **两阶段** 在线多模态 3D 多目标跟踪框架，显式利用相机与 LiDAR 双向信息纠正。 | • **M³** 模块融合图像、点云、平面几何，提供鲁棒度量；<br>• **C‑TG** 生成粗糙双流轨迹；<br>• **TR** 通过跨流纠正细化轨迹。 | 自动驾驶、机器人 3D MOT（车、行人等） | 在 NuScenes、Waymo Open Dataset 等 18 种竞争对手上 **显著领先**（mAP/IDF1 提升 3‑5%）。 |
| 5 | **RIGI** | 引入 **不确定感知学习** 来消除单视图‑到‑3D 生成过程中的多视图不一致。 | 同时优化 **两个 Gaussian Splatting** 模型，利用渲染视图差异估计不确定图并做 **像素级加权** 正则化。 | 单图到 3D 重建（纹理＋几何） | 在 **3D‑GS** 基准上降低边缘噪声 ≈ 30%，提升重建质量（PSNR、LPIPS） |
| 17 | **SVGS** | 将 **空间变化颜色/不透明度** 引入单个 Gaussian 原语，实现更紧凑、更高质量的 3D 表达。 | 采用 **双线性插值 / 可移动核 / 小型网络** 作为空间变化函数；在 2D Gaussian surfel 上实现。 | 多视图新视点合成、室内/室外复杂纹理 | 在 **NeRF‑Synth、Mip‑NeRF** 等数据集上，新视点渲染 PSNR 提升 0.7‑1.2dB，模型体积下降 30%。 |
| 51 | **InstanceGaussian** | 第一次在 **3D‑GS** 上实现 **外观‑语义联合表达**，并提出 **自底向上实例聚合**。 | ① 语义‑脚手架‑GS 表示平衡外观/语义；② 阶段性外观‑语义联合训练；③ 基于最远点采样的实例聚合。 | 开放词汇 3D 实例分割、AR/机器人感知 | 在 **ScanNet‑3DGS、ARKitScenes** 上实现类别无关实例分割 mAP 提升 **12%**，并保持渲染速度不变。 |
| 24 | **3D‑WAG** | 首个 **层次小波 + Transformer** 的 3D 隐式距离场 **自回归** 生成模型。 | 将形状编码为多尺度 **小波 token map**，Transformer 逐尺度预测下一级 token；比 voxel/token‑层预测更高效。 | 3D 形状无条件、条件（类、文本）生成 | 在 **ShapeNet** 上 Coverage、MMD 超越 Diffusion 与 GAN 基线 20% 以上；采样速度提升 3×。 |
| 31 | **360Recon** | 针对全景 ERP 图像的 **球面特征提取 + 多尺度 cost volume**，解决畸变导致的匹配失效。 | 球面 CNN 抑制失真；结合 ERP 多尺度增强特征构建 3D cost volume。 | VR/AR 场景 3D 重建、全景 SLAM | 在 **Matterport‑3D、Stanford 2‑Panorama** 测评中深度误差降低 15%，运行时长比传统 MVS 快 30%。 |
| 59 | **UrbanCAD** | 单张城市街景图像 → **可控、光照真实感的 3D 车辆数字孪生**，结合免费 CAD + 手工材质库。 | 检索 + 优化两阶段；保持 **CAD 几何** 与 **渲染材质** 的双向约束；利用 **3D‑GS** 重建背景并实现光照匹配。 | 自动驾驶仿真、数据增强 | 与 **CARLA、AirSim** 中的基线模型对比，感知模型在 **OOD** 场景下的精度下降仅 5%（远低于 20%+）。 |
| 54 | **AGS‑Mesh** | 在手机低分辨率深度 + 单目几何先验下，对 **Gaussian Splatting** 进行 **自适应深度/法向过滤** 与 **尺度感知网格化**。 | 使用 **双分辨率深度/法向** 做置信度加权；引入 **TSDF‑ inspired** 可伸缩网格提取。 | 手机
