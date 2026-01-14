# 2026-01-13 · cs.CR · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑13 cs.CR（计算与推理安全）研究动态报告**  
（共 17 篇论文，按研究热点分组并逐篇解读）

---

## Ⅰ. 热点概览

1. **AI 大模型安全与知识产权保护**  
   - 传统后门指纹面临高‑perplexity、易被检测等缺陷；本文提出 **“撤销式指纹”(ForgetMark)**、**“双层嵌套指纹”(DNF)** 等新范式，转向 **目标性遗忘** 或 **层次化风格触发**，实现更低感知度与更强鲁棒性。  
   - 同时出现 **侧信道攻击** 与 **内存重排计时攻击**（Double Strike、Memory DisOrder）对 DNN 权重、模型执行路径进行抽取，说明 **硬件层面** 仍是模型 IP 防护的薄弱环节。

2. **网络/物理系统的去中心化防护与攻击模拟**  
   - 区块链被用于 **固件完整性验证**（以太坊）以消除单点失效；  
   - **APT 多视图协同图学习**（APT‑MCL）与 **DRL 诱骗攻击**（Baiting AI）展示了 **图谱分析** 与 **强化学习** 在攻击/防御两端的最新进展。  
   - 对 **UAS Traffic Management**（UTM）系统的系统化安全调查提供了完整的威胁–防御矩阵。

3. **隐私、数据安全与合规**  
   - 在 **合成数据** 与 **属性基加密（ABE）** 场景下，分别探讨了 **veterinary EHR 去标识化** 与 **体感视频点云 DRM** 的可行性与局限。  
   - **AI 伴侣的隐私管理** 与 **LLM 主动威胁情报抽取** 体现了从 **个人层面** 到 **企业层面** 的隐私治理需求。  

4. **密码学与统计估计**  
   - 提出 **最大环面距离码（MTD）** 以降低后量子方案（Kyber）中的解密失败率。  
   - 对 **随机响应（RR）** 的最大似然估计给出闭式公式，解决了传统去偏差方法产生负值的问题。

5. **传统恶意软件检测方法的复现与多模态提升**  
   - 对 **API 调用频率+随机森林** 的经典恶意软件检验进行严格复现，验证了其可重复性。  
   - **图像‑文本多模态深度学习**（MASH、APK Image + Text）提升了 Android 恶意软件识别与 AI 生成文本检测的鲁棒性。

---

## Ⅱ. 详细论文解读及贡献

### 1. AI 大模型安全与知识产权保护

| 编号 | 论文 | 关键贡献 | 方法核心 | 任务场景 | 实验与结果 |
|------|------|----------|----------|----------|------------|
| **[2] ForgetMark** | 提出 **ForgetMark**：通过 **目标性遗忘（targeted unlearning）** 在 LLM 中植入不可见的指纹。 | - 构建人类可读的 **key–value** 对库；<br>- 使用 **LoRA** 适配器在保留模型总体性能的同时抑制特定键对应的输出。<br>- 指纹验证通过 **概率遗忘痕迹**（likelihood + semantic evidence）实现，兼容黑/灰盒访问。 | - 先用 **assistant model** 与 **predictive‑entropy ranking** 生成指纹库；<br>- 轻量 LoRA 训练仅调整少量参数；<br>- 通过聚合 **likelihood** 与 **semantic similarity** 计算指纹成功率。 | - 在多种模型（包括 LLaMA、Falcon）上实现 **100% 所有权验证**。<br>- 与传统后门指纹比较，**检测率下降 30% 以上**，对模型合并与增量微调拥有更好鲁棒性。 |
| **[3] DNF** | **Dual‑Layer Nested Fingerprinting (DNF)** 将 **风格线索** 与 **隐式语义触发** 组合，形成层次化的黑盒指纹。 | - 第一层：在特定 **domain‑specific stylistic cues**（如代码风格、用词偏好）中嵌入；<br>- 第二层：利用 **semantic triggers**（不易被过滤的自然语言片段）激活后门。<br>- 采用 **层次化验证**，提高指纹激活率且降低触发输入的 perplexity。 | - 在 Mistral‑7B、LLaMA‑3‑8B‑Instruct、Falcon3‑7B‑Instruct 上部署。 | - **完美激活**（100%）且 **下游任务性能无损**。<br>- 对比已有后门方法，**触发文本 perplexity 降低约 40%**，对 **增量微调** 与 **模型合并** 的抗破坏性提升约 20%。 |
| **[10] Double Strike** | 揭示 **MACPRUNING**（基于近似计算的 DNN 侧信道防护）存在 **控制流依赖** 漏洞，可通过 **pre‑processing** 绕过并恢复关键权重。 | - 通过分析 **pruning decision 的分支条件**（控制流）提取隐藏的权重选择信息。<br>- 结合 **ChipWhisperer‑Lite** 实测，对 **第一层前 8 个权重** 完成 96% 恢复；借助 **微架构泄露** 可达 100%。 | - 目标模型：使用 **MACPRUNING** 防护的 MLP。 | - 实验证明 **近似计算防护** 在实际硬件上并不等价于传统遮蔽；攻击者只需 **两步预处理 + SCA** 即可重建关键权重。 |
| **[12] Memory DisOrder** | 首次将 **内存重排** 用作 **计时器无关的侧信道**，实现跨进程信息泄漏。 | - 通过 **fuzzing** 发现多平台（X86/Arm/Apple CPU, NVIDIA/AMD/Apple GPU）在高负载时出现显著 **memory re‑ordering**。<br>- 利用该现象构建 **隐蔽信道**（covert channel）与 **应用指纹**（如 DNN 架构辨识）。 | - 在 Apple M3 GPU 上实现 **16 bit/s**、95% 准确率的隐蔽信道。<br>- 通过 **系统调度与缓存冲刷**，在 X86 CPU 上实现 **≈30 Kb/s** 速率。 | - 证明 **Relaxed Memory Model** 本身可被用于侧信道，提示编译器/硬件需在安全关键场景重新评估内存模型放宽程度。 |

**共性与趋势**  
- **从显式后门向隐式痕迹转变**：ForgetMark 采用“忘记”而非触发，DNF 通过风格触发降低感知度；这表明指纹技术正向 **更低可检测性、可定量评估的方向** 发展。  
- **硬件层面侧信道继续发酵**：Double Strike 与 Memory DisOrder 均展示 **控制流、内存重排** 等微观硬件细节可被攻击者利用，提示未来防护需要 **硬件‑软件跨层协同**（如微码层面随机化、侧信道屏蔽）。  
- **评估更趋真实**：所有工作均在 **真实硬件/实际模型**（以太坊 Sepolia、ChipWhisperer、Apple M3 GPU）上完成实验，强化了可落地性。

### 2. 网络/物理系统的去中心化防护与攻击模拟

| 编号 | 论文 | 核心创新 | 场景 | 实验/评估 |
|------|------|----------|------|-----------|
| **[1] Decentralized Firmware Integrity Verification** | 构建基于 **Ethereum Sepolia** 的 **去中心化固件完整性验证框架**，将 **SHA‑256** 哈希写入 **智能合约**，并通过 **Web3/Infura** 实现实时查询。 | - **低 gas 成本**、**可扩展**（Layer‑2 rollup、IPFS off‑chain）<br>- 与 **Secure Boot、TPM attestation** 兼容的集成方案 | 目标 CPS（工业控制、交通系统等）固件供应链防护 | - 在真实固件样本上完成 **合约部署**、**哈希注册**、**链上验证**，演示 **实时、抗篡改** 的完整流程。 |
| **[4] Survey of Security Challenges and Solutions for UTM & sUAS** | 首次提供 **系统层面**（CNS、数据链、感知、云端访问、软件完整性）完整的 **UAS Traffic Management** 安全图谱。 | - 将 **攻击向量** 与 **防御机制** 对应匹配，构建 **统一分类法**<br>- 重点评估 **轻量加密、适配 sUAS 资源约束** 的方案 | 小型无人机（sUAS）在 **UTM** 环境中的通信/导航安全 | - 通过文献调研与案例分析，对 **加密、入侵检测、固件管理** 等防护技术进行 **可扩展性、实用性** 评估。 |
| **[5] APT‑MCL** | 提出 **Multi‑View Collaborative Provenance Graph Learning**，在 **标签稀缺** 环境下通过 **无监督异常检测 + 多视图协同学习** 捕获 APT 行为。 | - 多视图特征（文件、网络、进程）分别训练子模型；<br>- **Co‑training** 在少量标注下提升 **节点级检测**。 | 高级持续性威胁（APT）跨阶段、跨实体的 **系统调用/文件操作图谱** | - 在 **三套真实 APT 数据集**（如 DARPA、APT‑Detect 等）上实现 **跨场景泛化**，相较单视图提升 8–12% 检测率。 |
| **[7] Baiting AI** | 使用 **Multi‑agent Deep Reinforcement Learning** 生成 **隐蔽的 Wear‑out Attack**，针对 **AI‑protected 工业控制系统**（如水处理）。 | - 攻击策略在 **奖励函数** 中平衡 **产品质量下降** 与 **检测规避**。<br>- 攻击与防御的 **对抗学习** 框架。 | 工业控制系统（ICS）尤其是 **水处理设施** | - 在 **真实行业级实验平台** 中验证攻击策略能够在不触发 AI 防御的情况下 **逐步削弱执行器寿命**。 |
| **[8] MASH** | 提出 **Multi‑stage Alignment for Style Humanization**，在 **黑盒** 条件下利用 **风格迁移 + 直接偏好优化** 让 AI‑生成文本逃逸检测。 | - 三阶段：① **style‑injection fine‑tuning**，② **direct preference optimization**（RLHF‑style），③ **inference‑time refinement**。 | AI 生成文本检测（学术写作、社交媒体等） | - 在 **6 个数据集**、**5 种检测器**上实现 **平均攻击成功率 92%**，比最强基线高 24%。 |

**共性与趋势**  
- **区块链与去中心化** 正在向 **固件、供应链** 迁移，提供 **不可篡改、透明的可信根**；  
- **图谱学习与多视图协同** 成为 **APT** 检测的主流思路，尤其在 **标签稀缺** 场景下展示优势；  
- **强化学习** 已从 **规划** 迁移到 **攻击生成**（Baiting AI），提示防御系统必须对 **对抗学习** 进行前瞻性评估；  
- **风格化攻击**（MASH）表明 **文本检测** 需要从 **浅层语言模型** 向 **深层语义、风格一致性** 迁移。

### 3. 隐私、数据安全与合规

| 编号 | 论文 | 主要贡献 | 关键技术 | 实验对象 | 结果 |
|------|------|----------|----------|----------|------|
| **[13] Multimodal Deep Learning for Android Malware** | 将 **APK 图像** 与 **文本特征** 融合，系统评估 **不同图像类型/分辨率** 对检测的影响。 | - 系统化对 **RGB vs. Grayscale**、**256×256 vs. 512×512** 等因素的实验；<br>- 使用 **CLIP** 融合图像‑文本。 | CNN 系列（VGG、ResNet‑152、MobileNet、DenseNet、EfficientNet‑B4）+ **LLaMA‑2** 文本抽取 | - 高分辨率 **RGB** 图像在多数 CNN 上提升 **5–8%** 的准确率；<br>- CLIP 融合提升有限，提示 **图像‑文本协同仍需改进**。 |
| **[11] Malware Detection based on API Calls: A Reproducibility Study** | 完整复现 **Fellici et al.** 的 **API 调用频率 + Random Forest** 检测方案，验证其 **可重复性**。 | - 四种 n‑gram（Unigram、Bigram、Trigram、Combined）模型在 **250k+** 训练样本上复现；<br>- 通过 **3 次随机种子** 实验验证 **结果稳定**。 | Windows 恶意软件数据集（250,533 训练 / 83,511 测试） | - 所有模型 **F1** 均比原文提升 **0.99%–2.57%**，Unigram 达 **0.8717**；<br>- 标准差 ≤ **0.5%**，证明方法 **高度稳健**。 |
| **[9] Estimating the True Distribution of Data Collected with Randomized Response** | 推导 **RR** 的 **精确最大似然估计（MLE）** 闭式公式，取代慢速 **Iterative Bayesian Update (IBU)**。 | - 直接给出 **MLE**，避免负值直方图问题；<br>- 系统实验对比 **IBU、EM、Laplace** 等方法。 | 人口统计类 **categorical** 数据（模拟） | - 在 10 %–30 % 隐私噪声下，MLE 对 **均方误差** 优于其他方法 **≈15%**，且计算时间降低 **1–2 个数量级**。 |
| **[14] ABE‑VVS** | 首次实现 **属性基加密（ABE）** 在 **体感点云视频**（Volumetric Video）流媒体上的 **细粒度坐标加密**。 | - 只加密 **X、Y、Z** 坐标
