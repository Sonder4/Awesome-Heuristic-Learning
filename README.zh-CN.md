# Awesome Heuristic Learning · 启发式学习

[English](README.md) · **[全部项目直达](#projects)** · [范式分析](docs/ANALYSIS.md#zh) · [双臂操作](#manipulation) · [仿真与真机](#robotics) · [灵巧手与控制](#control) · [评测](#evaluation) · [X 演示](#demos)

在 **Heuristic Learning（HL）** 中，编程智能体观察程序的运行结果，诊断失败，再改写程序。一次机器人抓取可以只运行本地控制器。两次试验之间，智能体可以根据失败录像，改掉导致抓空的定位或重试逻辑。

## 从项目开始

| 想了解什么 | 直接打开项目 |
| --- | --- |
| HL 最初的实验 | [Learning Beyond Gradients](https://github.com/Trinkle23897/learning-beyond-gradients) · [Beating Neural Nets with Code](https://github.com/Trinkle23897/beating-neural-nets) |
| 失败后，程序具体改了什么 | [JEPA-HL](https://github.com/HHFBM/jepa-hl) · [Lenat](https://github.com/CoreSheep/lenat) · [Heuristic Hands](https://github.com/ImDipsy/heuristic-hands) |
| 怎样搭建仿真迭代流程 | [ARISE](https://github.com/YolandaXZhu/ARISE-harness) · [Agentic Self-Learning](https://github.com/graph-robots/agentic-self-learning) · [X-Harness](https://github.com/google-research/x-as-policies) |
| 怎样把策略接到真机 | [ENPIRE](https://github.com/NVlabs/ENPIRE) · [Pixel Code Policy](https://github.com/Jianghanxiao/PixelCodePolicy) · [GraspByCode](https://github.com/yusenthebot/GraspByCode) |
| 如何判断改动是否有效 | [EvoPolicyGym](https://github.com/Linzwcs/EvoPolicyGym) · [HL Policy Audit](https://github.com/EZfan/hl-policy-audit) · [转笔鲁棒性实验](https://github.com/Chrisbryan17/pen-spin-robustness-evaluation) |

[原始文章](https://trinkle23897.github.io/learning-beyond-gradients/)（[原帖](https://x.com/Trinkle23897/status/2052596837547495549)） · [后续实验](https://trinkle23897.github.io/beating-neural-nets/)（[原帖](https://x.com/Trinkle23897/status/2136741783677829219)） · [HL 专题](docs/hl.zh-CN.md) · [全部项目说明](docs/projects.zh-CN.md) · [X 原帖](docs/posts.zh-CN.md) · [待匹配演示](docs/leads.zh-CN.md) · [论文](docs/papers.zh-CN.md) · [补充项目](CONTRIBUTING.md)

## 怎么判断程序学到了什么

**把执行和改写分开。** 机械臂抓空后重新拍照，属于执行时的反馈控制。智能体从回放中发现腕部误报导致反复后退，于是改写重试逻辑，让下一版程序记住刚才放弃抓取的物体。[JEPA-HL 改动记录](https://github.com/HHFBM/jepa-hl/blob/090defc19af493f9e28f71e0b68d6b7ea2cd863d/round2/U/freeze.md)

**在相同条件下比较新旧版本。** JEPA-HL 第一轮用同一批 120 次仿真筛选策略。入选方案修复 49 次失败，同时损失 1 次原本的成功。第二轮，上一版和四个候选均通过 200/200。最终入选的是源码最短的候选。[逐轮复算与适用范围](docs/ANALYSIS.md#zh)

**改变环境再测。** [2265](https://github.com/brian-muen/2265) 只从 RGB 获取观测，扩大初始转角后作者[报告部分任务退步](https://x.com/brianmuen/status/2138197753528254863)。[PiPER Heuristics](https://github.com/LIHUA919/piper-heuristics) 可以直接读取仿真物体状态。比较两者前，先核对输入权限。[九份五任务挑战提交](docs/CHALLENGE.md) · [七组公开实验复算](docs/EVIDENCE.md#zh)

**2026 年 12 月 30 日** · [260 个 GitHub 仓库](data/projects.csv) · [153 条 X 帖子及回复](data/posts.csv) · [26 篇论文](data/papers.csv)

其中 **87 个**明确以 HL 介绍相关工作，**54 个**是关联实验，**109 个**是相邻方法、对照或衍生实现，**10 个**是专题清单。5 个条目的相关实现仍待发布。仓库数不等于独立实验数。[筛选说明](docs/METHOD.md#zh)

<!-- projects:start -->

<a id="projects"></a>

## 项目直达

点击项目名直接进入 GitHub。专题旁的数字链接到版本、说明和 X 原帖。同名项目保留作者名。

[源头工作与参考环境](#origins) · [双臂操作与五任务挑战](#manipulation) · [机器人程序、仿真与真机](#robotics) · [灵巧手、步态与运动控制](#control) · [评测、审计与失败分析](#evaluation) · [视觉、生成与图形学](#vision) · [语言、音频与文档处理](#language) · [游戏、谜题与推理](#games) · [科学计算、表格预测与优化](#science) · [智能体迭代与开发工具](#tools) · [研究工具与其他应用](#applications) · [附录 · 短程序及其衍生实现](#compact) · [其他专题清单](#indexes) · [发布预告与边界案例](#limited) · [X 演示](#demos)

<a id="origins"></a>

### 源头工作与参考环境

[4](docs/projects.zh-CN.md#origins) 份项目说明 · [4](docs/posts.zh-CN.md#origins) 条 X 原帖及回复 · [↑ 目录](#projects)

**HL**

- [Learning Beyond Gradients](https://github.com/Trinkle23897/learning-beyond-gradients) · [Beating Neural Nets with Code](https://github.com/Trinkle23897/beating-neural-nets)

**相关项目**

- [envpool](https://github.com/sail-sg/envpool) (基线) · [unitree_dex5s_pen_spin](https://github.com/unitreerobotics/unitree_dex5s_pen_spin) (基线)

<a id="manipulation"></a>

### 双臂操作与五任务挑战

[20](docs/projects.zh-CN.md#manipulation) 份项目说明 · [29](docs/posts.zh-CN.md#manipulation) 条 X 原帖及回复 · [↑ 目录](#projects)

这里的 JEPA 常指桌面上的四个字母。比较分数前，请先看[九份挑战提交的输入和计量差异](docs/CHALLENGE.md)。

**HL**

- [Lenat](https://github.com/CoreSheep/lenat) · [intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) · [JEPA-HL](https://github.com/HHFBM/jepa-hl) · [piper-heuristics](https://github.com/LIHUA919/piper-heuristics)
- [heuristic-piper](https://github.com/hrm-666/heuristic-piper) · [solved-jepa-4plus1-hl](https://github.com/PzMNo1/solved-jepa-4plus1-hl) · [heuristic-jepa-3d](https://github.com/DrErwin/heuristic-jepa-3d) · [heuristic-learning-practice](https://github.com/yokipan77-gif/heuristic-learning-practice)
- [evocode](https://github.com/zirui/evocode)

**关联实验**

- [2265](https://github.com/brian-muen/2265) · [myjepa](https://github.com/HaochenZhao/myjepa) · [5kb-robot](https://github.com/ziangit/5kb-robot) · [Five on CPU](https://github.com/gaoypeng/gaoypeng.github.io) ([项目文件](https://github.com/gaoypeng/gaoypeng.github.io/blob/4ee6d1f71594b4ecb7c70d24855195ea0638d203/code-solve-jepa/policy.py))
- [code2jepa](https://github.com/LinghaoChan/code2jepa) · [intact-zero-5kb](https://github.com/ZhiyaoWen999/intact-zero-5kb) · [jepa-rgb](https://github.com/jiayaoqijia/jepa-rgb) · [jepa-letters](https://github.com/KenWuqianghao/jepa-letters)
- [five-demos-mujoco](https://github.com/YasinOlin/five-demos-mujoco) · [airpods-499b](https://github.com/yuefengw/airpods-499b)

**相关项目**

- [code-solve-jepa](https://github.com/allen-yi-95/code-solve-jepa)

<a id="robotics"></a>

### 机器人程序、仿真与真机

[26](docs/projects.zh-CN.md#robotics) 份项目说明 · [24](docs/posts.zh-CN.md#robotics) 条 X 原帖及回复 · [↑ 目录](#projects)

**HL**

- [ENPIRE](https://github.com/NVlabs/ENPIRE) · [GraspByCode](https://github.com/yusenthebot/GraspByCode) · [RoboDojo HL](https://github.com/tonyzhu163/robodojo-hl) · [RUA-Rule](https://github.com/WeiminWu2000/RUA-Rule)
- [Heuristic Air Hockey](https://github.com/study-overflow/Robotics-Final-HeuristicAirhockey)

**关联实验**

- [tiny-return](https://github.com/meiotoufa/tiny-return) · [SO-101 sim-to-real](https://github.com/XuyangZz/xuyangZz.github.io) ([项目文件](https://github.com/XuyangZz/xuyangZz.github.io/blob/10e0d7823ec680666616a00d71391c1ff4ccc266/essays/so101-sim-to-real.md)) (报告)

**相关项目**

- [ARISE Harness](https://github.com/YolandaXZhu/ARISE-harness) · [agentic-data-curation](https://github.com/YolandaXZhu/agentic-data-curation) · [agentic-self-learning](https://github.com/graph-robots/agentic-self-learning) · [graph-as-policy](https://github.com/graph-robots/graph-as-policy)
- [Berkeley Agentic Robotics Toolkit](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit) · [X-Harness](https://github.com/google-research/x-as-policies) · [Jianghanxiao/PixelCodePolicy](https://github.com/Jianghanxiao/PixelCodePolicy) · [AgenDexGrasp](https://github.com/ForthgoerGa/AgenDexGrasp)
- [aloha-fold-and-box](https://github.com/ZhongYeah1/aloha-fold-and-box) · [fold-by-code](https://github.com/smith-nathanh/fold-by-code) · [world-models-as-unit-tests](https://github.com/DongzheZheng/world-models-as-unit-tests) · [TouchMem](https://github.com/FVL-Repo/TouchMem)
- [Embodied Turing Machines](https://github.com/etmcode-bit/etmcode-bit.github.io) (报告) · [robotics-at-home-2x2](https://github.com/hzyjerry/robotics-at-home-2x2) (报告) · [ENPIRE-so101](https://github.com/shimamooo/ENPIRE-so101) · [push-alphabet](https://github.com/ehehee/push-alphabet)
- [JaxonZhu/PixelCodePolicy](https://github.com/JaxonZhu/PixelCodePolicy) · [open-robot-skills](https://github.com/graph-robots/open-robot-skills) · [robosimstudio](https://github.com/robosimstudio/robosimstudio)

<a id="control"></a>

### 灵巧手、步态与运动控制

[20](docs/projects.zh-CN.md#control) 份项目说明 · [23](docs/posts.zh-CN.md#control) 条 X 原帖及回复 · [↑ 目录](#projects)

**HL**

- [revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning) · [g1-heuristic-learning](https://github.com/DavidLXu/g1-heuristic-learning) · [dex-piano](https://github.com/abenoharukas/dex-piano) · [elf3-heuristic-learning](https://github.com/MineSunshineone/elf3-heuristic-learning)
- [agent-humanoid-retargeter](https://github.com/skywalkertzh/agent-humanoid-retargeter) · [cbwbt_blog](https://github.com/fxxie2/cbwbt_blog) · [zero-nn-humanoid](https://github.com/ottoctrl/zero-nn-humanoid) · [codeTrack](https://github.com/Huy-Quang-Dao/codeTrack)

**关联实验**

- [Heuristic Hands](https://github.com/ImDipsy/heuristic-hands) · [PenRehearsal](https://github.com/ArtificialZeng/PenRehearsal) · [backflip-hl](https://github.com/ljding94/backflip-hl) · [mujoco-highwire](https://github.com/fangchenantek/mujoco-highwire)
- [beating-driving-nns-with-1kb](https://github.com/ziangit/beating-driving-nns-with-1kb)

**相关项目**

- [Genesis-Robot-HL-Repro](https://github.com/Mozilla2004/Genesis-Robot-HL-Repro) · [g1-harness](https://github.com/amar3012005/g1-harness) · [acta-agentic-control](https://github.com/my-rice/acta-agentic-control) · [ReLink](https://github.com/ArtificialZeng/ReLink)
- [can-you-kick-like-ronaldo](https://github.com/gcgarychen25/can-you-kick-like-ronaldo) · [AL_Walker](https://github.com/AlanLiangC/AL_Walker) · [co-retargeting](https://github.com/mengchongxi/co-retargeting) (报告)

<a id="evaluation"></a>

### 评测、审计与失败分析

[15](docs/projects.zh-CN.md#evaluation) 份项目说明 · [1](docs/posts.zh-CN.md#evaluation) 条 X 原帖及回复 · [↑ 目录](#projects)

**HL**

- [hl-policy-audit](https://github.com/EZfan/hl-policy-audit) · [heuristic-learning-experiments](https://github.com/koriyoshi2041/heuristic-learning-experiments) · [EvoPolicyGym](https://github.com/Linzwcs/EvoPolicyGym) · [AAArena](https://github.com/THU-CST-SAST/AAArena)
- [How Far Can HL Go?](https://github.com/yks23/How-Far-Can-Heuristic-Learning-Go) (报告)

**关联实验**

- [GenesisBench](https://github.com/benchflow-ai/GenesisBench) · [CodeModels](https://github.com/Harzva/CodeModels) · [Image classifier analysis](https://github.com/Quriosity-agent/articles) ([项目文件](https://github.com/Quriosity-agent/articles/blob/6f2062b034f5e7c07d6019329649f27c27f93653/2026-12-29/2026-12-29-heuristic-learning-code-as-model-en.md)) (报告) · [Pen spinning robustness](https://github.com/Chrisbryan17/pen-spin-robustness-evaluation)

**相关项目**

- [RoboSWE-ADAPT](https://github.com/reinainblood/RoboSWE-ADAPT) · [embodied-first-exam](https://github.com/mll-lab-nu/embodied-first-exam) · [embodied-olympics](https://github.com/mll-lab-nu/embodied-olympics) · [kinetic-gym](https://github.com/semioz/kinetic-gym)
- [Autonomous Optimization Arena](https://github.com/namespace-ERI/AutonomousOptimizationArena-TrackA) · [code-as-model-bench](https://github.com/shangliy/code-as-model-bench)

<a id="vision"></a>

### 视觉、生成与图形学

[15](docs/projects.zh-CN.md#vision) 份项目说明 · [22](docs/posts.zh-CN.md#vision) 条 X 原帖及回复 · [↑ 目录](#projects)

**HL**

- [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) · [heuristic-learning-imagenet](https://github.com/shentonyan/heuristic-learning-imagenet) · [flashface-numpy](https://github.com/SnowingFox/flashface-numpy) · [code-golf](https://github.com/jiangyinzuo/code-golf)

**关联实验**

- [jacksonjp0311-gif/hl-imagenet](https://github.com/jacksonjp0311-gif/hl-imagenet) · [few-shot-imagenet](https://github.com/dangxingyu/few-shot-imagenet) · [cat-or-elephant](https://github.com/ChannelMinusOne/cat-or-elephant) · [Maskless](https://github.com/ZemingL/Maskless)
- [tiny-face-landmarks](https://github.com/XiaobenLi00/tiny-face-landmarks) · [ocr-without-neural-nets](https://github.com/YesianRohn/ocr-without-neural-nets) · [InkMatch](https://github.com/ArtificialZeng/InkMatch) · [Image generation with code](https://github.com/a-little-hoof/beating-neural-nets-in-generation)
- [heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field) · [Computational-Graphics-THU-2018](https://github.com/Trinkle23897/Computational-Graphics-THU-2018) · [MNIST under 1 KB](https://github.com/CoreSheep/MNIST-Under-1KB-Without-Neural-Nets)

<a id="language"></a>

### 语言、音频与文档处理

[13](docs/projects.zh-CN.md#language) 份项目说明 · [9](docs/posts.zh-CN.md#language) 条 X 原帖及回复 · [↑ 目录](#projects)

**HL**

- [table-extract-hl](https://github.com/Saidgurbuz/table-extract-hl) · [pdf2epub-hl](https://github.com/sragnarsson/pdf2epub-hl) · [hl-webxtract](https://github.com/lyra-one/hl-webxtract) · [hl-lm](https://github.com/qianlihuang/hl-lm)
- [hl-agi](https://github.com/Zhuohao-Li/hl-agi)

**关联实验**

- [heuristic-nlp](https://github.com/SaladDay/heuristic-nlp) · [micro-langid](https://github.com/krisgale34/micro-langid) · [kws-without-neural-nets](https://github.com/swagshaw/kws-without-neural-nets) · [AlgoDig](https://github.com/nickfast2025/AlgoDig)

**相关项目**

- [tiny-vad-hl](https://github.com/LIHUA919/tiny-vad-hl) · [pybot](https://github.com/huggingface/pybot) (基线) · [Blooduck](https://github.com/Mahdikalantari555/Blooduck) (报告) · [project-shijing](https://github.com/shanec7825/project-shijing)

<a id="games"></a>

### 游戏、谜题与推理

[23](docs/projects.zh-CN.md#games) 份项目说明 · [7](docs/posts.zh-CN.md#games) 条 X 原帖及回复 · [↑ 目录](#projects)

**HL**

- [pong-heuristic-learning](https://github.com/zpjbtdjm/pong-heuristic-learning) · [XiangqiHL](https://github.com/Hchnr/XiangqiHL) · [ARC-HL](https://github.com/carpenter-h/ARC-HL) · [polyphony-arc-3](https://github.com/Mininglamp-AI/polyphony-arc-3)
- [heuristic-learning-snake](https://github.com/hushicai/heuristic-learning-snake) · [snake-arena-hl-trainer](https://github.com/Mrchen116/snake-arena-hl-trainer) · [Always_try_to_learn](https://github.com/ChesterHsieh/Always_try_to_learn) · [software_as_llm](https://github.com/Luoject/software_as_llm)
- [poker-arena-starter-kit](https://github.com/devfun-org/poker-arena-starter-kit) · [doudizhu-hl](https://github.com/chchiuleroy/doudizhu-hl) · [thirteen-poker](https://github.com/chchiuleroy/thirteen-poker) · [darkchess_npc-with-hl](https://github.com/chchiuleroy/darkchess_npc-with-hl)
- [TetrisAiLab](https://github.com/AndyLongest/TetrisAiLab)

**关联实验**

- [tiny-2048](https://github.com/neelTheCoder/tiny-2048) · [1-byte-rock-paper-scissors](https://github.com/muto404/1-byte-rock-paper-scissors) · [xorex-fx](https://github.com/rndmcnlly/xorex-fx) (报告)

**相关项目**

- [pachislot_mali_by_hl_design](https://github.com/chchiuleroy/pachislot_mali_by_hl_design) · [orbit-wars](https://github.com/evancbarnett/orbit-wars) · [blind-cube-robot](https://github.com/chinaflowdev/blind-cube-robot) · [drq](https://github.com/SakanaAI/drq)
- [lawnsonic-poker-agent](https://github.com/Lawnsonic/lawnsonic-poker-agent) · [arenadev_poker](https://github.com/LolExile/arenadev_poker) · [poker-bot](https://github.com/travelfromfuture/poker-bot)

<a id="science"></a>

### 科学计算、表格预测与优化

[12](docs/projects.zh-CN.md#science) 份项目说明 · [8](docs/posts.zh-CN.md#science) 条 X 原帖及回复 · [↑ 目录](#projects)

**HL**

- [fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) (协议) · [hl-rsi-bubble-column](https://github.com/LZF1111/hl-rsi-bubble-column) · [QM9 energy prediction](https://github.com/JGong-CatenaryGong/beating-schnet-without-neural-nets) · [Heuristic-Learning-Tabular](https://github.com/NJUAgent/Heuristic-Learning-Tabular)
- [biology-heuristic-learning](https://github.com/linnnnCTCT/biology-heuristic-learning) · [medical-heuristic-learning](https://github.com/MPU-Li-OmicsLab/medical-heuristic-learning) · [HL-ECG](https://github.com/ZeroDevi1/HL-ECG) · [Wind power forecasting](https://github.com/chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-with-Heuristic-Learning-Sequential-Bayesian-Inference)
- [AI4SMT](https://github.com/LucianoXu/AI4SMT)

**关联实验**

- [life.zip](https://github.com/Open-SSI/life.zip) · [Fatigue limit inference](https://github.com/chchiuleroy/Random_fatigue_limit-full_baysian_inference-data_augmentation-heuristic_learning)

**相关项目**

- [LitCEoH](https://github.com/nico-koltermann/LitCEoH)

<a id="tools"></a>

### 智能体迭代与开发工具

[24](docs/projects.zh-CN.md#tools) 份项目说明 · [1](docs/posts.zh-CN.md#tools) 条 X 原帖及回复 · [↑ 目录](#projects)

**HL**

- [heuristic-learning-loop](https://github.com/zzzeal2026/heuristic-learning-loop) · [heuristic-learning-kit](https://github.com/nittygritty-zzy/heuristic-learning-kit) · [heuristic-learning-plugin](https://github.com/zgdllt/heuristic-learning-plugin) · [hl-template](https://github.com/sragnarsson/hl-template)
- [hl-framework](https://github.com/wonderful-0803/hl-framework) · [program-space](https://github.com/Beckettsapere824/program-space) · [loopback-hl](https://github.com/StefanRohringer/loopback-hl) · [mini_hl_lab](https://github.com/rrrKK318/mini_hl_lab)
- [heuristic-learning](https://github.com/felixlark/heuristic-learning) (报告) · [skillmentor](https://github.com/wangleye/skillmentor) · [harness-evolver](https://github.com/timwhitez/harness-evolver) · [LBG](https://github.com/LiuChaoXD/LBG)
- [weight-free-adapt](https://github.com/yellowstonely/weight-free-adapt) · [Infra-Skills](https://github.com/CUHKSZzxy/Infra-Skills) (协议)

**关联实验**

- [outer_loop](https://github.com/yzhu319/outer_loop) · [drsi-anything-programme](https://github.com/SMU-DIGA/drsi-anything-programme) (报告) · [heuristic-eval](https://github.com/vastaq/heuristic-eval) · [jev-heuristic-adapter](https://github.com/Ki-Seki/jev-heuristic-adapter)
- [Workflow-Learning-Agent-Runtime](https://github.com/MessyLab/Workflow-Learning-Agent-Runtime) · [GEPASE](https://github.com/luckyxinggo/GEPASE) · [self-improving-agent-v](https://github.com/glangzh/self-improving-agent-v)

**相关项目**

- [escher-loop](https://github.com/scaling-group/escher-loop) · [noesis](https://github.com/nightwhite/noesis) · [helix](https://github.com/KE7/helix)

<a id="applications"></a>

### 研究工具与其他应用

[17](docs/projects.zh-CN.md#applications) 份项目说明 · [↑ 目录](#projects)

**HL**

- [GrowLoop](https://github.com/AMAPVOICE/GrowLoop) (报告) · [PERFIT-Bench](https://github.com/jamessfbay/PERFIT-Bench) · [archive-classifier](https://github.com/misdolicc/archive-classifier) · [AtmaPlot](https://github.com/s010mn/AtmaPlot)
- [Product-to-patent HL](https://github.com/ZiAngGu1/product-to-patent-heuristic-learning) · [Fraud detection](https://github.com/geneweng/heuristic) · [hl-quant](https://github.com/toddwyl/hl-quant) · [LBG-Agent](https://github.com/Ivis4ml/LBG-Agent)
- [Hello Crystal](https://github.com/API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL) · [HSA-Heuristic-System-Analyst](https://github.com/Sqaard/HSA-Heuristic-System-Analyst)

**关联实验**

- [paper-heuristic-system](https://github.com/JerryLi1218/paper-heuristic-system) · [gristmill-heuristics](https://github.com/Br0kenSmi1e/gristmill-heuristics) · [heuris](https://github.com/timmyyuan/heuris) · [ita](https://github.com/zcs366/ita)

**相关项目**

- [hl-log-compiler](https://github.com/EpsilonHQ/hl-log-compiler) · [PlaybookMate](https://github.com/Jnnndjjsnxbhhunheng/PlaybookMate) · [mimiclaw](https://github.com/memovai/mimiclaw) ([项目文件](https://github.com/memovai/mimiclaw/blob/9d2ff9b2e3a8c8238783862770dcc1c3aba8f3d0/spiffs_data/skills/uc-heuristic/SKILL.md))

<a id="compact"></a>

### 附录 · 短程序及其衍生实现

[54](docs/projects.zh-CN.md#compact) 份项目说明 · [23](docs/posts.zh-CN.md#compact) 条 X 原帖及回复 · [↑ 目录](#projects)

这一组追踪[数字分类挑战](https://x.com/MilesCranmer/status/2137236204248764563)与移植。程序很小，本身不能说明智能体如何改进了它。

- [anxkhn/tiny-ml](https://github.com/anxkhn/tiny-ml) · [Bozu1206/mnist-golf](https://github.com/Bozu1206/mnist-golf) · [byte-sized-classifiers](https://github.com/elcronos/byte-sized-classifiers) · [ByteDigits](https://github.com/Kane1440/ByteDigits)
- [CellGolf](https://github.com/paperpaper886/CellGolf) · [chinese-digit-golf](https://github.com/stantheman0128/chinese-digit-golf) · [Crumbforge](https://github.com/joe10897/Crumbforge) · [digit-lab](https://github.com/0xAm1r/digit-lab)
- [DigitPad](https://github.com/KantoYamamoto/DigitPad) · [fashion-mnist-bytes](https://github.com/DavidGarson/fashion-mnist-bytes) · [ftlc-mnist](https://github.com/catethos/ftlc-mnist) · [go-neo-mnist](https://github.com/mattn/go-neo-mnist)
- [imprasukjain/Tiny-ML](https://github.com/imprasukjain/Tiny-ML) · [ink-mnist](https://github.com/jolle-ag/ink-mnist) · [kana-power-context](https://github.com/tsuyoshi-otake/kana-power-context) · [lossy-memory](https://github.com/problemindustries/lossy-memory)
- [micro-emg2pose](https://github.com/superabe/micro-emg2pose) · [micro-ml](https://github.com/samheutmaker/micro-ml) · [mnist](https://github.com/ajanraj/mnist) · [mnist-146](https://github.com/Paulander/mnist-146)
- [mnist-154](https://github.com/paul-tian/mnist-154) · [mnist-154-mlx](https://github.com/CodeWithBehnam/mnist-154-mlx) · [mnist-48](https://github.com/immanuelstarlinger/mnist-48) · [mnist-548](https://github.com/immanuelstarlinger/mnist-548)
- [mnist-628](https://github.com/immanuelstarlinger/mnist-628) · [mnist-78-jelly](https://github.com/immanuelstarlinger/mnist-78-jelly) · [mnist-79](https://github.com/Pankaj3112/mnist-79) · [mnist-85](https://github.com/AngadBasandrai/mnist-85)
- [mnist-binary](https://github.com/vukvukovich/mnist-binary) · [mnist-byte-golf](https://github.com/dh50110/mnist-byte-golf) · [mnist-golf-1000](https://github.com/jphilleo/mnist-golf-1000) · [mnist-golf-lab](https://github.com/fjqz177/mnist-golf-lab)
- [mnist-golf-web-tweet](https://github.com/paznip/mnist-golf-web-tweet) · [mnist-lab](https://github.com/KantoYamamoto/mnist-lab) · [MNIST_142](https://github.com/S0ME2/MNIST_142) · [MNIST_146](https://github.com/S0ME2/MNIST_146)
- [MNIST_test](https://github.com/ishii4290-gif/MNIST_test) · [numpy-minis](https://github.com/elcronos/numpy-minis) · [overflow618byte_shougi_ev](https://github.com/01554/overflow618byte_shougi_ev) · [peak398](https://github.com/andreasparaskeva/peak398)
- [pico-tts-687](https://github.com/byin-cwi/pico-tts-687) · [SanderGi/MNIST-Golf](https://github.com/SanderGi/MNIST-Golf) · [shortest_minst_research](https://github.com/ntuaha/shortest_minst_research) · [small-mnist](https://github.com/Vincentqyw/small-mnist)
- [smallest-mnist](https://github.com/joedzado/smallest-mnist) · [StrokeOCR](https://github.com/Biolyene/StrokeOCR) · [swift-neo-mnist](https://github.com/KantoYamamoto/swift-neo-mnist) · [thales-digits](https://github.com/ubiubi18/thales-digits)
- [tiny-afib](https://github.com/Galaxy-ghost/tiny-afib) · [tiny-digits](https://github.com/mikepapadim/tiny-digits) · [tiny-mnist-exe](https://github.com/ynishi2014/tiny-mnist-exe) · [tiny-mnist-lab](https://github.com/Bruce-391/tiny-mnist-lab)
- [tiny-shift-mnist](https://github.com/AfonsoZhang/tiny-shift-mnist) · [TinyAZ](https://github.com/xvhuan/TinyAZ)

<a id="indexes"></a>

### 其他专题清单

[10](docs/projects.zh-CN.md#indexes) 份项目说明 · [↑ 目录](#projects)

- [awesome-hl-experiments](https://github.com/qianjinhao/awesome-hl-experiments) · [awesome-physical-harness](https://github.com/acensia/awesome-physical-harness) · [awesome-solved-jepa](https://github.com/Tesla-SHT/awesome-solved-jepa) · [Coding2Anything](https://github.com/OpenDCAI/Coding2Anything)
- [Frontier Models as Robot Policies](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies) · [guozihang/awesome-heuristic-learning](https://github.com/guozihang/awesome-heuristic-learning) · [LV-Robotics-Lab/awesome-heuristic-learning](https://github.com/LV-Robotics-Lab/awesome-heuristic-learning) · [lyra-one/awesome-heuristic-learning](https://github.com/lyra-one/awesome-heuristic-learning)
- [mnist-byte-golf-bench](https://github.com/paperpaper886/mnist-byte-golf-bench) · [Ryanhu2001/awesome-heuristic-learning](https://github.com/Ryanhu2001/awesome-heuristic-learning)

<a id="limited"></a>

### 发布预告与边界案例

[7](docs/projects.zh-CN.md#limited) 份项目说明 · [2](docs/posts.zh-CN.md#limited) 条 X 原帖及回复 · [↑ 目录](#projects)

部分条目只有计划、历史记录或论文介绍页，使用前请核对发布状态。

**HL**

- [jepa](https://github.com/pochenai/jepa) (待发布) · [Cognia](https://github.com/wxqdoit/Cognia) (待发布) · [proofs-without-neural-nets](https://github.com/wendinggao/proofs-without-neural-nets) (待发布)

**关联实验**

- [VibeKernel](https://github.com/silencelamb/VibeKernel) (待发布) · [embodex](https://github.com/zhudongming/embodex) (报告)

**相关项目**

- [speech-runtime](https://github.com/CaiZongyuan/speech-runtime) (待发布) · [WISP](https://github.com/UM-ARM-Lab/wisp) (报告)

<a id="demos"></a>

### 尚未匹配仓库的 X 演示

按主题和账号汇总为 [27 组演示与线索](docs/leads.zh-CN.md)。下方链接直达 X。目前未确认对应的作者仓库。

**双臂操作与五任务挑战**

- [JEPA compact policy · @cheng_zhenglin](https://x.com/cheng_zhenglin/status/2137841881212150237) · [JEPA 4287-byte demo · @dest1re](https://x.com/dest1re/status/2137850813922070931)（线索） · [Jiaxin Deng’s five tasks · @Luckystrik59211](https://x.com/Luckystrik59211/status/2137864788151808078)
- [Moving JEPA letters · @ziang_cao](https://x.com/ziang_cao/status/2137888749824639213) · [JEPA held-out trials · @ZenghaoTang](https://x.com/ZenghaoTang/status/2137949095679443322) · [Neon MuJoCo replication · @mylanyuer](https://x.com/mylanyuer/status/2138126863172247586)

**机器人程序、仿真与真机**

- [Peg insertion · @IanZhao0511](https://x.com/IanZhao0511/status/2138003573979971922)（线索） · [Online Heuristic Learning · @VectorWang2](https://x.com/VectorWang2/status/2138065188083339317) · [Washer demo · @MayonakaVending](https://x.com/MayonakaVending/status/2138118463508168751)（线索）

**灵巧手、步态与运动控制**

- [Traffic light control · @MingshuoCai](https://x.com/MingshuoCai/status/2137474439961079872) · [Pen spinning replication · @junjie_fang_](https://x.com/junjie_fang_/status/2137805345745752381) · [Physical cube reorientation · @lengtx20](https://x.com/lengtx20/status/2138098344660754743)

**视觉、生成与图形学**

- [CIFAR-100 program size · @DmitryRybin1](https://x.com/DmitryRybin1/status/2136751578006909082) · [Compact face detector · @zsakib_](https://x.com/zsakib_/status/2137682189672448412) · [Voxel and point tasks · @leo_chenghui](https://x.com/leo_chenghui/status/2138029247583473830)

**语言、音频与文档处理**

- [Speech Commands · @LotusDecoder](https://x.com/LotusDecoder/status/2137430681869492327)

**科学计算、表格预测与优化**

- [Compact protein model · @yibo_02](https://x.com/yibo_02/status/2137397448003690606)

**附录 · 短程序及其衍生实现**

- [MNIST 147 bytes · @SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137307196853739661) · [PyLab digit experiment · @MechovaVila](https://x.com/MechovaVila/status/2137325525714759845) · [MNIST in x86-64 · @pmarreck](https://x.com/pmarreck/status/2137345226050084890)
- [PyLab MNIST · @ajanraj25](https://x.com/ajanraj25/status/2137349217542668606) · [Seven-segment digit conversion · @tmuskal](https://x.com/tmuskal/status/2137352142776119404) · [MNIST in Jelly · @_Wolfino](https://x.com/_Wolfino/status/2137360517400588661)
- [Jelly digit predictor · @ke_vgeniy](https://x.com/ke_vgeniy/status/2137479075799208140) · [Jelly digits · @wangyenjen](https://x.com/wangyenjen/status/2137519864122359994) · [Digit compression · @MancerAI_](https://x.com/MancerAI_/status/2137703007429263416)
- [Digit encoding · @PrateekVJoshi](https://x.com/PrateekVJoshi/status/2137722802421842348)

<!-- projects:end -->

## 核验数据

[七组数据复算](docs/EVIDENCE.md#zh) 使用作者公开的实验记录，未重跑仿真或真机。[X 原帖索引](docs/posts.zh-CN.md) 区分项目发布、回复、质疑和更正，未匹配到具体仓库的项目保留原帖。

```bash
python3 scripts/build.py --check
python3 scripts/recount.py
```

第一条命令校验本地索引和首页的项目直达链接。第二条从 GitHub 下载 [127 份固定版本的公开数据](data/checks.csv)，逐份校验摘要并复算，不执行上游项目代码。

[提交项目或更正](https://github.com/Sonder4/Awesome-Heuristic-Learning/issues/new/choose) · [收录标准](docs/METHOD.md#zh) · [完整检索式](data/queries.csv)
