# 2023-07-18 · cs.CV · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑18 计算机视觉（cs.CV）每日科研动态报告**  
*来源：arXiv 第 1/1 部分，共 73 篇论文*  

---

## 一、热点方向总览  

| 方向 | 代表性论文（编号） | 关键技术关键词 |
|------|-------------------|----------------|
| **视频/时序建模与动作理解** | 1、5、15、33、48、52 | 简单算术时序模块（ATM）、层次上下文模型（HCM）、Action‑Prompt（APM）、双深度（Dual‑Depth）MVS、区域感知 NeRF、在线查询传播 |
| **医学影像半/自监督学习** | 2、6、16、36、71 | MixMatch、Evidential Inference（EVIL）、热红外水分割、跨模态报告蒸馏（CEIRD）、半监督 Cycle‑GAN |
| **图结构学习与点云处理** | 3、8、20、35、51、53 | 无监督图匹配、双向上投影、可学习邻域、像素级图注意、球面卷积、掩码‐代码本（MOCA） |
| **逆向成像 & 压缩感知** | 4、25、47、57 | 物理引导展开（PRL）、邻域解码器 & 斥力 UDF、运动感知 3D 分割、行为直方图 |
| **生成模型、潜在空间与图像复原** | 9、10、11、13、14、24、58、61、55 | ConViT、F/Z⁺ 融合潜在空间、迭代扩散（IDM）、多路径风格融合（FISTNet）、标记噪声鲁棒表情识别（LA‑Net）、双分支低光增强（LCDBNet）、SRGAN 对比、AnyDoor 零样本对象搬运、音频驱动说话人生成 |
| **轻量化 Transformer 与可解释性** | 18、26、45、46、69 | 关系加权‐切割（R‑Cut）、轻量 PLG‑ViT 改进、RepViT 轻量 CNN、点云匹配可解释性、跨域目标检测适配 |
| **多模态、跨任务知识蒸馏** | 21、32、38、42、43、44、67、68 | 条件传输对齐（PatchCT）、类关系蒸馏（CR‑KD）、Stable‑Diffusion 蒸馏（SDS‑CLIP）、目标检测蒸馏、3D 视觉定位蒸馏、无回归 IQA、皮肤病变对应定位、对象感知凝视检测 |
| **自动驾驶感知与定位** | 7、60、69、70 | 轻量矢量化地图定位（EgoVM）、端到端 3D 车道检测（GroupLane）、天气自适应检测、可控三维渲染 |
| **理论解释 & 数学模型** | 17、19、41、55、65 | Potts‑MGNet、算子分裂网络、Thiele 方程模拟自旋振荡、同步损失、360° 场景合成 |
| **其它有趣新颖工作** | 22、23、28、31、34、36、40、48、49、50、52、56、62、63、70、73 | 少量图像的可动画 NeRF（PixelHuman）、MONAS 调研、鸟类小目标检测挑战、跨模态 3D 检测、激光损伤弱监督分割、视觉概念评估（ViCE）、对抗贝叶斯数据增强、外科手术三元组检测、可控 3D 合成综述、手写认证对比学习 |

> **趋势解读**  
> 1. **“算术+时序” 与 “轻量化+模块化” 正在重塑视频理解**：ATM 通过四种简单算术运算实现低成本时序建模，HCM 证明在 Clip‑based 视频关系检测中，空间‑时间上下文比长片段建模更重要；同时轻量 ViT/Transformer（PLG‑ViT‑Lite、RepViT）在移动端与自动驾驶场景获得突破。  
> 2. **医学影像的半／自监督竞争格局趋于统一**：系统评估（论文 2）表明在严谨超参数调优后，MixMatch 仍是最稳健的半监督方案；EVIL 将 Dempster‑Shafer 不确定性引入分割，实现一次前向即得可信伪标签。  
> 3. **无监督图匹配与可微分组合求解成为热点**：通过黑盒可微分求解器（论文 3）实现端到端学习，标志着图匹配从强监督向自监督迁移。  
> 4. **生成式模型的“可解释/可控”演进**：从 GAN 潜在空间 (F/Z⁺) 到 Diffusion 蒸馏 (SDS‑CLIP) 再到 ViCE 自动视觉概念评估，研究者正尝试为黑盒生成模型提供度量与反馈机制。  
> 5. **跨模态蒸馏与联合学习继续渗透各细分任务**：CEIRD、PatchCT、CR‑KD 等工作展示了文本‑视觉、标签‑特征、类关系等多源信息在提升医学、检索、细粒度分类上的协同效应。  

---

## 二、代表性工作详细解读  

### 1. 视频时序与动作理解  

| 编号 | 论文题目 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|----------|----------|----------|------------|
| **1** | *What Can Simple Arithmetic Operations Do for Temporal Modeling?* | 提出 **Arithmetic Temporal Module (ATM)**：仅用加、减、乘、除四种算术在帧特征对之间产生“辅助时序线索”。 | ATM 采用 plug‑and‑play 方式，可直接挂在 CNN 或 ViT 主干的 stem 层；计算量极低。 | 在 Something‑Something V1/V2、Kinetics‑400 上分别取得 65.6 %、74.6 %、89.4 % Top‑1，显著优于多数复杂时序网络。 |
| **5** | *In Defense of Clip‑based Video Relation Detection* | 重新审视 **clip‑based** 视频关系检测，提出 **Hierarchical Context Model (HCM)**，在 **空间对象上下文** 与 **时间关系上下文** 上进行层次化建模。 | HCM 通过 **object‑based spatial** 与 **relation‑based temporal** 两级上下文聚合，克服 long‑term tubelet 的跟踪困难与信息压缩。 | 在 VidVRD 基准（**VID‑VRD** 与 **VID‑VRD‑2**）上刷新 SOTA，证明 clip‑tubelet 更灵活且性能更佳。 |
| **15** | *ActionPrompt: Action‑Guided 3D Human Pose Estimation With Text and Pose Prompting* | 引入 **Action Prompt Module (APM)**，在 2D‑to‑3D 姿态恢复中挖掘 **动作先验**（文本与姿态 Prompt）。 | 两大子模块：**Action‑related Text Prompt (ATP)** 将动作标签转化为语言嵌入；**Action‑specific Pose Prompt (APP)** 挖掘动作专属姿态模式并用于细化。 | 在 Human3.6M、MPI‑INF 等数据集上均提升 MPJPE 超过 5 mm，且可即插即用到主流 2D‑to‑3D 框架。 |
| **39** | *Fusing Hand and Body Skeletons for Human Action Recognition in Assembly* | 将 **低细节 Body Skeleton** 与 **高细节 Hand Skeleton** 融合，提升装配场景的动作辨识。 | 采用 **Transformer‑based cross‑attention** 将手部关键点信息与全身骨架特征有效对齐；实现 **动作‑级注意力**。 | 在自建装配动作数据集上相比仅使用 Body 或 Hand 骨架提升 7.3 % 准确率。 |
| **33** | *Constraining Depth Map Geometry for Multi‑View Stereo: A Dual‑Depth Approach with Saddle‑shaped Depth Cells* | **Dual‑Depth** 设计：每像素预测两条深度值并通过 **Saddle‑shaped Cells** 强化深度几何约束。 | 采用 **checkerboard 选择策略** 与新颖的 **双深度 loss**，强制深度图在局部呈振荡形状，从而提升细节恢复。 | 在 DTU、Tanks & Temples 上均取得前列排名，尤其在纹理稀疏场景显著降低误差。 |
| **48** | *Efficient Region‑Aware Neural Radiance Fields for High‑Fidelity Talking Portrait Synthesis* | 提出 **ER‑NeRF**：在 **Tri‑Plane Hash** 表示上加入 **Region Attention Module**，实现 **音频‑区域** 显式关联。 | 区域注意力对音频特征进行加权，确保局部嘴唇、眉毛等区域的同步；并采用 **Adaptive Pose Encoding** 解决头部‑躯干分离。 | 在 LRW、LRS3 数据上实现实时渲染（>30 FPS）且显著提升唇形同步度（LSE‑Score ↓ 0.12）。 |
| **52** | *OnlineRefer: A Simple Online Baseline for Referring Video Object Segmentation* | 打破 **离线‑Clip** 传统，提出 **OnlineRefer**：显式 **查询传播**（query propagation）实现帧间信息共享。 | 通过 **target cue**（语义 + 位置）在每帧更新，兼容 **半在线** 与 **完全在线** 两种模式；可接入任意视频 backbone。 | 在 Refer‑YouTube‑VOS、Refer‑DAVIS17 上分别得到 63.5、64.8 J&F，超越所有离线 SOTA。 |

### 2. 医学影像半/自监督学习  

| 编号 | 论文题目 | 核心贡献 | 方法亮点 | 实验与数据 |
|------|----------|----------|----------|------------|
| **2** | *Systematic comparison of semi‑supervised and self‑supervised learning for medical image classification* | 首次在 **统一实验协议** 下对 13 种半/自监督方法进行大规模对比（>20 000 GPU h）。 | 证明 **超参数调优** 在实际大小的验证集上仍然有效；**MixMatch** 在 4 大医学数据集上提供最稳定增益。 | 数据集：ChestX‑Ray14、CheXpert、ISIC‑2019、Retina‑ImageNet。MixMatch Top‑1 均提升 3‑5%。 |
| **6** | *EVIL: Evidential Inference Learning for Trustworthy Semi‑supervised Medical Image Segmentation* | 将 **Dempster‑Shafer 证据理论** 引入分割，实现 **一次前向推理** 即得 **不确定度** 与 **可信伪标签**。 | 与常规 **Monte‑Carlo Dropout**、**Ensemble** 相比，计算成本仅增加 10 % 并提供理论保证的置信度。 | 在 NIH‑Pancreas、BraTS、ISLES 上均达到或略超 SOTA（Dice ↑ 1.2 %）。 |
| **16** | *Online Self‑Supervised Thermal Water Segmentation for Aerial Vehicles* | 第一次针对 **近岸热红外** 数据提出 **在线自监督** 方法，利用 **纹理‑运动** 两大 cue 生成伪标签。 | 无需任何目标领域标注；在 **Jetson TX2** 上实现 25 FPS 实时分割。 | 在自建 **Aerial‑Thermal‑Nearshore** 数据集上，mIoU 达 78.3 %，优于用 1 k 标注图像训练的完全监督模型（mIoU 73.1 %）。 |
| **36** | *You've Got Two Teachers: Co‑evolutionary Image and Report Distillation for Semi‑supervised Anatomical Abnormality Detection in Chest X‑ray* | 通过 **跨模态报告蒸馏**（RPDLR、APCLR）实现 **双教师** 框架，强化视图‑报告对齐。 | 采用 **自适应 NMS** 动态校正伪检测框；报告分类模型为**辅助教师**，实现跨任务互促。 | 在 MIMIC‑CXR 上 mAP 提升 4.6 % ，并在少标注（5 %）情形下仍保持 86 % 检测召回率。 |
| **71** | *Semi‑supervised Cycle‑GAN for face photo‑sketch translation in the wild* | 引入 **Pseudo Sketch Feature** 与 **噪声注入** 两大技巧，解决 **Steganography** 问题并利用少量配对数据进行 **半监督** 学习。 | 小规模配对（<1 k） + 大规模无配对（>100
