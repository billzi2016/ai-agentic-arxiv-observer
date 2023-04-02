# 2023-03-29 · cs.HC · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑03‑29 cs.HC（Human‑Centric Computing）每日研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2023‑03‑29）在 cs.HC 类别下全部 8 篇论文的标题与摘要编撰，未加入任何未在摘要中出现的信息。  

---

## 一、当日热点方向概览  

1. **信任/不信任与可解释人工智能（XAI）**  
   - 关注点：从心理测量角度审视 *trust* 与 *distrust* 是否为独立构念。  
   - 代表论文：《Distrust in (X)AI -- Measurement Artifact or Distinct Construct?》

2. **生成式 AI 与沉浸式交互（AR/VR）**  
   - 关注点：将 **Text‑to‑Image** 生成模型引入增强现实（AR）设计流程、在学习管理系统（LMS）中实现低成本 VR/AR 内容编辑、以及通过 **PID 控制** 实时调节虚拟环境导航以降低 **cybersickness**。  
   - 代表论文：《Investigating the Design Considerations for Integrating Text-to-Image Generative AI within Augmented Reality Environments》《Modeling online adaptive navigation in virtual environments based on PID control》《Prospects for the implementation of an affordable VR/AR‑content management tool for Learning Management Systems》

3. **包容性设计与多维交互**  
   - 关注点：从使用人群、交互维度、情境等多角度系统化地思考技术的包容性。  
   - 代表论文：《Advancing Inclusive Design in Multiple Dimensions》

4. **触觉反馈在空间信息传递中的应用**  
   - 关注点：利用 **vibrotactile**（振动）错觉提供三维方向提示，降低对视觉的依赖。  
   - 代表论文：《HaptiX: Vibrotactile Haptic Feedback for Communication of 3D Directional Cues》

5. **图可视化的拓扑创新**  
   - 关注点：研究 **torus（环面）** 包裹的节点‑链接图的阅读策略，探讨用户视线分布及空间利用率。  
   - 代表论文：《Reading Strategies for Graph Visualizations that Wrap Around in Torus Topology》

6. **可穿戴情感识别的自监督多模态学习**  
   - 关注点：用 **Transformer** 与 **Temporal Convolution** 进行多模态特征融合，采用 **self‑supervised learning (SSL)** 预训练以克服标注稀缺。  
   - 代表论文：《Transformer-based Self-supervised Multimodal Representation Learning for Wearable Emotion Recognition》

---

## 二、代表性工作与核心贡献  

### 1. 《Distrust in (X)AI -- Measurement Artifact or Distinct Construct?》  

- **研究背景**：XAI 的核心动机是提升用户对 AI 系统的 *trust*，但现有信任测量面临概念分歧、实验任务过于简化、缺乏针对 AI 场景的验证问卷等问题。  
- **核心论点**：提出 *distrust* 可能是与 *trust* **独立** 的第二维度，而非仅为信任的反向量度。  
- **方法与证据**：通过回顾心理计量学文献，梳理已有的 *trust/distrust* 双维度模型，并对比 XAI 领域的测量工具，指出目前证据不足以排除 *distrust* 为真实独立构念的可能。  
- **意义**：呼吁 XAI 社区在实验设计与问卷开发时同步考虑 *trust* 与 *distrust*，为后续构念化与模型评估奠定更完整的心理学基础。  

### 2. 《Investigating the Design Considerations for Integrating Text-to-Image Generative AI within Augmented Reality Environments》  

- **研究目标**：系统化描述把 **Text‑to‑Image** 生成模型（如 DALL·E、Stable Diffusion）嵌入 **AR** 设计流程时的关键决策。  
- **方法**：采用 **focus‑group** 访谈（10 位行业专家），提炼出一套 **design space**，包括技术成熟度、交互控制、内容可编辑性、实时渲染要求、伦理与版权等指标。基于此构建一个 **原型流程**（prototype process），帮助实践者评估是否采用相应 GenAI 技术。  
- **创新点**：首次在 HCI 文献中提供 **GenAI‑AR** 的结构化设计框架，填补了“生成式内容如何在增强现实中落地”的理论空白。  
- **潜在应用**：可用于 AR 导览、交互式教学、创意设计等场景，帮助设计团队把握生成式 AI 的机会与风险。  

### 3. 《Modeling online adaptive navigation in virtual environments based on PID control》  

- **研究动机**：传统的降低 **cybersickness**（网络晕动症）的方法多为离线调参，缺乏对用户瞬时生理状态的响应。  
- **核心方法**：  
  1. **输入**：实时采集的 **electro‑dermal activity (EDA)** 作为晕动程度指标。  
  2. **模型**：基于 **Proportional‑Integral‑Derivative (PID) control** 的在线自适应导航系统，输出调节后的 **navigation acceleration**。  
  3. **学习关联**：先进行非自适应导航实验，收集 **EDA–加速度** 对；随后使用 **深度神经网络（DNN）** 学习两者之间的映射关系，网络超参数经 **Optuna** 自动搜索获得。  
  4. **优化目标**：通过仿真用户实验，将 **PID 参数** 设为优化变量，以 **最小化 EDA**（即最小化晕动）为目标函数。  
- **实验结果**：在模拟实验中，使用经优化的 PID 控制后，用户的 **EDA** 与 **motion sickness dose value (MSDV)** 均显著下降，表明在线适应可有效缓解晕动。  
- **贡献价值**：提供了从 **生理信号 → 控制模型 → 导航行为** 的闭环理论框架，为实时抗晕动技术提供了可复制的实现路径。  

### 4. 《Prospects for the implementation of an affordable VR/AR‑content management tool for Learning Management Systems》  

- **目标**：探讨在 **Moodle** 这类主流 **LMS** 中，面向非技术教师的 **VR/AR 内容编辑器** 的可行性。  
- **需求分析**：从功能、界面、外观三方面提出 **模块‑designer** 必须满足的条件，包括：  
  - **功能**：拖拽式场景构建、素材库管理、跨平台发布（WebXR/Android/iOS），以及对 **VR/AR** 交互逻辑的可视化配置。  
  - **界面**：友好且低学习成本，兼容屏幕阅读器等可访问性需求。  
  - **外观**：符合 Moodle 主题风格，支持多语言本地化。  
- **面向对象**：强调 **“unprepared users”**（即缺乏编程或三维建模经验的教师与课程开发者），因此把 **易用性** 置于技术性能之上。  
- **意义**：为教育技术提供了从 **内容创作 → LMS 整合** 的完整链路设想，预示着未来课堂中 **沉浸式学习** 的成本有望大幅下降。  

### 5. 《Advancing Inclusive Design in Multiple Dimensions》  

- **核心论述**：包容性设计必须在 **四个维度** 同时发力：  
  1. **受众（Populations）**：不同的文化、能力、年龄、性别等群体。  
  2. **主体（Who we are）**：研究者/设计者的背景、偏见与权力结构。  
  3. **交互可能性（Interaction possibilities）**：触觉、听觉、语音、眼动等多模态。  
  4. **情境（Context）**：使用场景的物理、社会与技术环境。  
- **提出的两大措施**：  
  - **系统性审视**：在项目早期使用结构化检查表覆盖上述四维。  
  - **持续参与**：邀请代表性用户在设计、实现、评估全流程中共同决策。  
- **价值**：提供了一个 **多维度框架** 与 **可操作的改进路径**，帮助 HCI 研究者在发表或产品开发时避免单维度的“包容性”口号化。  

### 6. 《HaptiX: Vibrotactile Haptic Feedback for Communication of 3D Directional Cues》  

- **动机**：视觉通道在复杂交互或视线受限时可能饱和，需借助 **vibrotactile**（振动）实现信息传递。  
- **设计方案**：  
  - **三种原型**：  
    1. 基于 **cutaneous rabbit illusion** 的 *pulse‑based* 变体（两种）  
    2. 基于 **apparent vibrotactile motion** 的变体  
  - **梯度映射**：将 **方向** 与 **强度/脉冲频率** 组合，以表达 **3D 方向 + 强度梯度**。  
- **用户实验**：结果显示 **cut‑rabbit pulse‑based** 方案在传递 **方向 + 梯度** 两类信息上表现最佳，验证了 **振动能够有效编码空间信息**。  
- **实际意义**：为 **AR/VR**、**机器人远程操控**、**盲人导航** 等场景提供了一种不依赖视觉的空间提示手段。  

### 7. 《Reading Strategies for Graph Visualizations that Wrap Around in Torus Topology》  

- **研究背景**：在 **torus（环面）** 拓扑下绘制的 **node‑link** 图可通过重复平铺（wrap‑around）减小视觉拥挤，但用户在跨边缘追踪路径时会面临困难。  
- **方法**：对先前受控实验收集的 **眼动数据** 进行 **视觉‑探索性数据分析**（visual‑exploratory data analysis），并基于发现的模式设计 **统计检验**。  
- **关键发现**：  
  - **非复制布局**（non‑replicated）会导致用户 **视线更多次在兴趣区域之间跳转**，即搜索成本更高。  
  - **全局视野**（full‑context）相比 **局部视野**（partial‑context）更有利于 **成功的视觉搜索**，但在 **空间利用率** 上仍有提升空间。  
- **设计启示**：在实现环面包装时，推荐 **适度复制**（partial‑context）配合视觉提示，以兼顾 **空间效率** 与 **路径可追踪性**。  

### 8. 《Transformer‑based Self‑supervised Multimodal Representation Learning for Wearable Emotion Recognition》  

- **任务挑战**：  
  1. **多模态融合**：穿戴式设备收集的 **心率、皮肤电、呼吸** 等信号维度多且时序特性强。  
  2. **标注稀缺**：情感标签昂贵且难以大规模获得，导致监督学习易过拟合。  
- **创新框架**：  
  - **Modality‑specific encoders**：使用 **Temporal Convolution** 为每种生理模态提取时间特征。  
  - **共享 Transformer encoder**：捕捉跨模态的 **intra‑modal** 与 **inter‑modal** 关联。  
  - **自监督预训练**：利用 **五种信号变换**（如加噪、时移、频谱扰动等）自动生成标签，设定 **signal‑transformation recognition** 为前置任务，以学习 **通用的多模态表征**。  
- **实验设置**：在自建的大规模未标记生理数据集上预训练；随后在 **three public emotion datasets** 上进行 **冻结** 或 **微调** 两种评估。  
- **结果**：在 **低数据量** 场景下，SSL 方法的 **准确率** 与 **鲁棒性** 均显著优于传统全监督基线，并刷新了多个数据集的 **state‑of‑the‑art** 记录。  
- **意义**：展示了 **自监督+Transformer** 在 **可穿戴情感计算** 中的强大潜力，为未来 **真实生活情感监测** 提供了可扩展的技术路径。  

---

## 三、共性分析与细分亮点  

| 方向 | 共性技术/概念 | 主要创新点 | 代表论文 |
|------|---------------|-----------|----------|
| **信任/不信任测量** | 心理计量学、问卷构念化 | 将 *distrust* 视为可能独立维度，提出测量框架的缺口 | [1] |
| **生成式 AI + AR/VR** | 大模型（Text‑to‑Image）、沉浸式交互、可视化编辑 | ① 设计空间模型（专家访谈） ② 在线PID自适应导航 ③ 低成本LMS编辑器 | [2]、[3]、[4] |
| **包容性设计** | 多维度审视（受众/主体/交互/情境） | 系统化审视框架 + 持续共创流程 | [5] |
| **非视觉感知（触觉/视线）** | Vibrotactile illusion、眼动追踪 | ① 基于cut‑rabbit的3D方向+梯度编码 ② Torus包装视线行为分析 | [6]、[7] |
| **自监督多模态学习** | Transformer、Temporal Conv、Signal Transformation | 用信号变换生成伪标签，实现跨模态表征学习，显著提升小样本性能 | [8] |

### 细分亮点  

- **测量方法论的转向**：第 1 篇明确指出 *distrust* 可能不是测量误差，而是需要独立量表的心理变量，这在 XAI 评价体系中是一次概念层面的深度反思。  
- **从离线到在线的抗晕动技术**：第 3 篇通过实时 EDA 反馈闭环控制，将传统的 “事后调参” 方式升级为 **实时自适应**，为未来 VR/AR 交互的安全性提供了新范式。  
- **生成式 AI 与交互设计的协同**：第 2 篇的设计空间模型把 **技术成熟度、交互控制、伦理风险** 等因素系统化，为学术与产业合作设定了明确评估标准。  
- **低门槛的沉浸式教学工具**：第 4 篇提出的 **Moodle‑插件** 概念，若实现，将极大降低教师进入 VR/AR 教学的技术门槛，推动沉浸式学习的普及。  
- **多模态自监督的跨场景适用性**：第 8 篇的框架不局限于情感识别，所用的 **signal‑transformation pretext task** 可迁移至其他生理或环境感知任务，展示了方法的通用性。  

---

## 四、值得关注的趋势与未来研究方向  

1. **双维度心理构念的测量标准化**  
   - 随着 XAI 越来越强调用户信任，*trust* 与 *distrust* 的独立测量工具将成为评估可解释性的必备基准。未来可能出现 **validated psychometric scales**（如因子分析验证的双向量表）以及 **跨文化适配** 研究。  

2. **生成式 AI 与沉浸式环境的深度融合**  
   - 从第 2 篇的 **design space** 到第 3 篇的 **实时控制**，显示出 **GenAI → 内容生成、交互适配 → 体验调节** 的完整链路。后续研究可能聚焦：  
     - **实时文本‑图像生成** 在移动 AR 端的 **latency** 与 **能耗** 优化；  
     - **生成式内容的可信度评估**（防止误导或偏见）；  
     - **自适应内容生成** 与 **用户
