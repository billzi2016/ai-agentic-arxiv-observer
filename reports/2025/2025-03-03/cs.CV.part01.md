# 2025-03-03 · cs.CV · Part 1/1

> 论文数：101 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑03 cs.CV 报告**  
（共 101 篇论文，约 2 400 字）  

---

## 一、热点方向概览  

| 方向 | 关键技术 | 代表性论文（篇号） | 主要应用场景 |
|------|----------|-------------------|--------------|
| **1. 大模型与扩散模型的融合** | Direct Discriminative Optimization (DDO)、Diffusion‑guided 3D 重建、文本‑对齐 Codebook、跨模态自蒸馏 | 5、30、37、45、86、97 | 文本‑图像/视频生成、视觉检测、跨域迁移 |
| **2. 多模态交互与生成** | 统一交互式生成（WeGen、FoX、MCoT）、视频‑对象合成（VideoHandles、ToLo） | 10、45、6、80 | 设计助理、交互式内容创作、布局‑到‑图像 |
| **3. 3D 感知、SLAM 与重建** | Fourier‑Gaussian Splatting、Patch3D、Patch‑Cut/Match、PRENOM、OpenGS‑SLAM、MUSt3R、LiteGS、OnlineAnySeg | 7、4、35、66、76、79、25、46 | 实时定位、稠密建图、低成本 3D 重建 |
| **4. 医疗影像与视觉‑语言** | Med‑LEGO、ACCORD、SPARCL、RLAD、PA‑CLIP、OFF‑CLIP、Primus、Abn‑BLIP | 17、11、18、23、43、88、89、94 | 诊断个性化、异常检测、报告生成 |
| **5. 远程感知与特殊光谱** | SAR‑MixMAE、DifIISR、Near‑Infrared Deblurring+Event Denoising、Road‑Boundary Radar、Spectral Foundation Model | 21、22、24、91、73 | SAR、红外、雷达、光谱图像分析 |
| **6. 图像恢复、去噪与去雾** | PGH²Net、Wavelet‑Desnowing、AutoLUT、CacheQuant、RDMD、Res‑SRDiff、GCM‑DET | 14、49、36、47、41、65、34 | 去雾、除雪、超分辨率、金属缺陷检测 |
| **7. 高效、轻量化网络** | Vision‑Mamba、SCSegamba、ViKANformer、SAVSS、GRPO、AC‑Lite、LiteGS、AutoLUT | 8、12、38、48、58、25、36 | 结构裂纹、轻量分割、图像字幕、压缩感知 |
| **8. 数据集、基准与标注** | AGDDO15、Replay‑Layout、AirRoom、Open‑Insect、HarmonySet、VideoUFO、PixNet、RE‑Search | 3、9、13、81、83、84、51、26 | 变形对象、全景布局、室内 ReID、昆虫 OSR、视听对齐 |
| **9. 可解释性、提示学习与隐私** | Proto‑RSet、Diversity‑Covariance Prompt、ClipGrader、Watch‑Out‑Your‑Album、GRPO、Visual‑RFT | 2、61、101、28、48、87 | 可解释模型、Few‑shot Prompt、标注质量、隐私泄露防护 |
| **10. 机器人与人机交互** | OS‑AGDO、SemGeoMo、KeyFace、AI‑Driven Kitchen Relocation、Air‑Drawing、Fall‑Detection | 3、42、82、62、60、56 | 变形物体抓取、动作生成、手势、室内导航、跌倒监测 |

> **总体趋势**：  
> 1) **大模型向跨模态、跨任务统一**（WeGen、FoX、MCoT）正成为主流，模型不再局限于单一视觉或文本任务。  
> 2) **扩散模型由生成转向感知与加速**（DDO、CacheQuant、Generalized Diffusion Detector），实现“生成‑驱动‑感知”。  
> 3) **3D 高效建图**（FGS‑SLAM、Patch3D、OpenGS‑SLAM、LiteGS）结合频域或稀疏‑稠密双图，实现实时与高质量并存。  
> 4) **医‑视产联动**（Med‑LEGO、ACCORD、PA‑CLIP）通过概念解耦、元学习等手段提升少样本诊断与个性化。  
> 5) **数据与基准的多样化**（AGDDO15、Open‑Insect、VideoUFO）为新任务提供了大规模、真实标签的支撑。

---

## 二、代表性工作细节  

### 1) **Direct Discriminative Optimization (DDO)**【5】  
- **核心贡献**：提出一种统一框架，将 **MLE**（正向 KL）生成模型转化为 **GAN** 判别器，直接通过 **reverse KL** 与自生成负样本进行微调。  
- **方法亮点**：不需要生成器‑判别器的交叉训练，只需一次 **self‑play** 迭代即可，每轮耗时 <1% 预训练周期。  
- **实验**：在 CIFAR‑10、ImageNet‑64/512 上把 **EDM** 的 FID 从 1.79/1.58/1.96 降至 1.30/0.97/1.26，显著提升。  

### 2) **Proto‑RSet**（Rashomon Sets for Prototypical‑Part Networks）【2】  
- **核心贡献**：通过在同一训练集上一次性搜索 **Rashomon 集**（大量等效 ProtoPNets），实现对原型网络的 **实时编辑**，避免昂贵的重训练。  
- **实验**：在鸟类识别和皮肤癌任务中成功去除合成偏差，普通用户即可即时纠错。  

### 3) **Patch3D**（基于 Fence Theorem 的 3D 异常检测前处理）【4】  
- **理论**：**Fence Theorem** 把预处理抽象为 **语义隔离**（最大化跨语义抑制 + 语义空间对齐）。  
- **实现**：两阶段 **Patch‑Cutting** + **Patch‑Matching**，在 **Anomaly‑ShapeNet** 与 **Real3D‑AD** 上验证，语义划分越细致，点级 AD 准确率越高。  

### 4) **ViKANformer**【12】  
- **创新**：将 **Kolmogorov‑Arnold Network (KAN)** 替代传统 ViT 的 MLP，提供 **单变量函数展开** 的非线性建模能力。  
- **实验**：在 MNIST 上 **SineKAN、Fast‑KAN** 达到 97%+ 准确率，尽管训练时间增加，但展示了 KAN 在小规模视觉任务的潜力。  

### 5) **AirRoom**（基于对象的室内 ReID）【13】  
- **方法**：多层次对象特征金字塔（全局 → 目标块 → 分割 → 关键点）配合 **粗到细检索**。  
- **数据**：四套新建数据集 **MPReID / HMReID / GibsonReID / ReplicaReID**，在 mAP/Recall 上提升 **6%–80%**。  

### 6) **WeGen**（交互式多模态生成）【10】  
- **系统**：统一 **生成 ↔ 理解**，在 **聊天** 中迭代生成/修正，支持 **少描述** 想象力和 **参考图** 保持一致性。  
- **数据**：大规模互联网视频 + 自动标注的 **动态描述**，实现 **创意设计 Copilot**。  

### 7) **ACCORD**（概念耦合解耦）【11】  
- **分析**：概念耦合来源于 **两类依赖差异**（文本‑图像、噪声‑先验），分别用 **Denoising Decouple Loss** 与 **Prior Decouple Loss** 对抗。  
- **效果**：在少量参考图的 Text‑to‑Image 个性化任务上，兼顾 **文本控制** 与 **个性化保真度**。  

### 8) **FGS‑SLAM**（Fourier‑Gaussian Splatting SLAM）【7】  
- **技术**：在 **频域** 估计高斯分布的 **先验**，实现快速收敛；稀疏图 **GICP** 用于定位，稠密图用于渲染。  
- **性能**：36 FPS，兼顾 **Replica** 与 **TUM‑RGBD** 的定位与建图精度。  

### 9) **SCSegamba**（轻量化裂纹分割）【8】  
- **模块**：**SAVSS**（结构感知状态空间）+ **GBC**（门控瓶颈卷积）+ **SASS**（结构感知扫描），参数仅 2.8 M。  
- **数据**：多个结构裂纹基准，F1=0.8390，mIoU=0.8479，领先 SOTA。  

### 10) **SemiLayout360**（半监督全景布局估计）【9】  
- **创新**：引入 **全景布局先验** 与 **全景畸变先验**，形成 **协作扰动**（Panoramic Collaborative Perturbations）。  
- **结果**：在 **Matterport3D、ZInD、Stanford 2D‑3D** 三大基准上超越当前最优。  

### 11) **MED‑LEGO**（医学模型模块化）【17】  
- **思路**：把多个 **专科模型** 视作 **LEGO 块**，利用 **SVD‑LoRA** 捕捉每块的特征，合并后无需重新训练即可 **增删诊断能力**。  
- **参数**：仅 0.18% 的全模型参数，实现跨域/跨任务的强迁移。  

### 12) **SPARCL**（合成细粒度 Vision‑Language 数据）【18】  
- **三大挑战**：高效生成、文字‑图像精确对齐、保持真实外观。  
- **方案**：**特征注入 + 样式迁移 + 自适应 margin loss**，在 **CLIP** 上提升 8%+ 组合准确率。  

### 13) **PA‑CLIP**（伪异常感知异常检测）【43】  
- **框架**：用 **伪异常** 构造记忆库，双尺度特征聚合 + 两个记忆库（普通‑伪异常），显著降低 **误报**。  

### 14) **CacheQuant**（扩散模型全方位加速）【47】  
- **两层优化**：**模型缓存调度**（DP） + **量化误差校正**（分步纠正），实现 **5.18×** 加速、4× 压缩，CLIP‑Score 仅下降 0.02。  

### 15) **LiteGS**（3D‑Gaussian‑Splatting 训练加速）【25】  
- **系统‑算法协同**：**Warp‑Based Raster** + **Morton 排序‑Cluster‑Cull‑Compact** + **不透明度渐变密度准则**，整体训练提速 **13.4×**，质量不降。  

### 16) **OnlineAnySeg**（在线零样本 3D 分割）【46】  
- **关键**：**体
