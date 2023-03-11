# 2023-03-10 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑03‑10 cs.CV 每日研究动态报告  

**数据来源**：本日 arXiv cs.CV 类别共 66 篇论文的标题与摘要（全部列于报告末尾）。  
**编写原则**：严格依据摘要信息，不作任何捏造；保留所有专有名词、模型/数据集/方法英文原词；面向非专业读者提供科普性解释；信息密度高，结构层次分明。

---

## Ⅰ. 当日热点研究方向概览  

| 热点方向 | 核心议题 | 代表性论文（编号） | 主要创新点概览 |
|----------|----------|-------------------|----------------|
| **多模态 / 视觉‑语言 (Vision‑Language, VL)** | 图像标注、检索、跨模态生成、OOD 检测 | 5、27、42、43 | ① **Tag2Text** 引入自学习图像标签提升 VLP 预训练；② **CLIP OOD 检测** 通过伪标签探针 (PLP) 使大规模 CLIP 在 OOD 上表现更好；③ **医学 VQA** 用前缀调优的语言模型实现开放式答案；④ **Accountable Text‑Visual Chat** 构建可拒绝不当指令的多模态对话数据集与模型。 |
| **少样本 / 弱监督学习** | One‑shot、few‑shot、弱标签、开放集、主动学习 | 2、3、15、20、30、35、43 | ① **Self‑Supervised One‑Shot Segmentation** 利用 StyleGAN 隐层的语义信息实现一次性分割；② **Iterative Few‑shot Semantic Segmentation** 仅使用图像级标签并通过 CLIP 生成粗掩码后迭代细化；③ **Boundary Fitting Attack** 利用决策边界信息提升攻击迁移率；④ **LEDetection** 在标签稀缺情形下通过伪标签和一致性学习提升 FSOD；⑤ **Bi3D** 将主动学习与跨域采样相结合，显著提升 3D 检测；⑥ **Self‑Paced OSDA** 通过自节奏学习自动划分已知/未知类阈值。 |
| **3D 重建、NeRF 与动态场景** | NeRF 低视角、动态部分发现、自由视角渲染、结构化 MPI、点云扩散 | 12、16、23、28、36、46、50、59、60 | ① **MovingParts** 使用拉格朗日视图实现动态场景分块；② **3D Cinemagraphy** 将 2D 动画提升到 3D 空间并解决空洞问题；③ **Self‑NeRF** 通过自蒸馏与不确定感知实现少视图 NeRF；④ **YOTO** 一次性训练实现多身份自由视点渲染；⑤ **Structural MPI (S‑MPI)** 用 Transformer 生成平面化三维层；⑥ **MVImgNet** 提供 6.5M 多视图图像，成为 3D 预训练的 “ImageNet”。 |
| **人体姿态 / 3D 人体网格恢复** | 从 2D 骨骼 / 压力图估计三维姿态、双手重建、运动捕捉 | 4、8、37 | ① **GATOR** 融合图注意力 Transformer 与运动解耦回归，捕获关节点‑顶点多重关系；② **Spatio‑temporal Masked Transformers** 用模糊压力点云估计姿态；③ **ACR** 通过注意力协作降低双手相互干扰，实现任意场景两手重建。 |
| **鲁棒性、域适应与对抗安全** | 数据腐蚀、长程交互、噪声标签、OOD 检测、对抗攻击 | 9、10、19、27、38、47、55、60、62 | ① **RVSE** 用语义保留的图像/文本增强提升检索鲁棒性；② **Mode‑Locking Theory** 从波形相位‑波长解释视觉长程交互机制；③ **GeNRT** 通过生成模型的噪声鲁棒训练实现 UDA；④ **CLIP PLP** 证明线性探针优于全微调；⑤ **NEST** 在 rPPG 中不依赖域标签提升跨域泛化；⑥ **Batch Styles Standardization** 用 Fourier 标准化消除批内风格差异，提升 SSL 的域不变性；⑦ **Adaptive PatchNCE** 在 H&E→IHC 颜色迁移中兼顾噪声标注；⑧ **MCROOD** 基于雷达的多类 OOD 检测；⑨ **Do we need entire training data for adversarial training?** 只对 “易受攻击” 子集做对抗训练即可大幅提速。 |
| **医学影像与生物特征测量** | 病理图像、组织切片、血流信号、轨迹预测 | 24、40、42、55、64 | ① **TAKT** 结合目标感知的知识转移提升全切片图像分类；② **Score‑Based Generative Segmentation** 用有符号距离函数 (SDF) 表示分割 mask，得到不确定性图；③ **Medical VQA** 通过前缀调优让语言模型直接生成医学答案；④ **Adaptive PatchNCE** 解决 H&E↔IHC 迁移中配对不一致；⑤ **Iris Longitudinal** 长期追踪证明儿童虹膜识别随年龄无性能下降。 |
| **结构化 3D / 点云与图网络** | 点云分类、几何扩散、装配、建筑模型细化 | 18、31、32、53、44 | ① **IC‑classifier** 用几何先验的 GNN 对工业部件进行局部/全局结构分类；② **OADP** 通过对象感知的知识提取与金字塔蒸馏提升开放词汇检测；③ **GECCO** 在点云扩散模型中加入几何投影；④ **Category‑Level Multi‑Part Assembly** 用层次图学习部件与接合点；⑤ **Semantic‑Preserving Building Model Refinement** 结合可视性分析与贝叶斯网络为 LoD3 建模。 |
| **其它创新** | 视图选择、单支网络、多模态单支、特征消除、超分评价、光学流、雷达 OOD、压缩感知、等 | 1、11、14、21、25、31、45、48、49、51、52、57、58、61、63、65、66 | 包括 **FHB 3D 病害检测**、**特征消除** 从生成模型中去除局部特征、**自监督 AU 检测**、**收据角点检测**、**输出层旁的池化策略**、**动态 Y‑KD** 防止增量学习遗忘、**难负样本平衡** 促进局部描述子学习、**单支多模态网络**、**视图选择 RL**、**StyleGANEX** 扩展到任意分辨率人脸、**新超分评价指标**、**语义光流**、**张量化自编码器用于压缩感知**、**双曲自节奏学习**、**ANN‑SNN 联合训练**、**球面一致性相机‑投影标定**等。  

> **总体趋势**：  
> 1. **“少标注 + 大模型”** 成为主流：从 StyleGAN 隐层、CLIP、Vision‑Language 预训练中抽取语义，配合自监督或自蒸馏，实现一次性或少样本学习；  
> 2. **NeRF 与动态图形的融合** 进一步深化：拉格朗日视图、结构化 MPI、自由视角渲染、少视图自进化等技术共同推动可编辑、可动态的 3D 场景重建。  
> 3. **跨模态与鲁棒性并进**：语义保留增强、风格标准化、噪声鲁棒 UDA、决策边界攻击、可解释 OOD 检测等，表明社区正把 **安全可靠** 纳入核心评估。  
> 4. **大规模多视图数据集**（MVImgNet、MIST、CHD 等）陆续发布，为 **2D↔3D、跨域、跨任务** 预训练提供统一基准。  
> 5. **医学与生物特征** 继续向 **可解释、少样本、跨域** 方向渗透，尤其在组织染色、rPPG、全切片图像分类等细分任务上。  

下面对每一方向进行更细致的 **代表性工作** 与 **技术亮点** 分析，并逐篇列出核心贡献。

---

## Ⅱ. 详细方向拆解与代表性论文

### 1️⃣ 多模态 / 视觉‑语言 (Vision‑Language)

| 编号 | 题目 | 任务/场景 | 方法核心 | 实验/结果 |
|------|------|-----------|----------|-----------|
| **5** | **Tag2Text** | VLP 预训练，提升视觉‑语言特征 | 通过从图文对中**自动学习图像标签器**，产生大规模无标注的标签，作为语义引导；标签覆盖对象外的多类概念。| 在多项下游任务（生成、对齐）均达到 SOTA，零样本表现接近全监督模型。|
| **27** | **Adapting CLIP for OOD Detection** | OOD 检测 | **伪标签探针 (Pseudo‑Label Probing, PLP)**：使用 CLIP 文本编码产生伪标签，线性层在不微调的情况下学习分类；并提出基于特征的对抗 OOD 攻击构造。| PLP 在 5 大 ImageNet 基准上提升 AUROC +3.4%，线性探针优于微调；但仍难检测对抗 OOD。|
| **42** | **Open‑Ended Medical VQA via Prefix Tuning** | 医学 VQA（开放式） | 将视觉特征映射为**可学习的 token 序列**，直接作为前缀喂给预训练语言模型；使用参数高效的前缀调优（Prefix‑tuning）。| 在 Slake、OVQA、PathVQA 上超越现有方法，且计算开销更低。|
| **43** | **Accountable Textual‑Visual Chat** | 多模态对话（图像生成+拒绝） | 构建 **CLEVR‑ATVC** 与 **Fruit‑ATVC** 两套数据，标注“拒绝执行”规则；采用离散 VAE 将图像压缩为 token，与文本一起喂入自回归 Transformer，实现图像重建 + 文本解释。| 在生成图像质量、答复准确率上取得显著提升，并展示模型在“不确定”或“违规”请求时的可解释拒绝行为。|

**趋势解读**：  
- **标签自学习**（Tag2Text）正逐渐取代手工或外部检测器；  
- **大规模对齐模型的迁移**（CLIP）在 OOD 与少样本设定上表现出了“线性探针优于全微调”的新规律；  
- **跨模态对话** 与 **医学 VQA** 正利用前缀调优及可离散化的图像 token，实现更高效的多模态生成与推理。

---

### 2️⃣ 少样本 / 弱监督学习

| 编号 | 题目 | 关键任务 | 创新点 |
|------|------|----------|--------|
| **2** | **Self‑Supervised One‑Shot Segmentation of StyleGAN Images** | 仅一次标注即可对 StyleGAN 合成图像分割 | 利用 GAN 生成器的多尺度隐藏特征，**对比聚类** + **像素级 swapped prediction loss**，实现 1.02% wIoU 超越半监督基线，推理加速 4.5×。|
| **3** | **Iterative Few‑shot Semantic Segmentation from Image‑Level Labels** | 只用图像级标签做少样本分割 | 首先 **用 CLIP 生成粗掩码**，随后 **支撑图‑查询图互相迭代细化**，在 PASCAL‑5i/COCO‑20i 达到或超越监督方法水平。|
| **15** | **Boosting Adversarial Attacks by Leveraging Decision Boundary Information** | 提升黑盒攻击迁移性 | 在 **决策边界附近** 采样梯度，提出 **Boundary Fitting Attack**，可与任意梯度攻击结合，提升对 CNN、Transformer 的成功率 5‑15%。|
| **20** | **LEDetection: Semi‑Supervised Few‑Shot Object Detection** | 同时稀缺 Base 与 Novel 标注 | 通过 **SoftER Teacher** 将伪标签与区域 proposal 一致性学习相结合，仅使用 10% Base 标注即可超过强监督基线，且不出现灾难性遗忘。|
| **30** | **Bi3D: Bi‑domain Active Learning for Cross‑domain 3D Object Detection** | 跨域 3D 检测的
