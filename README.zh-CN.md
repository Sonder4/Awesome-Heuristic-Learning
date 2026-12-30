# Awesome Heuristic Learning · 启发式学习

[English](README.md) · **[九类项目直达](#projects)** · [历史脉络](#history) · [机器人与 RUA](#robotics) · [权重编辑](#weights) · [负结果](#limits) · [X 演示](#demos) · [补充项目](CONTRIBUTING.md)

机械臂抓空后，再拍一张图调整动作，程序可以保持原样。如果编程智能体读了失败回放，改写重试逻辑，让下一版程序避开刚才的错误，**改变的就是程序本身**。本清单从[翁家翌对 Heuristic Learning（HL）的定义](https://trinkle23897.github.io/learning-beyond-gradients/)出发，记录这些改动和能查到的实验依据。

**RUA 描述智能体怎样使用机器人，HL 描述反馈怎样改变软件。** 两者可以同时出现。这里将作者用词、实际更新方式和测试证据分开记录。历史前置工作、对照和社区演示也可检索。[分类判据与边界案例](docs/TAXONOMY.md#zh) · [范式分析](docs/ANALYSIS.md#zh)

| 从这四个项目开始 | 检查哪一步 |
| --- | --- |
| [JEPA-HL](https://github.com/HHFBM/jepa-hl) | [第一轮 120 对仿真](docs/ANALYSIS.md#zh)中，颜色归一化版本挽回 49 次失败，也丢掉 1 次原本的成功。重试规则在第二轮才修改。 |
| [ENPIRE](https://github.com/NVlabs/ENPIRE) | 作者在 [Push-T 实验](https://arxiv.org/html/2606.19980v1#S3.SS1)中明确采用 HL，另在[插销实验](https://arxiv.org/html/2606.19980v1#S3.SS2)中训练神经策略。 |
| [X-Harness](https://github.com/google-research/x-as-policies) | [试验间改写并筛选程序](https://arxiv.org/html/2611.34778v1#S5.SS2)和[执行中临时救场](https://arxiv.org/html/2611.34778v1#S5.SS3)分别评测。 |
| [Fast-RUA](https://github.com/roboterax/Fast-RUA) | [监督微调与强化学习](https://arxiv.org/abs/2612.06021)改变模型参数。仅凭它能操作机器人，无法认定它在迭代策略代码。 |

<!-- projects:start -->

<a id="projects"></a>

## 按研究问题浏览

**2026-12-30 UTC** · [共 271 条仓库记录](data/projects.csv)，其中 **270 个公开可访问**，1 个仅保留历史记录。[153 条 X 帖子及回复](data/posts.csv) · [38 篇 arXiv 论文](data/papers.csv) · [127 份复算记录](data/checks.csv)

每条记录只归入一个主类。点项目名直达 GitHub，点数量查证据。跨类筛选有 [93 条采用 HL 名称](docs/hl.zh-CN.md) 和 [50 条有智能体改写说明](docs/loops.zh-CN.md)，[其中 31 条同时满足两项](docs/loops.zh-CN.md#both)。总数内含 5 条待发布的工作。

| 分类 | 阅读线索 | 记录数 |
| --- | --- | --- |
| [01 · 原始文章、定义与讨论](#foundations) | 智能体在两次试验之间保留了什么？ | [9](docs/projects.zh-CN.md#foundations) |
| [02 · 历史技术与前置研究](#history) | 哪些方法在 2026 年 5 月的原文之前已经出现？ | [7](docs/projects.zh-CN.md#history) |
| [03 · 明确采用 HL 的工作](#explicit) | 哪些作者明确采用 HL，实际公开了哪些材料？ | [50](docs/projects.zh-CN.md#explicit) |
| [04 · 相近方法与对照](#related) | 其他方法如何搜索、评价和保留改动？ | [15](docs/projects.zh-CN.md#related) |
| [05 · HL × 机器人](#robotics) | 哪些反馈会改写下一版机器人程序？ | [69](docs/projects.zh-CN.md#robotics) |
| [06 · HL × 神经网络](#neural) | 智能体改动的是程序、奖励函数还是神经网络权重？ | [8](docs/projects.zh-CN.md#neural) |
| [07 · 社区实验与演示](#community) | 哪些挑战、复现和移植可以直接查看？ | [74](docs/projects.zh-CN.md#community) |
| [08 · 基准、复现与评测](#evaluation) | 测量的指标、测试样本与预算分别是什么？ | [23](docs/projects.zh-CN.md#evaluation) |
| [09 · 局限、反例与负结果](#limits) | 哪些改动失效、引入退步或未能泛化？ | [16](docs/projects.zh-CN.md#limits) |

[逐项证据](docs/projects.zh-CN.md) · [按原领域筛选](docs/projects.zh-CN.md#topics) · [X 原帖](docs/posts.zh-CN.md) · [27 组待匹配演示](#demos) · [论文](docs/papers.zh-CN.md) · [分类判据](docs/TAXONOMY.md#zh)

<a id="foundations"></a>

### 01 · 原始文章、定义与讨论

从 [Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/)（[原帖](https://x.com/Trinkle23897/status/2052596837547495549)）和 [Beating Neural Nets with Code](https://trinkle23897.github.io/beating-neural-nets/)（[原帖](https://x.com/Trinkle23897/status/2136741783677829219)）读起。智能体维护的系统可以包含代码、诊断工具与记忆。

[逐项证据](docs/projects.zh-CN.md#foundations) · [X · 11](docs/posts.zh-CN.md#foundations) · [↑ 目录](#projects)

<a id="origins"></a>

<a id="essays"></a>

**翁家翌的原文与实验** · [2](docs/projects.zh-CN.md#essays)

- [Learning Beyond Gradients](https://github.com/Trinkle23897/learning-beyond-gradients) · [Beating Neural Nets with Code](https://github.com/Trinkle23897/beating-neural-nets)

<a id="discussion"></a>

**教程与讨论** · [1](docs/projects.zh-CN.md#discussion)

- [heuristic-learning](https://github.com/felixlark/heuristic-learning) (报告)

<a id="indexes"></a>

<a id="collections"></a>

**专题清单** · [6](docs/projects.zh-CN.md#collections)

- [LV-Robotics-Lab/awesome-heuristic-learning](https://github.com/LV-Robotics-Lab/awesome-heuristic-learning) (清单) · [Ryanhu2001/awesome-heuristic-learning](https://github.com/Ryanhu2001/awesome-heuristic-learning) (清单) · [guozihang/awesome-heuristic-learning](https://github.com/guozihang/awesome-heuristic-learning) (清单) · [lyra-one/awesome-heuristic-learning](https://github.com/lyra-one/awesome-heuristic-learning) (清单)
- [awesome-hl-experiments](https://github.com/qianjinhao/awesome-hl-experiments) (清单) · [Coding2Anything](https://github.com/OpenDCAI/Coding2Anything) (清单)

<a id="history"></a>

### 02 · 历史技术与前置研究

从 [PIRL](https://proceedings.mlr.press/v80/verma18a.html) 的程序策略到 [Act-Observe-Rewrite](https://arxiv.org/abs/2603.04466) 的跨试验控制器改写。[Eureka](#reward) 也早于 HL 原文。历史工作保留作者原称。

[逐项证据](docs/projects.zh-CN.md#history) · [论文 · 7](docs/papers.zh-CN.md#history) · [↑ 目录](#projects)

<a id="early-policies"></a>

**程序策略与技能库** · [2](docs/projects.zh-CN.md#early-policies)

- [Code as Policies](https://github.com/google-research/google-research) ([项目文件](https://github.com/google-research/google-research/blob/b58316bfe718ba898b4a6f332624186b17140061/code_as_policies/README.md)) · [Voyager](https://github.com/MineDojo/Voyager)

<a id="early-search"></a>

**程序搜索与启发式算法演化** · [5](docs/projects.zh-CN.md#early-search)

- [FunSearch](https://github.com/google-deepmind/funsearch) · [EoH](https://github.com/FeiLiu36/EoH) · [LitCEoH](https://github.com/nico-koltermann/LitCEoH) · [Digital Red Queen](https://github.com/SakanaAI/drq)
- [escher-loop](https://github.com/scaling-group/escher-loop)

<a id="explicit"></a>

### 03 · 明确采用 HL 的工作

本类有 [15 条同时描述了智能体改写](docs/loops.zh-CN.md#explicit)。另见[完整 HL 用词名录](docs/hl.zh-CN.md)，涵盖归入机器人、神经网络等其他主类的项目。

[逐项证据](docs/projects.zh-CN.md#explicit) · [X · 6](docs/posts.zh-CN.md#explicit) · [论文 · 4](docs/papers.zh-CN.md#explicit) · [↑ 目录](#projects)

<a id="tools"></a>

<a id="frameworks"></a>

**编程智能体与改写工具** · [12](docs/projects.zh-CN.md#frameworks)

- [heuristic-learning-loop](https://github.com/zzzeal2026/heuristic-learning-loop) · [heuristic-learning-kit](https://github.com/nittygritty-zzy/heuristic-learning-kit) · [heuristic-learning-plugin](https://github.com/zgdllt/heuristic-learning-plugin) · [hl-template](https://github.com/sragnarsson/hl-template)
- [hl-framework](https://github.com/wonderful-0803/hl-framework) · [program-space](https://github.com/Beckettsapere824/program-space) · [loopback-hl](https://github.com/StefanRohringer/loopback-hl) · [mini_hl_lab](https://github.com/rrrKK318/mini_hl_lab)
- [skillmentor](https://github.com/wangleye/skillmentor) · [harness-evolver](https://github.com/timwhitez/harness-evolver) · [LBG](https://github.com/LiuChaoXD/LBG) · [Infra-Skills](https://github.com/CUHKSZzxy/Infra-Skills) (协议)

<a id="documents"></a>

**视觉、文档与语音** · [7](docs/projects.zh-CN.md#documents)

- [heuristic-learning-imagenet](https://github.com/shentonyan/heuristic-learning-imagenet) · [code-golf](https://github.com/jiangyinzuo/code-golf) · [table-extract-hl](https://github.com/Saidgurbuz/table-extract-hl) · [pdf2epub-hl](https://github.com/sragnarsson/pdf2epub-hl)
- [hl-webxtract](https://github.com/lyra-one/hl-webxtract) · [hl-agi](https://github.com/Zhuohao-Li/hl-agi) · [tiny-vad-hl](https://github.com/LIHUA919/tiny-vad-hl)

<a id="games-hl"></a>

**游戏与推理** · [14](docs/projects.zh-CN.md#games-hl)

- [pong-heuristic-learning](https://github.com/zpjbtdjm/pong-heuristic-learning) · [XiangqiHL](https://github.com/Hchnr/XiangqiHL) · [ARC-HL](https://github.com/carpenter-h/ARC-HL) · [heuristic-learning-snake](https://github.com/hushicai/heuristic-learning-snake)
- [snake-arena-hl-trainer](https://github.com/Mrchen116/snake-arena-hl-trainer) · [Always_try_to_learn](https://github.com/ChesterHsieh/Always_try_to_learn) · [software_as_llm](https://github.com/Luoject/software_as_llm) · [poker-arena-starter-kit](https://github.com/devfun-org/poker-arena-starter-kit)
- [doudizhu-hl](https://github.com/chchiuleroy/doudizhu-hl) · [thirteen-poker](https://github.com/chchiuleroy/thirteen-poker) · [darkchess_npc-with-hl](https://github.com/chchiuleroy/darkchess_npc-with-hl) · [orbit-wars](https://github.com/evancbarnett/orbit-wars)
- [TetrisAiLab](https://github.com/AndyLongest/TetrisAiLab) · [xorex-fx](https://github.com/rndmcnlly/xorex-fx) (报告)

<a id="science"></a>

<a id="science-hl"></a>

**科学计算与优化** · [8](docs/projects.zh-CN.md#science-hl)

- [fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) (协议) · [hl-rsi-bubble-column](https://github.com/LZF1111/hl-rsi-bubble-column) · [QM9 energy prediction](https://github.com/JGong-CatenaryGong/beating-schnet-without-neural-nets) · [Heuristic-Learning-Tabular](https://github.com/NJUAgent/Heuristic-Learning-Tabular)
- [medical-heuristic-learning](https://github.com/MPU-Li-OmicsLab/medical-heuristic-learning) · [HL-ECG](https://github.com/ZeroDevi1/HL-ECG) · [Wind power forecasting](https://github.com/chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-with-Heuristic-Learning-Sequential-Bayesian-Inference) · [AI4SMT](https://github.com/LucianoXu/AI4SMT)

<a id="applications"></a>

<a id="applications-hl"></a>

**应用与工作流** · [9](docs/projects.zh-CN.md#applications-hl)

- [GrowLoop](https://github.com/AMAPVOICE/GrowLoop) (报告) · [archive-classifier](https://github.com/misdolicc/archive-classifier) · [AtmaPlot](https://github.com/s010mn/AtmaPlot) · [PlaybookMate](https://github.com/Jnnndjjsnxbhhunheng/PlaybookMate)
- [Product-to-patent HL](https://github.com/ZiAngGu1/product-to-patent-heuristic-learning) · [Fraud detection](https://github.com/geneweng/heuristic) · [hl-quant](https://github.com/toddwyl/hl-quant) · [LBG-Agent](https://github.com/Ivis4ml/LBG-Agent)
- [Hello Crystal](https://github.com/API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL)

<a id="related"></a>

### 04 · 相近方法与对照

先看谁提出改动，再看搜索能改变程序结构还是只能调现有常数。最后一组也收录同名但更新范围较窄的例子。

[逐项证据](docs/projects.zh-CN.md#related) · [X · 1](docs/posts.zh-CN.md#related) · [论文 · 2](docs/papers.zh-CN.md#related) · [↑ 目录](#projects)

<a id="search"></a>

**程序搜索与智能体自改进** · [3](docs/projects.zh-CN.md#search)

- [outer_loop](https://github.com/yzhu319/outer_loop) · [drsi-anything-programme](https://github.com/SMU-DIGA/drsi-anything-programme) (报告) · [helix](https://github.com/KE7/helix)

<a id="workflows"></a>

**工作流、技能与规则改写** · [8](docs/projects.zh-CN.md#workflows)

- [jev-heuristic-adapter](https://github.com/Ki-Seki/jev-heuristic-adapter) · [Workflow-Learning-Agent-Runtime](https://github.com/MessyLab/Workflow-Learning-Agent-Runtime) · [GEPASE](https://github.com/luckyxinggo/GEPASE) · [self-improving-agent-v](https://github.com/glangzh/self-improving-agent-v)
- [paper-heuristic-system](https://github.com/JerryLi1218/paper-heuristic-system) · [hl-log-compiler](https://github.com/EpsilonHQ/hl-log-compiler) · [heuris](https://github.com/timmyyuan/heuris) · [ita](https://github.com/zcs366/ita)

<a id="comparators"></a>

**受限搜索与术语对照** · [4](docs/projects.zh-CN.md#comparators)

- [pachislot_mali_by_hl_design](https://github.com/chchiuleroy/pachislot_mali_by_hl_design) · [Fatigue limit inference](https://github.com/chchiuleroy/Random_fatigue_limit-full_baysian_inference-data_augmentation-heuristic_learning) · [noesis](https://github.com/nightwhite/noesis) · [mimiclaw](https://github.com/memovai/mimiclaw) ([项目文件](https://github.com/memovai/mimiclaw/blob/9d2ff9b2e3a8c8238783862770dcc1c3aba8f3d0/spiffs_data/skills/uc-heuristic/SKILL.md))

<a id="robotics"></a>

### 05 · HL × 机器人

[RUA](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html) 可以编写程序、调用训练好的模型或迭代技能。[分阶段对照](docs/TAXONOMY.md#zh) · [两份 RUA 清单交叉核对](docs/rua.zh-CN.md) · [RUA 项目](#rua) · [代码策略](#policies) · [技能演化](#skills) · [仿真](#real2sim) · [真机](#hardware) · [双臂](#manipulation) · [控制](#control) · [基准](#robot-eval)

[逐项证据](docs/projects.zh-CN.md#robotics) · [X · 44](docs/posts.zh-CN.md#robotics) · [论文 · 14](docs/papers.zh-CN.md#robotics) · [↑ 目录](#projects)

<a id="rua"></a>

**机器人使用智能体（RUA）** · [4](docs/projects.zh-CN.md#rua)

另见 [Real2Sim2Real 中的 RUA-RSI](#real2sim) 与 [RUABench、RUA-Arena](#robot-eval)。

- [X-Harness](https://github.com/google-research/x-as-policies) · [RUA-Rule (RuleRUA)](https://github.com/WeiminWu2000/RUA-Rule) · [Fast-RUA](https://github.com/roboterax/Fast-RUA) · [RoboAgentLab](https://github.com/RoboAgentLab/RoboAgentLab) ([项目文件](https://github.com/RoboAgentLab/RoboAgentLab/blob/d221fe8b54ee032cf1b4e20d0b5f007c958039e1/packages/embodied/README.md))

<a id="policies"></a>

**代码策略** · [6](docs/projects.zh-CN.md#policies)

- [graph-as-policy](https://github.com/graph-robots/graph-as-policy) · [Jianghanxiao/PixelCodePolicy](https://github.com/Jianghanxiao/PixelCodePolicy) · [Embodied Turing Machines](https://github.com/etmcode-bit/etmcode-bit.github.io) (报告) · [JaxonZhu/PixelCodePolicy](https://github.com/JaxonZhu/PixelCodePolicy)
- [open-robot-skills](https://github.com/graph-robots/open-robot-skills) · [AL_Walker](https://github.com/AlanLiangC/AL_Walker)

<a id="skills"></a>

**机器人技能演化** · [9](docs/projects.zh-CN.md#skills)

- [ARISE Harness](https://github.com/YolandaXZhu/ARISE-harness) · [Agentic Self-Learning](https://github.com/graph-robots/agentic-self-learning) · [AgenDexGrasp](https://github.com/ForthgoerGa/AgenDexGrasp) · [fold-by-code](https://github.com/smith-nathanh/fold-by-code)
- [TouchMem](https://github.com/FVL-Repo/TouchMem) · [push-alphabet](https://github.com/ehehee/push-alphabet) · [g1-harness](https://github.com/amar3012005/g1-harness) · [acta-agentic-control](https://github.com/my-rice/acta-agentic-control)
- [ReLink](https://github.com/ArtificialZeng/ReLink)

<a id="real2sim"></a>

**Real2Sim2Real 与仿真工具** · [6](docs/projects.zh-CN.md#real2sim)

- [Berkeley Agentic Robotics Toolkit](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit) · [world-models-as-unit-tests](https://github.com/DongzheZheng/world-models-as-unit-tests) · [robosimstudio](https://github.com/robosimstudio/robosimstudio) · [PenRehearsal](https://github.com/ArtificialZeng/PenRehearsal)
- [co-retargeting](https://github.com/mengchongxi/co-retargeting) (报告) · [RUA-RSI](https://github.com/RUA-RSI/RUA-RSI)

<a id="hardware"></a>

**真机实验与硬件记录** · [8](docs/projects.zh-CN.md#hardware)

- [ENPIRE](https://github.com/NVlabs/ENPIRE) · [GraspByCode](https://github.com/yusenthebot/GraspByCode) · [aloha-fold-and-box](https://github.com/ZhongYeah1/aloha-fold-and-box) · [robotics-at-home-2x2](https://github.com/hzyjerry/robotics-at-home-2x2) (报告)
- [SO-101 sim-to-real](https://github.com/XuyangZz/xuyangZz.github.io) ([项目文件](https://github.com/XuyangZz/xuyangZz.github.io/blob/10e0d7823ec680666616a00d71391c1ff4ccc266/essays/so101-sim-to-real.md)) (报告) · [ENPIRE-so101](https://github.com/shimamooo/ENPIRE-so101) · [elf3-heuristic-learning](https://github.com/MineSunshineone/elf3-heuristic-learning) · [codeTrack](https://github.com/Huy-Quang-Dao/codeTrack)

<a id="manipulation"></a>

**双臂操作与五任务挑战** · [20](docs/projects.zh-CN.md#manipulation)

这里的 JEPA 常指桌面上的四个字母。[对照九份挑战提交](docs/CHALLENGE.md)。

- [2265](https://github.com/brian-muen/2265) · [myjepa](https://github.com/HaochenZhao/myjepa) · [5kb-robot](https://github.com/ziangit/5kb-robot) · [Trinkle](https://github.com/CoreSheep/trinkle)
- [Five on CPU](https://github.com/gaoypeng/gaoypeng.github.io) ([项目文件](https://github.com/gaoypeng/gaoypeng.github.io/blob/4ee6d1f71594b4ecb7c70d24855195ea0638d203/code-solve-jepa/policy.py)) · [intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) · [code2jepa](https://github.com/LinghaoChan/code2jepa) · [JEPA-HL](https://github.com/HHFBM/jepa-hl)
- [intact-zero-5kb](https://github.com/ZhiyaoWen999/intact-zero-5kb) · [piper-heuristics](https://github.com/LIHUA919/piper-heuristics) · [heuristic-piper](https://github.com/hrm-666/heuristic-piper) · [solved-jepa-4plus1-hl](https://github.com/PzMNo1/solved-jepa-4plus1-hl)
- [jepa-rgb](https://github.com/jiayaoqijia/jepa-rgb) · [jepa-letters](https://github.com/KenWuqianghao/jepa-letters) · [heuristic-jepa-3d](https://github.com/DrErwin/heuristic-jepa-3d) · [five-demos-mujoco](https://github.com/YasinOlin/five-demos-mujoco)
- [heuristic-learning-practice](https://github.com/yokipan77-gif/heuristic-learning-practice) · [code-solve-jepa](https://github.com/allen-yi-95/code-solve-jepa) · [evocode](https://github.com/zirui/evocode) · [airpods-499b](https://github.com/yuefengw/airpods-499b)

<a id="control"></a>

**灵巧手、步态与运动控制** · [13](docs/projects.zh-CN.md#control)

- [Heuristic Air Hockey](https://github.com/study-overflow/Robotics-Final-HeuristicAirhockey) · [tiny-return](https://github.com/meiotoufa/tiny-return) · [Heuristic Hands](https://github.com/ImDipsy/heuristic-hands) · [revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning)
- [g1-heuristic-learning](https://github.com/DavidLXu/g1-heuristic-learning) · [dex-piano](https://github.com/abenoharukas/dex-piano) · [agent-humanoid-retargeter](https://github.com/skywalkertzh/agent-humanoid-retargeter) · [cbwbt_blog](https://github.com/fxxie2/cbwbt_blog)
- [zero-nn-humanoid](https://github.com/ottoctrl/zero-nn-humanoid) · [backflip-hl](https://github.com/ljding94/backflip-hl) · [mujoco-highwire](https://github.com/fangchenantek/mujoco-highwire) · [beating-driving-nns-with-1kb](https://github.com/ziangit/beating-driving-nns-with-1kb)
- [Genesis-Robot-HL-Repro](https://github.com/Mozilla2004/Genesis-Robot-HL-Repro)

<a id="robot-lists"></a>

**机器人研究清单** · [3](docs/projects.zh-CN.md#robot-lists)

- [awesome-solved-jepa](https://github.com/Tesla-SHT/awesome-solved-jepa) (清单) · [Frontier Models as Robot Policies](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies) (清单) · [awesome-physical-harness](https://github.com/acensia/awesome-physical-harness) (清单)

<a id="neural"></a>

### 06 · HL × 神经网络

[HyMeS](https://arxiv.org/abs/2608.09410) 让智能体改写记忆管理代码，由训练好的 VLA 执行技能。可与修改奖励函数、直接写入神经权重分别对照。

[逐项证据](docs/projects.zh-CN.md#neural) · [X · 3](docs/posts.zh-CN.md#neural) · [论文 · 4](docs/papers.zh-CN.md#neural) · [↑ 目录](#projects)

<a id="hybrid"></a>

**混合学习与学习型组件** · [4](docs/projects.zh-CN.md#hybrid)

- [agentic-data-curation](https://github.com/YolandaXZhu/agentic-data-curation) · [can-you-kick-like-ronaldo](https://github.com/gcgarychen25/can-you-kick-like-ronaldo) · [polyphony-arc-3](https://github.com/Mininglamp-AI/polyphony-arc-3) · [pico-tts-687](https://github.com/byin-cwi/pico-tts-687)

<a id="reward"></a>

**奖励函数优化** · [1](docs/projects.zh-CN.md#reward)

- [Eureka](https://github.com/eureka-research/Eureka)

<a id="weights"></a>

**权重空间编程** · [3](docs/projects.zh-CN.md#weights)

可先读 [WISP](https://arxiv.org/abs/2612.29333) 和 [Sparks of Weight-Space Programming](https://rikiyat.github.io/blog/weight-space-programming/)。Project Shijing 用语料统计构造权重，作为对照。

- [Project Shijing](https://github.com/shanec7825/project-shijing) · [WISP](https://github.com/UM-ARM-Lab/wisp) (报告) · [Sparks of Weight Space Programming](https://github.com/RikiyaT/lm_understand-logs) (报告)

<a id="community"></a>

### 07 · 社区实验与演示

[数字分类挑战](https://x.com/MilesCranmer/status/2137236204248764563) 衍生了大量短程序。程序字节里也能藏有拟合参数，体积本身无法说明搜索过程。[查看 X 演示](#demos)。

[逐项证据](docs/projects.zh-CN.md#community) · [X · 53](docs/posts.zh-CN.md#community) · [↑ 目录](#projects)

<a id="vision"></a>

**视觉与图形学** · [10](docs/projects.zh-CN.md#vision)

- [few-shot-imagenet](https://github.com/dangxingyu/few-shot-imagenet) · [cat-or-elephant](https://github.com/ChannelMinusOne/cat-or-elephant) · [tiny-face-landmarks](https://github.com/XiaobenLi00/tiny-face-landmarks) · [flashface-numpy](https://github.com/SnowingFox/flashface-numpy)
- [ocr-without-neural-nets](https://github.com/YesianRohn/ocr-without-neural-nets) · [InkMatch](https://github.com/ArtificialZeng/InkMatch) · [Image generation with code](https://github.com/a-little-hoof/beating-neural-nets-in-generation) · [heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field)
- [Computational-Graphics-THU-2018](https://github.com/Trinkle23897/Computational-Graphics-THU-2018) · [MNIST under 1 KB](https://github.com/CoreSheep/MNIST-Under-1KB-Without-Neural-Nets)

<a id="language"></a>

**语言、音频与文档** · [5](docs/projects.zh-CN.md#language)

- [heuristic-nlp](https://github.com/SaladDay/heuristic-nlp) · [micro-langid](https://github.com/krisgale34/micro-langid) · [kws-without-neural-nets](https://github.com/swagshaw/kws-without-neural-nets) · [AlgoDig](https://github.com/nickfast2025/AlgoDig)
- [Blooduck](https://github.com/Mahdikalantari555/Blooduck) (报告)

<a id="games"></a>

**游戏与挑战** · [5](docs/projects.zh-CN.md#games)

- [1-byte-rock-paper-scissors](https://github.com/muto404/1-byte-rock-paper-scissors) · [blind-cube-robot](https://github.com/chinaflowdev/blind-cube-robot) · [lawnsonic-poker-agent](https://github.com/Lawnsonic/lawnsonic-poker-agent) · [arenadev_poker](https://github.com/LolExile/arenadev_poker)
- [poker-bot](https://github.com/travelfromfuture/poker-bot)

<a id="other"></a>

**科学与工程** · [1](docs/projects.zh-CN.md#other)

- [life.zip](https://github.com/Open-SSI/life.zip)

<a id="compact"></a>

**短程序与移植** · [36](docs/projects.zh-CN.md#compact)

<details><summary>展开全部短程序与移植</summary>

- [mnist-golf-1000](https://github.com/jphilleo/mnist-golf-1000) · [smallest-mnist](https://github.com/joedzado/smallest-mnist) · [tiny-mnist-exe](https://github.com/ynishi2014/tiny-mnist-exe) · [ByteDigits](https://github.com/Kane1440/ByteDigits)
- [swift-neo-mnist](https://github.com/KantoYamamoto/swift-neo-mnist) · [DigitPad](https://github.com/KantoYamamoto/DigitPad) · [go-neo-mnist](https://github.com/mattn/go-neo-mnist) · [mnist-154-mlx](https://github.com/CodeWithBehnam/mnist-154-mlx)
- [tiny-digits](https://github.com/mikepapadim/tiny-digits) · [mnist-binary](https://github.com/vukvukovich/mnist-binary) · [mnist-146](https://github.com/Paulander/mnist-146) · [SanderGi/MNIST-Golf](https://github.com/SanderGi/MNIST-Golf)
- [mnist-byte-golf](https://github.com/dh50110/mnist-byte-golf) · [MNIST_142](https://github.com/S0ME2/MNIST_142) · [MNIST_146](https://github.com/S0ME2/MNIST_146) · [mnist](https://github.com/ajanraj/mnist)
- [mnist-154](https://github.com/paul-tian/mnist-154) · [Crumbforge](https://github.com/joe10897/Crumbforge) · [ftlc-mnist](https://github.com/catethos/ftlc-mnist) · [peak398](https://github.com/andreasparaskeva/peak398)
- [thales-digits](https://github.com/ubiubi18/thales-digits) · [Bozu1206/mnist-golf](https://github.com/Bozu1206/mnist-golf) · [tiny-mnist-lab](https://github.com/Bruce-391/tiny-mnist-lab) · [small-mnist](https://github.com/Vincentqyw/small-mnist)
- [digit-lab](https://github.com/0xAm1r/digit-lab) · [imprasukjain/Tiny-ML](https://github.com/imprasukjain/Tiny-ML) · [MNIST_test](https://github.com/ishii4290-gif/MNIST_test) · [mnist-golf-web-tweet](https://github.com/paznip/mnist-golf-web-tweet)
- [shortest_minst_research](https://github.com/ntuaha/shortest_minst_research) · [byte-sized-classifiers](https://github.com/elcronos/byte-sized-classifiers) · [numpy-minis](https://github.com/elcronos/numpy-minis) · [mnist-78-jelly](https://github.com/immanuelstarlinger/mnist-78-jelly)
- [mnist-548](https://github.com/immanuelstarlinger/mnist-548) · [mnist-628](https://github.com/immanuelstarlinger/mnist-628) · [mnist-85](https://github.com/AngadBasandrai/mnist-85) · [mnist-79](https://github.com/Pankaj3112/mnist-79)

</details>

<a id="extensions"></a>

**数字分类的跨任务衍生** · [12](docs/projects.zh-CN.md#extensions)

- [CellGolf](https://github.com/paperpaper886/CellGolf) · [fashion-mnist-bytes](https://github.com/DavidGarson/fashion-mnist-bytes) · [StrokeOCR](https://github.com/Biolyene/StrokeOCR) · [chinese-digit-golf](https://github.com/stantheman0128/chinese-digit-golf)
- [kana-power-context](https://github.com/tsuyoshi-otake/kana-power-context) · [TinyAZ](https://github.com/xvhuan/TinyAZ) · [overflow618byte_shougi_ev](https://github.com/01554/overflow618byte_shougi_ev) · [micro-ml](https://github.com/samheutmaker/micro-ml)
- [anxkhn/tiny-ml](https://github.com/anxkhn/tiny-ml) · [tiny-afib](https://github.com/Galaxy-ghost/tiny-afib) · [lossy-memory](https://github.com/problemindustries/lossy-memory) · [micro-emg2pose](https://github.com/superabe/micro-emg2pose)

<a id="limited"></a>

<a id="plans"></a>

**预告或待发布工作** · [5](docs/projects.zh-CN.md#plans)

- [speech-runtime](https://github.com/CaiZongyuan/speech-runtime) (待发布) · [jepa](https://github.com/pochenai/jepa) (待发布) · [Cognia](https://github.com/wxqdoit/Cognia) (待发布) · [proofs-without-neural-nets](https://github.com/wendinggao/proofs-without-neural-nets) (待发布)
- [VibeKernel](https://github.com/silencelamb/VibeKernel) (待发布)

<a id="demos"></a>

**尚未匹配仓库的 X 演示**

按主题和账号归为 [27 组](docs/leads.zh-CN.md)，已计入 X 原帖总数。

*双臂操作与五任务挑战*

- [JEPA compact policy · @cheng_zhenglin](https://x.com/cheng_zhenglin/status/2137841881212150237) · [JEPA 4287-byte demo · @dest1re](https://x.com/dest1re/status/2137850813922070931)（线索） · [Jiaxin Deng’s five tasks · @Luckystrik59211](https://x.com/Luckystrik59211/status/2137864788151808078)
- [Moving JEPA letters · @ziang_cao](https://x.com/ziang_cao/status/2137888749824639213) · [JEPA held-out trials · @ZenghaoTang](https://x.com/ZenghaoTang/status/2137949095679443322) · [Neon MuJoCo replication · @mylanyuer](https://x.com/mylanyuer/status/2138126863172247586)

*机器人程序、仿真与真机*

- [Peg insertion · @IanZhao0511](https://x.com/IanZhao0511/status/2138003573979971922)（线索） · [Online Heuristic Learning · @VectorWang2](https://x.com/VectorWang2/status/2138065188083339317) · [Washer demo · @MayonakaVending](https://x.com/MayonakaVending/status/2138118463508168751)（线索）

*灵巧手、步态与运动控制*

- [Traffic light control · @MingshuoCai](https://x.com/MingshuoCai/status/2137474439961079872) · [Pen spinning replication · @junjie_fang_](https://x.com/junjie_fang_/status/2137805345745752381) · [Physical cube reorientation · @lengtx20](https://x.com/lengtx20/status/2138098344660754743)

*视觉、生成与图形学*

- [CIFAR-100 program size · @DmitryRybin1](https://x.com/DmitryRybin1/status/2136751578006909082) · [Compact face detector · @zsakib_](https://x.com/zsakib_/status/2137682189672448412) · [Voxel and point tasks · @leo_chenghui](https://x.com/leo_chenghui/status/2138029247583473830)

*语言、音频与文档处理*

- [Speech Commands · @LotusDecoder](https://x.com/LotusDecoder/status/2137430681869492327)

*科学计算、表格预测与优化*

- [Compact protein model · @yibo_02](https://x.com/yibo_02/status/2137397448003690606)

*短程序及其衍生实现*

- [MNIST 147 bytes · @SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137307196853739661) · [PyLab digit experiment · @MechovaVila](https://x.com/MechovaVila/status/2137325525714759845) · [MNIST in x86-64 · @pmarreck](https://x.com/pmarreck/status/2137345226050084890)
- [PyLab MNIST · @ajanraj25](https://x.com/ajanraj25/status/2137349217542668606) · [Seven-segment digit conversion · @tmuskal](https://x.com/tmuskal/status/2137352142776119404) · [MNIST in Jelly · @_Wolfino](https://x.com/_Wolfino/status/2137360517400588661)
- [Jelly digit predictor · @ke_vgeniy](https://x.com/ke_vgeniy/status/2137479075799208140) · [Jelly digits · @wangyenjen](https://x.com/wangyenjen/status/2137519864122359994) · [Digit compression · @MancerAI_](https://x.com/MancerAI_/status/2137703007429263416)
- [Digit encoding · @PrateekVJoshi](https://x.com/PrateekVJoshi/status/2137722802421842348)

<a id="evaluation"></a>

### 08 · 基准、复现与评测

比较成功率之前先对齐观测权限、预算和数据划分。[七组公开记录复算](docs/EVIDENCE.md#zh) · [如何检验一次改写](docs/ANALYSIS.md#zh)

[逐项证据](docs/projects.zh-CN.md#evaluation) · [X · 6](docs/posts.zh-CN.md#evaluation) · [论文 · 6](docs/papers.zh-CN.md#evaluation) · [↑ 目录](#projects)

<a id="robot-eval"></a>

**机器人使用与具身基准** · [7](docs/projects.zh-CN.md#robot-eval)

- [GenesisBench](https://github.com/benchflow-ai/GenesisBench) · [RoboSWE-ADAPT](https://github.com/reinainblood/RoboSWE-ADAPT) · [embodied-first-exam](https://github.com/mll-lab-nu/embodied-first-exam) · [embodied-olympics](https://github.com/mll-lab-nu/embodied-olympics)
- [kinetic-gym](https://github.com/semioz/kinetic-gym) · [RUA-Arena](https://github.com/xwzhang221/RUA-Arena) · [RUABench](https://github.com/RLinf/RUABench)

<a id="experiment-eval"></a>

**程序、语言与博弈评测** · [9](docs/projects.zh-CN.md#experiment-eval)

- [EvoPolicyGym](https://github.com/Linzwcs/EvoPolicyGym) · [AAArena](https://github.com/THU-CST-SAST/AAArena) · [Autonomous Optimization Arena](https://github.com/namespace-ERI/AutonomousOptimizationArena-TrackA) · [CodeModels](https://github.com/Harzva/CodeModels)
- [code-as-model-bench](https://github.com/shangliy/code-as-model-bench) · [How Far Can HL Go?](https://github.com/yks23/How-Far-Can-Heuristic-Learning-Go) (报告) · [hl-lm](https://github.com/qianlihuang/hl-lm) · [heuristic-eval](https://github.com/vastaq/heuristic-eval)
- [weight-free-adapt](https://github.com/yellowstonely/weight-free-adapt)

<a id="references"></a>

**环境、基线与复现工具** · [7](docs/projects.zh-CN.md#references)

- [EnvPool](https://github.com/sail-sg/envpool) (基线) · [unitree_dex5s_pen_spin](https://github.com/unitreerobotics/unitree_dex5s_pen_spin) (基线) · [pybot](https://github.com/huggingface/pybot) (基线) · [mnist-lab](https://github.com/KantoYamamoto/mnist-lab)
- [ink-mnist](https://github.com/jolle-ag/ink-mnist) · [mnist-golf-lab](https://github.com/fjqz177/mnist-golf-lab) · [mnist-byte-golf-bench](https://github.com/paperpaper886/mnist-byte-golf-bench) (清单)

<a id="limits"></a>

### 09 · 局限、反例与负结果

可先读 [ImageNet 更正](https://x.com/learningPikachu/status/2054186951616397583)、[2265 转角补测](https://x.com/brianmuen/status/2138197753528254863) 和 [转笔配对复算](docs/EVIDENCE.md#pen)。来源失效与性能退步分开记录。

[逐项证据](docs/projects.zh-CN.md#limits) · [X · 29](docs/posts.zh-CN.md#limits) · [论文 · 1](docs/papers.zh-CN.md#limits) · [↑ 目录](#projects)

<a id="transfer"></a>

**迁移、接触与传感变化** · [5](docs/projects.zh-CN.md#transfer)

- [hl-policy-audit](https://github.com/EZfan/hl-policy-audit) · [heuristic-learning-experiments](https://github.com/koriyoshi2041/heuristic-learning-experiments) · [Pen spinning robustness](https://github.com/Chrisbryan17/pen-spin-robustness-evaluation) · [Maskless](https://github.com/ZemingL/Maskless)
- [tiny-shift-mnist](https://github.com/AfonsoZhang/tiny-shift-mnist)

<a id="selection"></a>

**过拟合、退步与评测缺口** · [8](docs/projects.zh-CN.md#selection)

- [Image classifier analysis](https://github.com/Quriosity-agent/articles) ([项目文件](https://github.com/Quriosity-agent/articles/blob/6f2062b034f5e7c07d6019329649f27c27f93653/2026-12-29/2026-12-29-heuristic-learning-code-as-model-en.md)) (报告) · [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) · [jacksonjp0311-gif/hl-imagenet](https://github.com/jacksonjp0311-gif/hl-imagenet) · [tiny-2048](https://github.com/neelTheCoder/tiny-2048)
- [biology-heuristic-learning](https://github.com/linnnnCTCT/biology-heuristic-learning) · [PERFIT-Bench](https://github.com/jamessfbay/PERFIT-Bench) · [HSA-Heuristic-System-Analyst](https://github.com/Sqaard/HSA-Heuristic-System-Analyst) · [mnist-48](https://github.com/immanuelstarlinger/mnist-48)

<a id="retired"></a>

**已替换的方法与失效来源** · [3](docs/projects.zh-CN.md#retired)

- [RoboDojo HL（原仓库不可访问）](docs/EVIDENCE.md#robodojo) · [gristmill-heuristics](https://github.com/Br0kenSmi1e/gristmill-heuristics) · [embodex](https://github.com/zhudongming/embodex) (报告)

<!-- projects:end -->

## 核验与补充

[七组试验复算](docs/EVIDENCE.md#zh)根据作者公开文件重计，没有重跑仿真或真机。RoboDojo HL 复查时无法访问。[完整清单](data/checks.csv)保留其 44 条历史路径。下列命令检查索引，并按固定版本复算其余 6 组共 83 份文件。

```bash
python3 scripts/build.py --check
python3 scripts/recount.py --public-only
```

[提交项目或更正](https://github.com/Sonder4/Awesome-Heuristic-Learning/issues/new/choose) · [收录方法](docs/METHOD.md#zh) · [历史检索式](data/queries.csv) · [回到目录](#projects)
