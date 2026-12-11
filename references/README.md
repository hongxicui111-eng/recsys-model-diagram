# 推荐方法图参考库：按任务选择构图

8 篇论文/技术报告。主架构参考与局部机制参考分开索引，不固定一种画风，也不代表性能或引用量排名。
原图从已核验 PDF 裁切，未改色、未重排；外部图注移除，图内子图、标签、图例保留。
预览用于选图，随后打开独立 PNG；科学结构需以用户自己的方法为准。

预览：[主架构](previews/architectures.jpg) · [局部机制](previews/mechanisms.jpg) · [生成式](previews/generative.jpg) · [LLM 与强化学习](previews/llm-rl.jpg)

| 编号 | 方法 | 会议 | 原图 / PDF 页 | 结构标签 |
|---|---|---|---|---|
| 01 | [OneRec-Think](figures/01-onerec-think.png) | ACL 2026 | Fig. 2 / p. 3 | generative, llm, rl, multi-stage |
| 02 | [RecGPT (foundation)](figures/02-recgpt-foundation.png) | EMNLP 2025 | Fig. 2 / p. 4 | generative, tokenization, decoding |
| 03 | [EAGER-LLM](figures/03-eager-llm.png) | WWW 2025 | Fig. 3 / p. 4 | llm, alignment, multi-task |
| 04 | [OneRec-V2](figures/04-onerec-v2.png) | arXiv 2025 | Fig. 4 / p. 7 | generative, architecture, attention |
| 05 | [RecGPT (Taobao)](figures/05-recgpt-system.png) | arXiv 2025 | Fig. 2 / p. 5 | llm, system, retrieval, explanation |
| 06 | [Flower](figures/06-flower.png) | SIGIR 2025 | Fig. 3 / p. 4 | llm, gflownet, reward, mechanism |
| 07 | [DimeRec](figures/07-dimerec.png) | WSDM 2025 | Fig. 1 / p. 5 | generative, diffusion, multi-interest |
| 08 | [iALP](figures/08-ialp.png) | WSDM 2025 | Fig. 3 / p. 4 | llm, rl, offline-online, policy |

## 01-onerec-think · OneRec-Think: In-Text Reasoning for Generative Recommendation

- 来源：[论文](https://arxiv.org/abs/2510.11639) · [DOI / 会议记录](https://aclanthology.org/2026.acl-long.123/) · [源 PDF](https://arxiv.org/pdf/2510.11639v2) · [独立裁图](figures/01-onerec-think.png)
- 作者：Zhanyu Liu et al.；发表记录：ACL 2026；原图 Fig. 2；PDF 第 3 页（从 1 起始）。
- 版本：2510.11639v2；核验日期：2026-12-11。
- 用途：primary；结构：上层统一文本与物品 token；下层并列语义对齐、推理激活、强化学习增强三个阶段。
- 可借鉴：借鉴总览加阶段细节的两层构图，以及 token 类型跨面板保持一致的编码。
- 易误读：三个阶段是训练过程；rollout、奖励与参数更新应按用户方法补全，图中的正确/错误标记不是实际用户反馈。
- 不适用：没有多阶段训练时不复制三个阶段。

## 02-recgpt-foundation · RecGPT: A Foundation Model for Sequential Recommendation

- 来源：[论文](https://arxiv.org/abs/2506.06270) · [DOI / 会议记录](https://aclanthology.org/2025.emnlp-main.513/) · [源 PDF](https://arxiv.org/pdf/2506.06270v2) · [独立裁图](figures/02-recgpt-foundation.png)
- 作者：Yangqin Jiang, Xubin Ren, Lianghao Xia, Da Luo, Kangyi Lin, Chao Huang；发表记录：EMNLP 2025；原图 Fig. 2；PDF 第 4 页（从 1 起始）。
- 版本：2506.06270v2；核验日期：2026-12-11。
- 用途：primary；结构：分词、序列建模、目录感知解码三栏；token 形状贯穿量化、注意力和候选树。
- 可借鉴：借鉴横向三分区、表示形状复用、主流程与局部注意力/解码细节的层级。
- 易误读：这是 HKU 的 foundation model，区别于淘宝同名报告；FSQ 不等同 RQ-VAE，图中量化与搜索参数仅代表该方法。
- 不适用：不含离散分词和受限解码时不套用整套结构。

## 03-eager-llm · EAGER-LLM: Enhancing Large Language Models as Recommenders through Exogenous Behavior-Semantic Integration

- 来源：[论文](https://arxiv.org/abs/2502.14735) · [DOI / 会议记录](https://doi.org/10.1145/3696410.3714933) · [源 PDF](https://arxiv.org/pdf/2502.14735v1) · [独立裁图](figures/03-eager-llm.png)
- 作者：Minjie Hong et al.；发表记录：WWW 2025；原图 Fig. 3；PDF 第 4 页（从 1 起始）。
- 版本：2502.14735v1；核验日期：2026-12-11。
- 用途：primary；结构：底部共享 LLM 主干，上部任务矩阵，右侧语义与行为两路投影/对齐。
- 可借鉴：借鉴共享主干加任务展开与机制侧栏；两种 token 颜色贯穿输入、任务与输出。
- 易误读：任务行是不同任务，不能画成先后串行流程；对齐支路不自动属于线上路径。
- 不适用：单一预测目标不需要机械复制任务矩阵。

## 04-onerec-v2 · OneRec-V2 Technical Report

- 来源：[论文](https://arxiv.org/abs/2508.20900) · [DOI / 会议记录](https://arxiv.org/abs/2508.20900) · [源 PDF](https://arxiv.org/pdf/2508.20900v4) · [独立裁图](figures/04-onerec-v2.png)
- 作者：Guorui Zhou et al.；发表记录：arXiv 2025；原图 Fig. 4；PDF 第 7 页（从 1 起始）。
- 版本：2508.20900v4；核验日期：2026-12-11。
- 用途：primary；结构：左侧上下文处理与注意力放大框，右侧 decoder block；颜色区分上下文通路与生成通路。
- 可借鉴：借鉴核心模块局部展开、引出线、残差连接与层级共享信息的表达。
- 易误读：这里只收录架构 Figure 4；不能用这张图声称已经展示报告中的奖励整形或策略优化。
- 不适用：模块没有共享 KV 或 lazy attention 时不要照搬连接。

## 05-recgpt-system · RecGPT Technical Report

- 来源：[论文](https://arxiv.org/abs/2507.22879) · [DOI / 会议记录](https://arxiv.org/abs/2507.22879) · [源 PDF](https://arxiv.org/pdf/2507.22879v2) · [独立裁图](figures/05-recgpt-system.png)
- 作者：Chao Yi et al.；发表记录：arXiv 2025；原图 Fig. 2；PDF 第 5 页（从 1 起始）。
- 版本：2507.22879v2；核验日期：2026-12-11。
- 用途：primary；结构：兴趣挖掘、标签预测、检索与解释以彩色分区连接，底部汇总最终推荐及解释。
- 可借鉴：借鉴系统模块分区、对象图标、局部三塔结构和输出样例；适合产品级方法总览。
- 易误读：此图表达多模块系统，不代表所有模块联合训练；与另一个 RecGPT 论文必须按标题/作者区分。
- 不适用：底层数学机制图不宜用系统图图标替代具体运算。

## 06-flower · Process-Supervised LLM Recommenders via Flow-guided Tuning

- 来源：[论文](https://doi.org/10.1145/3726302.3729981) · [DOI / 会议记录](https://doi.org/10.1145/3726302.3729981) · [源 PDF](https://hexiangnan.github.io/papers/sigir25-Flower.pdf) · [独立裁图](figures/06-flower.png)
- 作者：Chongming Gao, Mengyao Gao, Chenxiao Fan, Shuai Yuan, Wentao Shi, Xiangnan He；发表记录：SIGIR 2025；原图 Fig. 3；PDF 第 4 页（从 1 起始）。
- 版本：Author-hosted proceedings PDF; content pinned by SHA-256；核验日期：2026-12-11。
- 用途：mechanism；结构：左侧物品奖励，中央前缀树上的状态流，右侧 token 级奖励；用同一例子解释转换。
- 可借鉴：借鉴数据例子、图结构、局部公式三面板的对应；高亮参与当前操作的子路径。
- 易误读：树上状态流和 token 奖励不是普通注意力；GFlowNet 不等于 PPO，不能把所有箭头解释为梯度。
- 不适用：不含前缀树/奖励分解时不用该结构。

## 07-dimerec · DimeRec: A Unified Framework for Enhanced Sequential Recommendation via Generative Diffusion Models

- 来源：[论文](https://arxiv.org/abs/2408.12153) · [DOI / 会议记录](https://www.wsdm-conference.org/2025/accepted-papers/) · [源 PDF](https://arxiv.org/pdf/2408.12153v1) · [独立裁图](figures/07-dimerec.png)
- 作者：Wuchao Li et al.；发表记录：WSDM 2025；原图 Fig. 1；PDF 第 5 页（从 1 起始）。
- 版本：2408.12153v1；核验日期：2026-12-11。
- 用途：mechanism；结构：左侧多兴趣指导，右侧扩散聚合；背景分区，条件连接和球面扩散局部过程突出。
- 可借鉴：借鉴指导分支与生成分支的对照、局部过程展开；色条保留兴趣对象对应。
- 易误读：球面与测地随机游走是本论文的科学假设，不是装饰；不要将用户行为步与扩散步混同。
- 不适用：非球面扩散不能沿用球面示意机制。

## 08-ialp · Large Language Model driven Policy Exploration for Recommender Systems

- 来源：[论文](https://arxiv.org/abs/2501.13816) · [DOI / 会议记录](https://doi.org/10.1145/3701551.3703496) · [源 PDF](https://arxiv.org/pdf/2501.13816v1) · [独立裁图](figures/08-ialp.png)
- 作者：Jie Wang, Alexandros Karatzoglou, Ioannis Arapakis, Joemon M. Jose；发表记录：WSDM 2025；原图 Fig. 3；PDF 第 4 页（从 1 起始）。
- 版本：2501.13816v1；核验日期：2026-12-11。
- 用途：mechanism；结构：两行对照离线预训练策略转到模拟在线学习的不同适配方案；左右对应两阶段。
- 可借鉴：借鉴同构对照、阶段分区、策略状态与反馈环路；适合需要解释训练/适配差异的论文。
- 易误读：所谓 online 实验使用模拟环境，不应直接写成真实用户部署；两个方案是替代选择而非串联。
- 不适用：只做静态 next-item 训练时不增加交互环境或策略适配。

## 来源与权利

源 PDF 与发表记录分别核验：预印本图版本可能早于正式发表年，arXiv 技术报告不冒充会议论文。图号/页码对应所链接的源 PDF，方法页及裁图经目视检查。版本、哈希与坐标见 [catalog.json](catalog.json)。
论文图属于原作者/权利人，未宣称由项目 MIT 许可覆盖；见 [第三方说明](../THIRD_PARTY_NOTICES.md)。
这些是论文/报告的参考图，不是本 Skill 独立生成效果或实验复现。
