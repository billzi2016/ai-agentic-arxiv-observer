# 2023-09-04 · cs.CV · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑04 cs.CV 研究动态报告**  
（共 69 篇论文，全部基于提供的标题与摘要撰写，未作任何虚构或推断）

---

## 一、热点方向概览  

| 方向 | 关键技术/模型 | 代表性论文 | 主要应用场景 |
|------|--------------|-----------|-------------|
| **自监督 / 弱监督 3D 感知** | EMR‑MSF、NeRF‑Adv3D、DiffHPE、RTPCA、TTC 数据集、TSTTC | EMR‑MSF、Adv3D、DiffHPE、Refined Temporal Pyramidal Compression‑and‑Amplification Transformer (RTPCA) | 单目场景流、3D 目标检测、3D 人体姿态提升、驾驶场景的 Time‑to‑Contact 估计 |
| **高效 Vision Transformer 与轻量化网络** | ExMobileViT、DAT、DAT++、Large Separable Kernel Attention (LSKA)、Deformable Attention Transformer (DAT++)、Parameter‑&‑Computation Efficient Transfer Learning (PCETL) | ExMobileViT、DAT++、LSKA、PCETL | 移动端图像分类、通用视觉特征提取、跨模态检索、低功耗部署 |
| **边缘计算 / 硬件加速** | FPGA‑智能相机、低资源实时行人检测、AdaptiveActivation、Instant Continual Learning of NeRF、On‑device 视野感知 | An FPGA smart camera implementation…、Real‑time pedestrian recognition…、AdaptiveActivation、Instant Continual Learning of NeRF | 无人机火灾监测、嵌入式视觉系统、资源受限的边缘 AI、持续学习的 3D 场景重建 |
| **合成数据 & Diffusion‑驱动的自监督** | SKoPe3D、DiffuMask‑增强（Diffusion‑Synthetic‑Training）、DiverseMotion、ControlMat、SMPLitex、Prompt‑driven 历史图像数据集 | SKoPe3D、Exploring Limits of Diffusion‑Synthetic Training、DiverseMotion、ControlMat、Prompt me a Dataset | 交通监控关键点、弱标注语义分割、文本驱动的人体动作生成、材质捕获、历史文献图像挖掘 |
| **多模态视频理解 & 视频任务** | 视频问答 grounding (NExT‑GQA)、SSVOD、PKG‑Net、Video‑Anomaly‑Detection、Sign‑Language‑Recognition、All‑In‑One Video Restoration (CDUN) | Can I Trust Your Answer? (NExT‑GQA)、SSVOD、Prior Knowledge Guided Network (PKG‑Net)、Cross‑Consistent Deep Unfolding Network (CDUN) | 视频问答可信度、半监督视频目标检测、异常检测、手语识别与翻译、全场景视频恢复 |
| **安全、鲁棒与对抗** | AdvRestore、Encrypted Patch Embeddings、Defensive Letter Design、Mahalanobis OOD、Watermark Injection | Improving Visual Quality and Transferability of Adversarial Attacks…、Multiple Encrypted Patch Embeddings、Toward Defensive Letter Design、On the use of Mahalanobis distance for OOD detection、Safe and Robust Watermark Injection | 对抗样本视觉质量与迁移、密钥式防御、字符防御、医学影像 OOD 检测、模型版权保护 |
| **通用表征 & 大模型适配** | MultiWay‑Adapter、DeViL、Universal Image Embeddings (UVI), NLLB‑CLIP、Vision‑Language PETL (PCETL) | MultiWay‑Adapter、DeViL、Towards Universal Image Embeddings、NLLB‑CLIP | 大语言模型跨模态适配、可解释视觉特征、跨域图像检索、低资源多语言检索 |
| **专业应用领域** | 野火分割、建筑轮廓提取、轴检测、光纤绳缺陷检测、超光场重建、植被高度图、孔隙空间分割、材料捕获、纹理估计 | An FPGA smart camera implementation…、Building Footprint Extraction…、Virtual Axle Detection (VADER)、Defect Detection in Synthetic Fibre Ropes、ImmersiveNeRF、Accuracy and Consistency of Space‑based Vegetation Height Maps、Segmentation of 3D pore space…、ControlMat、SMPLitex | 环境监测、遥感、桥梁健康、工业缺陷、沉浸式 AR/VR、森林动态监测、土壤孔隙模拟、材质库生成、人体纹理合成 |

---

## 二、代表性工作深度解析  

### 1. 自监督单目场景流 – **EMR‑MSF**  
- **核心贡献**：在仅使用两帧单目图像的情况下，提出 **Self‑Supervised Monocular Scene Flow**，并通过 **Ego‑Motion Aggregation Module** 引入刚性软掩码，仅利用静态区域估计相机运动，从而提供更可靠的 **ego‑motion**。  
- **创新点**：  
  1. **网络结构借鉴监督学习的高效设计**，克服了过去自监督方法的瓶颈。  
  2. **运动一致性损失 + 掩码正则化**，强化对静态区域的利用。  
  3. **梯度分离 (gradient detachment) 与增强视图合成**，提升训练稳定性。  
- **实验**：在 KITTI Scene Flow 基准上，SF‑all 指标提升 **44%**，深度、视觉里程计等子任务均超越先前自监督方法，逼近监督上限。

### 2. 轻量化 Vision Transformer – **ExMobileViT**  
- **核心思路**：在 **MobileViT‑S** 基础上，通过 **Early‑Attention‑Feature Averaging** 将早期注意力层的特征平均池化后 **扩展分类头的通道**，相当于把 “早期感受野信息” 直接注入最终全连接层。  
- **优势**：参数增幅仅 **≈5%**，却在 ImageNet 上取得明显的 Top‑1 准确率提升，保持 MobileViT 低功耗特性。

### 3. FPGA 智能相机用于无人机野火分割 – **FPGA Smart Camera Implementation**  
- **硬件‑算法联合**：将 **U‑Net** 剪枝、量化后参数削减 **90%**，并部署在 **Xilinx Ultra96‑v2 FPGA** 上，实现 **33.63 FPS**（原 8 FPS），且 **MCC=0.912、F1=0.915、HAF=0.870** 与全精度模型持平。  
- **意义**：提供一种 **低功耗、实时** 的边缘计算方案，为灾害现场的 **近距离** 监测奠定硬件基础。

### 4. 合成车钥点数据集 – **SKoPe3D**  
- **数据生成**：利用 **CARLA** 路侧视角合成 **25k** 张图像，提供 **33** 关键点、边框、跟踪 ID，累计 **150k** 辆车、**4.9M** 关键点。  
- **实验**：使用 **Keypoint R‑CNN** 进行基准训练，展示了 **Synthetic→Real** 的迁移潜力，填补了传统仅正面视角数据的空白。

### 5. 视频问答视觉 grounding – **NExT‑GQA**  
- **新构建**：在 **NExT‑QA** 基础上额外标注 **10.5k** 时间定位（grounding）标签。  
- **发现**：主流视觉‑语言模型（VLM）在 **答案** 上表现优秀，但 **视觉证据** 极其薄弱，说明模型更多依赖语言偏置。  
- **对策**：提出 **Gaussian Mask Optimization + Cross‑Modal Learning**，显著提升 grounding 能力和 QA 正确率。

### 6. 弱监督目标定位 – **Semantic‑Constraint Matching Transformer (SCMN)**  
- **问题**：CNN 在 WSOL 中局部感受野导致只激活目标最具辨识性的部位。  
- **方案**：① **局部 Patch Shuffle** 生成图像对，保证全局一致；② **Siamese Transformer 编码器**；③ **语义约束匹配模块** 对两张图的粗粒度 CAM 进行匹配，强制网络学习 **完整目标**。在 CUB‑200‑2011、ILSVRC 上均创 **SOTA**。

### 7. 跨域少样本分类 – **APPL**  
- **思路转变**：传统原型方法采用 support 实例平均；APPL **参数化原型学习**，将 support 特征拼接后通过可学习的网络输出类原型，并在 query 上加入 **原型正则化**。  
- **额外**：在目标域采用 **加权移动平均自训练 (Weighted‑Moving‑Average Self‑Training)** 的 **transductive** 微调。实验显示显著优于多项跨域 Few‑Shot 基线。

### 8. 3D 对抗样本生成 – **Adv3D**（NeRF‑基）  
- **创新**：把对抗纹理当作 **Neural Radiance Field** 学习目标，使攻击在 **任意视角** 仍能降低 3D 检测器的置信度。加入 **primitive‑aware sampling** 与 **semantic‑guided regularization** 实现 **3D patch** 攻击，同时提供 **对抗训练** 防御。  

### 9. 低资源实时行人识别 – **三路方案**  
- **方法**：改进 **LBP+AdaBoost**、优化 **HOG+SVM**、实现 **轻量级 CNN**。在 **1.8 GHz Intel i5** 平台上实现 **>5 FPS、>95%** 精度，展示了在 **CPU‑only** 环境下的可行性。

### 10. 适应类先验变化 – **Adapting Classifiers To Changing Class Priors**  
- **贡献**：提出 **基于分类器输出的先验估计** 方法，动态校正决策阈值，使模型在 **类分布漂移** 的实际部署场景（动物园、机场、交通监控）中保持 **高运行时准确率**。

### 11. 3D 人体姿态 – **RTPCA**  
- **结构**：在 Transformer 中加入 **Temporal Pyramidal Compression‑and‑Amplification (TPCA)**，提升时序特征的 **Key/Value** 表达；使用 **Cross‑Layer Refinement (XLR)** 消除块间信息丢失。  
- **成绩**：在人类姿态基准 **Human3.6M、HumanEva‑I、MPI‑INF‑3DHP** 上取得 **SOTA**，且计算开销极小。

### 12. Diffusion‑驱动的弱标注语义分割 – **Exploring Limits of Diffusion‑Synthetic Training**  
- **三大技巧**：① **可靠性感知的鲁棒训练**（借鉴弱监督）；② **全模型大规模预训练**（Synthetic ImageNet‑1k 像素标签） ③ **Prompt Augmentation** 与 **LoRA‑based Stable Diffusion 适配**，成功在 **PASCAL VOC、ImageNet‑S、Cityscapes** 上缩小真实‑合成差距。

### 13. 多样化人体动作生成 – **DiverseMotion**  
- **数据**：构建 **Wild Motion‑Caption (WMC)**，8 888 条动作 + 141 k 文本，使用 **Motion BLIP** 自动生成多样化描述。  
- **模型**：在 **Motion Discrete Diffusion (MDD)** 框架中加入 **Hierarchical Semantic Aggregation (HSA)**，兼顾 **动作质量** 与 **多样性**，在 **HumanML3D、KIT‑ML** 上取得 **SOTA**。

### 14. 无界沉浸式光场 – **ImmersiveNeRF**  
- **设计**：前景/背景分别使用 **两套辐射场** 与 **不同空间映射**，并通过 **自适应采样 + 分割正则化** 动态平衡两者的学习。  
- **数据**：推出 **
