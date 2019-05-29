# 2019-05-28 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2019‑05‑28 **Computer Vision (cs.CV)** 当日研究动态报告  

**报告撰写者：** arXiv 学术舆情分析师  
**数据来源：** arXiv 2019‑05‑28 当日 cs.CV 类别全部 39 篇论文的标题与摘要  

---

## 1. 引言  

5 月底的 Computer Vision 版面呈现出 **“多尺度融合”“生成模型的可逆性与跨域鲁棒性”“大规模半监督学习与模型压缩”** 等四大技术热点。与此同时，**医学影像诊断**、**多模态视频理解**、**视觉关系/场景图** 以及 **非传统视觉应用（如法医、火灾检测）** 等领域的实际需求驱动了大量创新方法的提出。下面我们按照技术路线和应用场景对全部 39 篇工作进行系统梳理，力求让非专业读者也能把握核心贡献与潜在影响。

---

## 2. 热点方向概览  

| 方向 | 代表性论文 | 核心技术点 | 典型数据集/实验 |
|------|------------|------------|-------------------|
| **A. 医学影像诊断与分析** | [1]、[25]、[26]、[14]、[8]、[27] | 多尺度残差网络、纹理 CNN、深度分割、弱监督教师‑学生、视觉关系辅助 | BreaKHis、Thermo‑pipe、COPD‑CT、NTU‑Nipple、ImageCLEF‑VQA‑Med |
| **B. 可逆/联合生成模型及其逆问题** | [2]、[10]、[12]、[30] | Joint GAN（图像+标签）、Invertible Neural Networks、跨域对抗扰动、字符‑基 Video‑GAN | CIFAR‑10/100、STL、ImageNet、Video‑Speech (500‑word) |
| **C. 大规模半监督学习与可扩展特征嵌入** | [4]、[13]、[24]、[31] | Local Label Propagation、批量 OCR 错误聚类、Video Instance Embedding、方向信息注册 | ImageNet、多语言书籍、Kinetics、Diffusion‑Weighted MRI |
| **D. 时空动作定位与视频理解** | [3]、[18]、[35]、[36] | Progressive Cross‑Stream Cooperation、光流特征幻觉、胶囊网络+IMU、跨任务 Video‑QA | UCF‑101‑24、J‑HMDB、Ego‑vision + IMU、TVQA |
| **E. 视觉关系、场景图与非局部建模** | [5]、[6]、[21]、[20] | Contextual Translation Embedding、LatentGNN、对象嵌入检索、组合模型 + DCNN | Visual Genome、VRD、OE‑SIR、Occluded Object Benchmarks |
| **F. 模型压缩、低精度与高效推理** | [9]、[15]、[17]、[22]、[37]、[38] | Out‑In‑Channel 稀疏、扩展‑收缩低精度训练、在线滤波聚类、轻量化 FireNet、动态分布剪枝、频率解释 | ImageNet‑1K、SVHN、CIFAR‑10/100、IoT‑Fire、MobileNet‑like 搜索 |
| **G. 跨域泛化与鲁棒性** | [12]、[28]、[34]、[38] | 域不变对抗函数、未见域图像对齐、Universal NVP、 高频成分与泛化 | Paintings/Cartoons/Medical → ImageNet、MNIST‑M、RGB→Depth/X‑Ray |
| **H. 多模态/跨任务学习** | [16]、[29]、[32]、[33]、[39] | 弱监督尺寸‑Fit、事件序列推理、概率姿态估计、记忆保持、合成数据+Domain Randomization | 时装图片、Blocksworld、Pix3D/ShapeNet、跨数据集表情、League of Legends |

上述八大方向并非彼此孤立，许多工作在 **特征共享、教师‑学生框架、以及可解释性分析** 等层面交叉，例如 **[4]** 与 **[9]** 都利用 **稀疏/局部几何** 来提升大规模学习的可扩展性；**[12]** 的跨域对抗扰动与 **[28]** 的未见域对齐均围绕 **无标签域适应** 进行探索。

---

## 3. 代表性工作细分  

### 3.1 医学影像诊断与分析  

| 论文 | 任务 | 方法亮点 | 实验结果 |
|------|------|----------|----------|
| **[1] Case‑Based Histopathological Malignancy Diagnosis using Convolutional Neural Networks** | 乳腺组织病理图像的恶性/良性分类（多尺度） | 将 **Deep Residual Network** 设计为 **case‑based**：每个病例由所有放大倍率的图像序列组成；网络在 **多尺度特征融合** 上模仿病理专家的阅读流程。 | 在 **BreaKHis** 数据集上超越现有单尺度 **state‑of‑the‑art** 方法。 |
| **[25] Texture CNN for Thermoelectric Metal Pipe Image Classification** | 检测金属管内部腐蚀纹理 | 提出 **Texture CNN (TCNN)**，用 **可学习的纹理卷积核** 替代传统 **LPQ/Haralick** 手工特征；网络结构极简，仅数层。 | 在管道腐蚀等级分类上达到 **99.20%** 准确率，且模型体积远小于手工特征管道。 |
| **[26] Texture CNN for Histopathological Image Classification** | 乳腺活检组织良恶性判别（数据稀缺） | 同样采用 **TCNN**，专注于 **纹理表达**，参数量比普通 ResNet 更低，适合小样本医学数据。 | 在 **BreakHis** 上取得约 **90%** 的二分类准确率。 |
| **[14] PHT‑bot: Deep‑Learning based system for automatic risk stratification of COPD patients** | 基于胸部 CT 自动测量肺动脉 / 主动脉直径比，以评估肺动脉高压风险 | 两阶段：① **Slice Selection** 网络定位最合适的横断面；② **Segmentation** 网络分割 PA 与 Ao；结果经 **Pearson 相关系数** 验证，分别为 **0.93 / 0.92**。 | 首个全自动、端到端的 COPD 高危筛查系统。 |
| **[8] The Nipple‑Areola Complex for Criminal Identification** | 法医中使用 **NAC** 进行犯罪者辨识 | 构建 **NTU‑Nipple‑v1** 数据集（2732 张 428 人），评估 **Deep CNN** 与 **Hand‑crafted** 特征；结果显示 **NAC** 可作为可辨别特征。 | 为儿童性犯罪取证提供新生物特征。 |
| **[27] Leveraging Medical Visual Question Answering with Supporting Facts** | 医学图像 VQA（多模态） | 提出 **Supporting Facts Network (SFN)**，使用 **Transfer Learning + Multi‑Task Learning** 将上游任务（如属性检测）信息迁移到更难的下游任务。 | 在 **ImageCLEF‑2019 VQA‑Med** 验证集上 F1 提升 **18 分**，整体排名第七。 |

**总体趋势**：  
- **多尺度/多视角融合**（[1]）与 **纹理专用网络**（[25],[26]）成为应对医学图像小样本、噪声高的主要手段。  
- **端到端自动化**（[14]）展示了深度学习在传统手工测量领域的替代潜力。  
- **弱监督或跨模态**（[27]）开始用于补足标注稀缺的医学 VQA 场景。  

---

### 3.2 可逆/联合生成模型及其在逆问题中的应用  

| 论文 | 目标 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **[2] JGAN: A Joint Formulation of GAN for Synthesizing Images and Labels** | 同时生成图像与对应标签 | 将 **GAN** 从 **conditional** 迁移至 **joint** 分布建模；可 **鲁棒噪声标签**，并利用任意弱标签提升无条件生成质量。 | 在 **CIFAR‑10/100、STL** 上使用最新 GAN 架构，取得比传统 conditional GAN 更好的 FID 与标签一致性。 |
| **[10] Invertible generative models for inverse problems** | 将可逆网络用于 **去噪、压缩感知、图像修复** | 使用 **Invertible Neural Networks (INN)**，保证 **零表示误差**；在压缩感知中通过 **高似然正则化** 或 **初始化** 提升恢复质量。 | 在 **compressive sensing** 中，INN 超越稀疏先验；对 **罕见特征**（out‑of‑distribution）图像重建优于 GAN。 |
| **[12] Cross‑Domain Transferability of Adversarial Perturbations** | 生成 **域不变** 对抗扰动，可在完全不同数据集之间迁移 | 采用 **生成网络 + relativistic loss** 学习 **instance‑agnostic** 扰动；在 **Paintings、Cartoons、Medical** → **ImageNet** 上成功率接近 **99%**（ε ≤ 10）。 | 在白盒、黑盒均刷新 **transferability** 纪录。 |
| **[30] Video‑to‑Video Translation for Visual Speech Synthesis** | 将 **视频 → 视频** 的跨域翻译用于 **口型合成** | 基于 **StarGAN** 的缺陷，提出 **character‑based GAN (ViSpGAN)**，使用 **字符编码** 作为跨域条件，支持 **500** 个单词的多域翻译。 | 在自建口型数据集上实现同步口型视频输出，首次在 **video‑to‑video** 任务中达到大词表规模。 |

**总体趋势**：  
- **联合建模**（图像+标签）提升了对 **弱标签** 与 **噪声** 的容错能力（[2]）。  
- **可逆网络** 通过 **无表示误差** 为传统逆问题提供更稳健的先验（[10]），并在 **跨域对抗** 中展现强大泛化（[12]）。  
- **跨模态字符编码** 为 **视频翻译** 打开新路径，显示文字信息可以高效驱动视觉生成（[30]）。

---

### 3.3 大规模半监督学习与可扩展特征嵌入  

| 论文 | 任务 | 方法核心 | 数据/结果 |
|------|------|----------|-----------|
| **[4] Local Label Propagation for Large‑Scale Semi‑Supervised Learning** | 在 **ImageNet** 上的半监督学习 | 1) 用深度网络学习 **共同潜在空间**；2) 基于 **局部几何**（距离＋密度）进行 **伪标签传播**；3) 交替 **网络训练 ↔ 标签传播**。 | 在 **ImageNet** 上显著超越前沿可扩展半监督方法；在 **Places‑205** 上迁移表现同样优秀。 |
| **[13] A Cost Efficient Approach to Correct OCR Errors in Large Document Collections** | 大规模文档 OCR 错误批量修正 | 将 **相同单词** 按 **聚类** 共同纠错，利用文档集合的重复结构；支持 **全自动** 与 **人机交互** 两种模式。 | 在多语言图书上实现 **≥70%** 的人工校正工作量削减，错误纠正接近完美。 |
| **[24] Unsupervised Learning from Video with Deep Neural Embeddings** | 通过视频自监督学习视觉特征 | 推广 **Video Instance Embedding (VIE)** 框架，将 **多流时间网络** 与 **强大无监督损失** 结合；同时学习 **静态** 与 **动态** 表示。 | 在 **Kinetics** 动作识别、**ImageNet** 迁移任务上均刷新无监督基准。 |
| **[31] Information‑Theoretic Registration with Explicit Reorientation of Diffusion‑Weighted Images** | DWI 图像配准
