# Awesome Heuristic Learning

[简体中文](README.zh-CN.md) · **[Browse nine sections](#projects)** · [History](#history) · [Robots and RUA](#robotics) · [Weight editing](#weights) · [Negative results](#limits) · [X demos](#demos) · [Contribute](CONTRIBUTING.md)

A robot can take another picture after a failed grasp and try again with the same controller. A coding agent can also inspect the replay, rewrite the retry rule and keep the fix for the next trial. **What changed in the program?** This collection starts from [Jiayi Weng’s definition of Heuristic Learning (HL)](https://trinkle23897.github.io/learning-beyond-gradients/) and follows the evidence for those revisions.

**Robot-use agents (RUA) operate robots through tools. HL describes how feedback changes software.** An agent can use a fixed controller or revise it between trials. The index separates author terminology, the update mechanism and test evidence. It also covers precursors, comparisons and community demonstrations. [Classification and boundary cases](docs/TAXONOMY.md) · [Analysis](docs/ANALYSIS.md)

| Start with these four projects | What to inspect |
| --- | --- |
| [JEPA-HL](https://github.com/HHFBM/jepa-hl) | In [round one](docs/ANALYSIS.md), color normalization fixed 49 failures and lost one previous success on 120 matched simulation starts. The retry rule changed in round two. |
| [ENPIRE](https://github.com/NVlabs/ENPIRE) | The authors explicitly use HL for [Push-T](https://arxiv.org/html/2606.19980v1#S3.SS1) and train neural policies for [pin insertion](https://arxiv.org/html/2606.19980v1#S3.SS2). |
| [X-Harness](https://github.com/google-research/x-as-policies) | Compare [revising and selecting a program between trials](https://arxiv.org/html/2611.34778v1#S5.SS2) with [rescuing a single execution](https://arxiv.org/html/2611.34778v1#S5.SS3). |
| [Fast-RUA](https://github.com/roboterax/Fast-RUA) | [Supervised fine-tuning and reinforcement learning](https://arxiv.org/abs/2612.06021) update the model. Robot use by itself tells us little about revisions to policy code. |

<!-- projects:start -->

<a id="projects"></a>

## Browse by question

**2026-12-30 UTC** · [271 repository records](data/projects.csv) · **270 public** · 1 unavailable · [153 X posts and replies](data/posts.csv) · [38 arXiv papers](data/papers.csv) · [127 evidence files](data/checks.csv)

Each repository is counted once. Follow a name to GitHub or a count to its evidence. Across sections, [93 records use HL terminology](docs/hl.md) and [50 describe agent revisions](docs/loops.md). [31 satisfy both criteria](docs/loops.md#both). The total includes 5 planned releases.

| Section | Reading guide | Records |
| --- | --- | --- |
| [01 · Foundations & Definitions](#foundations) | What does the coding agent keep between trials? | [9](docs/projects.md#foundations) |
| [02 · Historical Foundations](#history) | Which ideas were published before the May 2026 essay? | [7](docs/projects.md#history) |
| [03 · Explicit Heuristic Learning](#explicit) | Which authors frame their work as HL, and what have they released? | [50](docs/projects.md#explicit) |
| [04 · Related Methods](#related) | How do other approaches search, score and keep revisions? | [15](docs/projects.md#related) |
| [05 · HL × Robotics](#robotics) | When does robot feedback change the next program? | [69](docs/projects.md#robotics) |
| [06 · HL × Neural Networks](#neural) | Does the agent edit code, rewards or model weights? | [8](docs/projects.md#neural) |
| [07 · Community Experiments](#community) | Which challenges, replications and ports can you inspect? | [74](docs/projects.md#community) |
| [08 · Benchmarks & Evaluation](#evaluation) | What is measured, on which examples, with what budget? | [23](docs/projects.md#evaluation) |
| [09 · Limitations & Negative Results](#limits) | Which changes failed, lost cases or did not transfer? | [16](docs/projects.md#limits) |

[All projects](docs/projects.md) · [Filter by subject](docs/projects.md#topics) · [X posts](docs/posts.md) · [27 unmatched demos](#demos) · [Papers](docs/papers.md) · [Classification rules](docs/TAXONOMY.md)

<a id="foundations"></a>

### 01 · Foundations & Definitions

Start with [Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/) ([post](https://x.com/Trinkle23897/status/2052596837547495549)) and [Beating Neural Nets with Code](https://trinkle23897.github.io/beating-neural-nets/) ([post](https://x.com/Trinkle23897/status/2136741783677829219)). The maintained system can include code, diagnostics and memory.

[Evidence](docs/projects.md#foundations) · [X · 11](docs/posts.md#foundations) · [↑ Directory](#projects)

<a id="origins"></a>

<a id="essays"></a>

**Jiayi Weng’s essays and experiments** · [2](docs/projects.md#essays)

- [Learning Beyond Gradients](https://github.com/Trinkle23897/learning-beyond-gradients) · [Beating Neural Nets with Code](https://github.com/Trinkle23897/beating-neural-nets)

<a id="discussion"></a>

**Tutorials and discussions** · [1](docs/projects.md#discussion)

- [heuristic-learning](https://github.com/felixlark/heuristic-learning) (Report)

<a id="indexes"></a>

<a id="collections"></a>

**Reading lists** · [6](docs/projects.md#collections)

- [LV-Robotics-Lab/awesome-heuristic-learning](https://github.com/LV-Robotics-Lab/awesome-heuristic-learning) (List) · [Ryanhu2001/awesome-heuristic-learning](https://github.com/Ryanhu2001/awesome-heuristic-learning) (List) · [guozihang/awesome-heuristic-learning](https://github.com/guozihang/awesome-heuristic-learning) (List) · [lyra-one/awesome-heuristic-learning](https://github.com/lyra-one/awesome-heuristic-learning) (List)
- [awesome-hl-experiments](https://github.com/qianjinhao/awesome-hl-experiments) (List) · [Coding2Anything](https://github.com/OpenDCAI/Coding2Anything) (List)

<a id="history"></a>

### 02 · Historical Foundations

Follow [PIRL](https://proceedings.mlr.press/v80/verma18a.html) from program policies to [Act-Observe-Rewrite](https://arxiv.org/abs/2603.04466) and its between-trial controller rewrites. [Eureka](#reward) also predates the essay. We retain the original terminology.

[Evidence](docs/projects.md#history) · [Papers · 7](docs/papers.md#history) · [↑ Directory](#projects)

<a id="early-policies"></a>

**Programs as policies and skills** · [2](docs/projects.md#early-policies)

- [Code as Policies](https://github.com/google-research/google-research) ([file](https://github.com/google-research/google-research/blob/b58316bfe718ba898b4a6f332624186b17140061/code_as_policies/README.md)) · [Voyager](https://github.com/MineDojo/Voyager)

<a id="early-search"></a>

**Program search and heuristic evolution** · [5](docs/projects.md#early-search)

- [FunSearch](https://github.com/google-deepmind/funsearch) · [EoH](https://github.com/FeiLiu36/EoH) · [LitCEoH](https://github.com/nico-koltermann/LitCEoH) · [Digital Red Queen](https://github.com/SakanaAI/drq)
- [escher-loop](https://github.com/scaling-group/escher-loop)

<a id="explicit"></a>

### 03 · Explicit Heuristic Learning

Of the projects listed here, [15 also describe agent revisions](docs/loops.md#explicit). The [full HL name index](docs/hl.md) also covers projects filed under robotics, neural networks and other sections.

[Evidence](docs/projects.md#explicit) · [X · 6](docs/posts.md#explicit) · [Papers · 4](docs/papers.md#explicit) · [↑ Directory](#projects)

<a id="tools"></a>

<a id="frameworks"></a>

**Coding agents and revision tools** · [12](docs/projects.md#frameworks)

- [heuristic-learning-loop](https://github.com/zzzeal2026/heuristic-learning-loop) · [heuristic-learning-kit](https://github.com/nittygritty-zzy/heuristic-learning-kit) · [heuristic-learning-plugin](https://github.com/zgdllt/heuristic-learning-plugin) · [hl-template](https://github.com/sragnarsson/hl-template)
- [hl-framework](https://github.com/wonderful-0803/hl-framework) · [program-space](https://github.com/Beckettsapere824/program-space) · [loopback-hl](https://github.com/StefanRohringer/loopback-hl) · [mini_hl_lab](https://github.com/rrrKK318/mini_hl_lab)
- [skillmentor](https://github.com/wangleye/skillmentor) · [harness-evolver](https://github.com/timwhitez/harness-evolver) · [LBG](https://github.com/LiuChaoXD/LBG) · [Infra-Skills](https://github.com/CUHKSZzxy/Infra-Skills) (Protocol)

<a id="documents"></a>

**Vision, documents and speech** · [7](docs/projects.md#documents)

- [heuristic-learning-imagenet](https://github.com/shentonyan/heuristic-learning-imagenet) · [code-golf](https://github.com/jiangyinzuo/code-golf) · [table-extract-hl](https://github.com/Saidgurbuz/table-extract-hl) · [pdf2epub-hl](https://github.com/sragnarsson/pdf2epub-hl)
- [hl-webxtract](https://github.com/lyra-one/hl-webxtract) · [hl-agi](https://github.com/Zhuohao-Li/hl-agi) · [tiny-vad-hl](https://github.com/LIHUA919/tiny-vad-hl)

<a id="games-hl"></a>

**Games and puzzles** · [14](docs/projects.md#games-hl)

- [pong-heuristic-learning](https://github.com/zpjbtdjm/pong-heuristic-learning) · [XiangqiHL](https://github.com/Hchnr/XiangqiHL) · [ARC-HL](https://github.com/carpenter-h/ARC-HL) · [heuristic-learning-snake](https://github.com/hushicai/heuristic-learning-snake)
- [snake-arena-hl-trainer](https://github.com/Mrchen116/snake-arena-hl-trainer) · [Always_try_to_learn](https://github.com/ChesterHsieh/Always_try_to_learn) · [software_as_llm](https://github.com/Luoject/software_as_llm) · [poker-arena-starter-kit](https://github.com/devfun-org/poker-arena-starter-kit)
- [doudizhu-hl](https://github.com/chchiuleroy/doudizhu-hl) · [thirteen-poker](https://github.com/chchiuleroy/thirteen-poker) · [darkchess_npc-with-hl](https://github.com/chchiuleroy/darkchess_npc-with-hl) · [orbit-wars](https://github.com/evancbarnett/orbit-wars)
- [TetrisAiLab](https://github.com/AndyLongest/TetrisAiLab) · [xorex-fx](https://github.com/rndmcnlly/xorex-fx) (Report)

<a id="science"></a>

<a id="science-hl"></a>

**Science and optimization** · [8](docs/projects.md#science-hl)

- [fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) (Protocol) · [hl-rsi-bubble-column](https://github.com/LZF1111/hl-rsi-bubble-column) · [QM9 energy prediction](https://github.com/JGong-CatenaryGong/beating-schnet-without-neural-nets) · [Heuristic-Learning-Tabular](https://github.com/NJUAgent/Heuristic-Learning-Tabular)
- [medical-heuristic-learning](https://github.com/MPU-Li-OmicsLab/medical-heuristic-learning) · [HL-ECG](https://github.com/ZeroDevi1/HL-ECG) · [Wind power forecasting](https://github.com/chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-with-Heuristic-Learning-Sequential-Bayesian-Inference) · [AI4SMT](https://github.com/LucianoXu/AI4SMT)

<a id="applications"></a>

<a id="applications-hl"></a>

**Applications and workflows** · [9](docs/projects.md#applications-hl)

- [GrowLoop](https://github.com/AMAPVOICE/GrowLoop) (Report) · [archive-classifier](https://github.com/misdolicc/archive-classifier) · [AtmaPlot](https://github.com/s010mn/AtmaPlot) · [PlaybookMate](https://github.com/Jnnndjjsnxbhhunheng/PlaybookMate)
- [Product-to-patent HL](https://github.com/ZiAngGu1/product-to-patent-heuristic-learning) · [Fraud detection](https://github.com/geneweng/heuristic) · [hl-quant](https://github.com/toddwyl/hl-quant) · [LBG-Agent](https://github.com/Ivis4ml/LBG-Agent)
- [Hello Crystal](https://github.com/API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL)

<a id="related"></a>

### 04 · Related Methods

Check who proposes a change and whether selection can alter a program or only its constants. The final group includes narrower uses of the same words.

[Evidence](docs/projects.md#related) · [X · 1](docs/posts.md#related) · [Papers · 2](docs/papers.md#related) · [↑ Directory](#projects)

<a id="search"></a>

**Program search and agent improvement** · [3](docs/projects.md#search)

- [outer_loop](https://github.com/yzhu319/outer_loop) · [drsi-anything-programme](https://github.com/SMU-DIGA/drsi-anything-programme) (Report) · [helix](https://github.com/KE7/helix)

<a id="workflows"></a>

**Workflow, skill and rule editing** · [8](docs/projects.md#workflows)

- [jev-heuristic-adapter](https://github.com/Ki-Seki/jev-heuristic-adapter) · [Workflow-Learning-Agent-Runtime](https://github.com/MessyLab/Workflow-Learning-Agent-Runtime) · [GEPASE](https://github.com/luckyxinggo/GEPASE) · [self-improving-agent-v](https://github.com/glangzh/self-improving-agent-v)
- [paper-heuristic-system](https://github.com/JerryLi1218/paper-heuristic-system) · [hl-log-compiler](https://github.com/EpsilonHQ/hl-log-compiler) · [heuris](https://github.com/timmyyuan/heuris) · [ita](https://github.com/zcs366/ita)

<a id="comparators"></a>

**Constrained search and terminology comparisons** · [4](docs/projects.md#comparators)

- [pachislot_mali_by_hl_design](https://github.com/chchiuleroy/pachislot_mali_by_hl_design) · [Fatigue limit inference](https://github.com/chchiuleroy/Random_fatigue_limit-full_baysian_inference-data_augmentation-heuristic_learning) · [noesis](https://github.com/nightwhite/noesis) · [mimiclaw](https://github.com/memovai/mimiclaw) ([file](https://github.com/memovai/mimiclaw/blob/9d2ff9b2e3a8c8238783862770dcc1c3aba8f3d0/spiffs_data/skills/uc-heuristic/SKILL.md))

<a id="robotics"></a>

### 05 · HL × Robotics

[Robot-use agents](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html) can write a program, use a trained model or refine skills. [Compare stages](docs/TAXONOMY.md) · [Two RUA lists](docs/rua.md) · [RUA](#rua) · [Policy code](#policies) · [Skill evolution](#skills) · [Simulation](#real2sim) · [Hardware](#hardware) · [Two arms](#manipulation) · [Control](#control) · [Benchmarks](#robot-eval)

[Evidence](docs/projects.md#robotics) · [X · 44](docs/posts.md#robotics) · [Papers · 14](docs/papers.md#robotics) · [↑ Directory](#projects)

<a id="rua"></a>

**Robot-Use Agents** · [4](docs/projects.md#rua)

Also see [RUA-RSI under Real2Sim2Real](#real2sim) and [RUABench and RUA-Arena](#robot-eval).

- [X-Harness](https://github.com/google-research/x-as-policies) · [RUA-Rule (RuleRUA)](https://github.com/WeiminWu2000/RUA-Rule) · [Fast-RUA](https://github.com/roboterax/Fast-RUA) · [RoboAgentLab](https://github.com/RoboAgentLab/RoboAgentLab) ([file](https://github.com/RoboAgentLab/RoboAgentLab/blob/d221fe8b54ee032cf1b4e20d0b5f007c958039e1/packages/embodied/README.md))

<a id="policies"></a>

**Code as Policies** · [6](docs/projects.md#policies)

- [graph-as-policy](https://github.com/graph-robots/graph-as-policy) · [Jianghanxiao/PixelCodePolicy](https://github.com/Jianghanxiao/PixelCodePolicy) · [Embodied Turing Machines](https://github.com/etmcode-bit/etmcode-bit.github.io) (Report) · [JaxonZhu/PixelCodePolicy](https://github.com/JaxonZhu/PixelCodePolicy)
- [open-robot-skills](https://github.com/graph-robots/open-robot-skills) · [AL_Walker](https://github.com/AlanLiangC/AL_Walker)

<a id="skills"></a>

**Robot Skill Evolution** · [9](docs/projects.md#skills)

- [ARISE Harness](https://github.com/YolandaXZhu/ARISE-harness) · [Agentic Self-Learning](https://github.com/graph-robots/agentic-self-learning) · [AgenDexGrasp](https://github.com/ForthgoerGa/AgenDexGrasp) · [fold-by-code](https://github.com/smith-nathanh/fold-by-code)
- [TouchMem](https://github.com/FVL-Repo/TouchMem) · [push-alphabet](https://github.com/ehehee/push-alphabet) · [g1-harness](https://github.com/amar3012005/g1-harness) · [acta-agentic-control](https://github.com/my-rice/acta-agentic-control)
- [ReLink](https://github.com/ArtificialZeng/ReLink)

<a id="real2sim"></a>

**Real2Sim2Real and simulation tools** · [6](docs/projects.md#real2sim)

- [Berkeley Agentic Robotics Toolkit](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit) · [world-models-as-unit-tests](https://github.com/DongzheZheng/world-models-as-unit-tests) · [robosimstudio](https://github.com/robosimstudio/robosimstudio) · [PenRehearsal](https://github.com/ArtificialZeng/PenRehearsal)
- [co-retargeting](https://github.com/mengchongxi/co-retargeting) (Report) · [RUA-RSI](https://github.com/RUA-RSI/RUA-RSI)

<a id="hardware"></a>

**Real-World Experiments and hardware notes** · [8](docs/projects.md#hardware)

- [ENPIRE](https://github.com/NVlabs/ENPIRE) · [GraspByCode](https://github.com/yusenthebot/GraspByCode) · [aloha-fold-and-box](https://github.com/ZhongYeah1/aloha-fold-and-box) · [robotics-at-home-2x2](https://github.com/hzyjerry/robotics-at-home-2x2) (Report)
- [SO-101 sim-to-real](https://github.com/XuyangZz/xuyangZz.github.io) ([file](https://github.com/XuyangZz/xuyangZz.github.io/blob/10e0d7823ec680666616a00d71391c1ff4ccc266/essays/so101-sim-to-real.md)) (Report) · [ENPIRE-so101](https://github.com/shimamooo/ENPIRE-so101) · [elf3-heuristic-learning](https://github.com/MineSunshineone/elf3-heuristic-learning) · [codeTrack](https://github.com/Huy-Quang-Dao/codeTrack)

<a id="manipulation"></a>

**Dual-arm manipulation and the five-task challenge** · [20](docs/projects.md#manipulation)

JEPA often refers to the letters on a table. [Compare nine challenge entries](docs/CHALLENGE.md).

- [2265](https://github.com/brian-muen/2265) · [myjepa](https://github.com/HaochenZhao/myjepa) · [5kb-robot](https://github.com/ziangit/5kb-robot) · [Trinkle](https://github.com/CoreSheep/trinkle)
- [Five on CPU](https://github.com/gaoypeng/gaoypeng.github.io) ([file](https://github.com/gaoypeng/gaoypeng.github.io/blob/4ee6d1f71594b4ecb7c70d24855195ea0638d203/code-solve-jepa/policy.py)) · [intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) · [code2jepa](https://github.com/LinghaoChan/code2jepa) · [JEPA-HL](https://github.com/HHFBM/jepa-hl)
- [intact-zero-5kb](https://github.com/ZhiyaoWen999/intact-zero-5kb) · [piper-heuristics](https://github.com/LIHUA919/piper-heuristics) · [heuristic-piper](https://github.com/hrm-666/heuristic-piper) · [solved-jepa-4plus1-hl](https://github.com/PzMNo1/solved-jepa-4plus1-hl)
- [jepa-rgb](https://github.com/jiayaoqijia/jepa-rgb) · [jepa-letters](https://github.com/KenWuqianghao/jepa-letters) · [heuristic-jepa-3d](https://github.com/DrErwin/heuristic-jepa-3d) · [five-demos-mujoco](https://github.com/YasinOlin/five-demos-mujoco)
- [heuristic-learning-practice](https://github.com/yokipan77-gif/heuristic-learning-practice) · [code-solve-jepa](https://github.com/allen-yi-95/code-solve-jepa) · [evocode](https://github.com/zirui/evocode) · [airpods-499b](https://github.com/yuefengw/airpods-499b)

<a id="control"></a>

**Hands, locomotion and control** · [13](docs/projects.md#control)

- [Heuristic Air Hockey](https://github.com/study-overflow/Robotics-Final-HeuristicAirhockey) · [tiny-return](https://github.com/meiotoufa/tiny-return) · [Heuristic Hands](https://github.com/ImDipsy/heuristic-hands) · [revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning)
- [g1-heuristic-learning](https://github.com/DavidLXu/g1-heuristic-learning) · [dex-piano](https://github.com/abenoharukas/dex-piano) · [agent-humanoid-retargeter](https://github.com/skywalkertzh/agent-humanoid-retargeter) · [cbwbt_blog](https://github.com/fxxie2/cbwbt_blog)
- [zero-nn-humanoid](https://github.com/ottoctrl/zero-nn-humanoid) · [backflip-hl](https://github.com/ljding94/backflip-hl) · [mujoco-highwire](https://github.com/fangchenantek/mujoco-highwire) · [beating-driving-nns-with-1kb](https://github.com/ziangit/beating-driving-nns-with-1kb)
- [Genesis-Robot-HL-Repro](https://github.com/Mozilla2004/Genesis-Robot-HL-Repro)

<a id="robot-lists"></a>

**Robot research collections** · [3](docs/projects.md#robot-lists)

- [awesome-solved-jepa](https://github.com/Tesla-SHT/awesome-solved-jepa) (List) · [Frontier Models as Robot Policies](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies) (List) · [awesome-physical-harness](https://github.com/acensia/awesome-physical-harness) (List)

<a id="neural"></a>

### 06 · HL × Neural Networks

In [HyMeS](https://arxiv.org/abs/2608.09410) the agent edits memory code and a trained VLA executes skills. Contrast that with editing reward functions or writing neural weights directly.

[Evidence](docs/projects.md#neural) · [X · 3](docs/posts.md#neural) · [Papers · 4](docs/papers.md#neural) · [↑ Directory](#projects)

<a id="hybrid"></a>

**Hybrid Learning and learned components** · [4](docs/projects.md#hybrid)

- [agentic-data-curation](https://github.com/YolandaXZhu/agentic-data-curation) · [can-you-kick-like-ronaldo](https://github.com/gcgarychen25/can-you-kick-like-ronaldo) · [polyphony-arc-3](https://github.com/Mininglamp-AI/polyphony-arc-3) · [pico-tts-687](https://github.com/byin-cwi/pico-tts-687)

<a id="reward"></a>

**Reward Optimization** · [1](docs/projects.md#reward)

- [Eureka](https://github.com/eureka-research/Eureka)

<a id="weights"></a>

**Weight-Space Programming** · [3](docs/projects.md#weights)

Start with [WISP](https://arxiv.org/abs/2612.29333) and [Sparks of Weight-Space Programming](https://rikiyat.github.io/blog/weight-space-programming/). Project Shijing is a comparison using corpus statistics.

- [Project Shijing](https://github.com/shanec7825/project-shijing) · [WISP](https://github.com/UM-ARM-Lab/wisp) (Report) · [Sparks of Weight Space Programming](https://github.com/RikiyaT/lm_understand-logs) (Report)

<a id="community"></a>

### 07 · Community Experiments

The [digit challenge](https://x.com/MilesCranmer/status/2137236204248764563) includes many compact variants. A byte count can include fitted parameters and says little about how the solution was found. [Browse demos on X](#demos).

[Evidence](docs/projects.md#community) · [X · 53](docs/posts.md#community) · [↑ Directory](#projects)

<a id="vision"></a>

**Vision and graphics** · [10](docs/projects.md#vision)

- [few-shot-imagenet](https://github.com/dangxingyu/few-shot-imagenet) · [cat-or-elephant](https://github.com/ChannelMinusOne/cat-or-elephant) · [tiny-face-landmarks](https://github.com/XiaobenLi00/tiny-face-landmarks) · [flashface-numpy](https://github.com/SnowingFox/flashface-numpy)
- [ocr-without-neural-nets](https://github.com/YesianRohn/ocr-without-neural-nets) · [InkMatch](https://github.com/ArtificialZeng/InkMatch) · [Image generation with code](https://github.com/a-little-hoof/beating-neural-nets-in-generation) · [heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field)
- [Computational-Graphics-THU-2018](https://github.com/Trinkle23897/Computational-Graphics-THU-2018) · [MNIST under 1 KB](https://github.com/CoreSheep/MNIST-Under-1KB-Without-Neural-Nets)

<a id="language"></a>

**Language, audio and documents** · [5](docs/projects.md#language)

- [heuristic-nlp](https://github.com/SaladDay/heuristic-nlp) · [micro-langid](https://github.com/krisgale34/micro-langid) · [kws-without-neural-nets](https://github.com/swagshaw/kws-without-neural-nets) · [AlgoDig](https://github.com/nickfast2025/AlgoDig)
- [Blooduck](https://github.com/Mahdikalantari555/Blooduck) (Report)

<a id="games"></a>

**Games and challenges** · [5](docs/projects.md#games)

- [1-byte-rock-paper-scissors](https://github.com/muto404/1-byte-rock-paper-scissors) · [blind-cube-robot](https://github.com/chinaflowdev/blind-cube-robot) · [lawnsonic-poker-agent](https://github.com/Lawnsonic/lawnsonic-poker-agent) · [arenadev_poker](https://github.com/LolExile/arenadev_poker)
- [poker-bot](https://github.com/travelfromfuture/poker-bot)

<a id="other"></a>

**Science and engineering** · [1](docs/projects.md#other)

- [life.zip](https://github.com/Open-SSI/life.zip)

<a id="compact"></a>

**Compact programs and ports** · [36](docs/projects.md#compact)

<details><summary>Show all compact implementations</summary>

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

**Beyond digits** · [12](docs/projects.md#extensions)

- [CellGolf](https://github.com/paperpaper886/CellGolf) · [fashion-mnist-bytes](https://github.com/DavidGarson/fashion-mnist-bytes) · [StrokeOCR](https://github.com/Biolyene/StrokeOCR) · [chinese-digit-golf](https://github.com/stantheman0128/chinese-digit-golf)
- [kana-power-context](https://github.com/tsuyoshi-otake/kana-power-context) · [TinyAZ](https://github.com/xvhuan/TinyAZ) · [overflow618byte_shougi_ev](https://github.com/01554/overflow618byte_shougi_ev) · [micro-ml](https://github.com/samheutmaker/micro-ml)
- [anxkhn/tiny-ml](https://github.com/anxkhn/tiny-ml) · [tiny-afib](https://github.com/Galaxy-ghost/tiny-afib) · [lossy-memory](https://github.com/problemindustries/lossy-memory) · [micro-emg2pose](https://github.com/superabe/micro-emg2pose)

<a id="limited"></a>

<a id="plans"></a>

**Announced or pending work** · [5](docs/projects.md#plans)

- [speech-runtime](https://github.com/CaiZongyuan/speech-runtime) (Planned) · [jepa](https://github.com/pochenai/jepa) (Planned) · [Cognia](https://github.com/wxqdoit/Cognia) (Planned) · [proofs-without-neural-nets](https://github.com/wendinggao/proofs-without-neural-nets) (Planned)
- [VibeKernel](https://github.com/silencelamb/VibeKernel) (Planned)

<a id="demos"></a>

**X demos awaiting a repository match**

[27 groups](docs/leads.md) by topic and author. These are already included in the X count.

*Dual-arm manipulation and the five-task challenge*

- [JEPA compact policy · @cheng_zhenglin](https://x.com/cheng_zhenglin/status/2137841881212150237) · [JEPA 4287-byte demo · @dest1re](https://x.com/dest1re/status/2137850813922070931) (lead) · [Jiaxin Deng’s five tasks · @Luckystrik59211](https://x.com/Luckystrik59211/status/2137864788151808078)
- [Moving JEPA letters · @ziang_cao](https://x.com/ziang_cao/status/2137888749824639213) · [JEPA held-out trials · @ZenghaoTang](https://x.com/ZenghaoTang/status/2137949095679443322) · [Neon MuJoCo replication · @mylanyuer](https://x.com/mylanyuer/status/2138126863172247586)

*Robot programs, simulation and real hardware*

- [Peg insertion · @IanZhao0511](https://x.com/IanZhao0511/status/2138003573979971922) (lead) · [Online Heuristic Learning · @VectorWang2](https://x.com/VectorWang2/status/2138065188083339317) · [Washer demo · @MayonakaVending](https://x.com/MayonakaVending/status/2138118463508168751) (lead)

*Dexterous hands, locomotion and control*

- [Traffic light control · @MingshuoCai](https://x.com/MingshuoCai/status/2137474439961079872) · [Pen spinning replication · @junjie_fang_](https://x.com/junjie_fang_/status/2137805345745752381) · [Physical cube reorientation · @lengtx20](https://x.com/lengtx20/status/2138098344660754743)

*Vision, generation and graphics*

- [CIFAR-100 program size · @DmitryRybin1](https://x.com/DmitryRybin1/status/2136751578006909082) · [Compact face detector · @zsakib_](https://x.com/zsakib_/status/2137682189672448412) · [Voxel and point tasks · @leo_chenghui](https://x.com/leo_chenghui/status/2138029247583473830)

*Language, audio and document processing*

- [Speech Commands · @LotusDecoder](https://x.com/LotusDecoder/status/2137430681869492327)

*Science, tabular prediction and optimization*

- [Compact protein model · @yibo_02](https://x.com/yibo_02/status/2137397448003690606)

*Compact programs and derivatives*

- [MNIST 147 bytes · @SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137307196853739661) · [PyLab digit experiment · @MechovaVila](https://x.com/MechovaVila/status/2137325525714759845) · [MNIST in x86-64 · @pmarreck](https://x.com/pmarreck/status/2137345226050084890)
- [PyLab MNIST · @ajanraj25](https://x.com/ajanraj25/status/2137349217542668606) · [Seven-segment digit conversion · @tmuskal](https://x.com/tmuskal/status/2137352142776119404) · [MNIST in Jelly · @_Wolfino](https://x.com/_Wolfino/status/2137360517400588661)
- [Jelly digit predictor · @ke_vgeniy](https://x.com/ke_vgeniy/status/2137479075799208140) · [Jelly digits · @wangyenjen](https://x.com/wangyenjen/status/2137519864122359994) · [Digit compression · @MancerAI_](https://x.com/MancerAI_/status/2137703007429263416)
- [Digit encoding · @PrateekVJoshi](https://x.com/PrateekVJoshi/status/2137722802421842348)

<a id="evaluation"></a>

### 08 · Benchmarks & Evaluation

Match the inputs, the budget and the split before comparing success rates. [Seven published-data checks](docs/EVIDENCE.md) · [How to test a revision](docs/ANALYSIS.md)

[Evidence](docs/projects.md#evaluation) · [X · 6](docs/posts.md#evaluation) · [Papers · 6](docs/papers.md#evaluation) · [↑ Directory](#projects)

<a id="robot-eval"></a>

**Robot-use and embodied benchmarks** · [7](docs/projects.md#robot-eval)

- [GenesisBench](https://github.com/benchflow-ai/GenesisBench) · [RoboSWE-ADAPT](https://github.com/reinainblood/RoboSWE-ADAPT) · [embodied-first-exam](https://github.com/mll-lab-nu/embodied-first-exam) · [embodied-olympics](https://github.com/mll-lab-nu/embodied-olympics)
- [kinetic-gym](https://github.com/semioz/kinetic-gym) · [RUA-Arena](https://github.com/xwzhang221/RUA-Arena) · [RUABench](https://github.com/RLinf/RUABench)

<a id="experiment-eval"></a>

**Program, language and game evaluation** · [9](docs/projects.md#experiment-eval)

- [EvoPolicyGym](https://github.com/Linzwcs/EvoPolicyGym) · [AAArena](https://github.com/THU-CST-SAST/AAArena) · [Autonomous Optimization Arena](https://github.com/namespace-ERI/AutonomousOptimizationArena-TrackA) · [CodeModels](https://github.com/Harzva/CodeModels)
- [code-as-model-bench](https://github.com/shangliy/code-as-model-bench) · [How Far Can HL Go?](https://github.com/yks23/How-Far-Can-Heuristic-Learning-Go) (Report) · [hl-lm](https://github.com/qianlihuang/hl-lm) · [heuristic-eval](https://github.com/vastaq/heuristic-eval)
- [weight-free-adapt](https://github.com/yellowstonely/weight-free-adapt)

<a id="references"></a>

**Environments, baselines and replication tools** · [7](docs/projects.md#references)

- [EnvPool](https://github.com/sail-sg/envpool) (Baseline) · [unitree_dex5s_pen_spin](https://github.com/unitreerobotics/unitree_dex5s_pen_spin) (Baseline) · [pybot](https://github.com/huggingface/pybot) (Baseline) · [mnist-lab](https://github.com/KantoYamamoto/mnist-lab)
- [ink-mnist](https://github.com/jolle-ag/ink-mnist) · [mnist-golf-lab](https://github.com/fjqz177/mnist-golf-lab) · [mnist-byte-golf-bench](https://github.com/paperpaper886/mnist-byte-golf-bench) (List)

<a id="limits"></a>

### 09 · Limitations & Negative Results

Read the [ImageNet correction](https://x.com/learningPikachu/status/2054186951616397583), [2265 rotation follow-up](https://x.com/brianmuen/status/2138197753528254863) and [paired pen trials](docs/EVIDENCE.md#pen). Source availability and performance are separate issues.

[Evidence](docs/projects.md#limits) · [X · 29](docs/posts.md#limits) · [Papers · 1](docs/papers.md#limits) · [↑ Directory](#projects)

<a id="transfer"></a>

**Transfer, contact and sensor shifts** · [5](docs/projects.md#transfer)

- [hl-policy-audit](https://github.com/EZfan/hl-policy-audit) · [heuristic-learning-experiments](https://github.com/koriyoshi2041/heuristic-learning-experiments) · [Pen spinning robustness](https://github.com/Chrisbryan17/pen-spin-robustness-evaluation) · [Maskless](https://github.com/ZemingL/Maskless)
- [tiny-shift-mnist](https://github.com/AfonsoZhang/tiny-shift-mnist)

<a id="selection"></a>

**Overfitting, regressions and evaluation gaps** · [8](docs/projects.md#selection)

- [Image classifier analysis](https://github.com/Quriosity-agent/articles) ([file](https://github.com/Quriosity-agent/articles/blob/6f2062b034f5e7c07d6019329649f27c27f93653/2026-12-29/2026-12-29-heuristic-learning-code-as-model-en.md)) (Report) · [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) · [jacksonjp0311-gif/hl-imagenet](https://github.com/jacksonjp0311-gif/hl-imagenet) · [tiny-2048](https://github.com/neelTheCoder/tiny-2048)
- [biology-heuristic-learning](https://github.com/linnnnCTCT/biology-heuristic-learning) · [PERFIT-Bench](https://github.com/jamessfbay/PERFIT-Bench) · [HSA-Heuristic-System-Analyst](https://github.com/Sqaard/HSA-Heuristic-System-Analyst) · [mnist-48](https://github.com/immanuelstarlinger/mnist-48)

<a id="retired"></a>

**Retired methods and unavailable source material** · [3](docs/projects.md#retired)

- [RoboDojo HL (source unavailable)](docs/EVIDENCE.md#robodojo) · [gristmill-heuristics](https://github.com/Br0kenSmi1e/gristmill-heuristics) · [embodex](https://github.com/zhudongming/embodex) (Report)

<!-- projects:end -->

## Verify and contribute

[Seven evidence checks](docs/EVIDENCE.md) recount the authors’ published outcomes. We did not rerun robots or simulations. RoboDojo HL was unavailable on recheck. Its 44 historical paths remain in the [manifest](data/checks.csv). These commands validate the index and recount the 83 pinned files for the six accessible groups.

```bash
python3 scripts/build.py --check
python3 scripts/recount.py --public-only
```

[Suggest a project or correction](https://github.com/Sonder4/Awesome-Heuristic-Learning/issues/new/choose) · [Review method](docs/METHOD.md) · [Historical search log](data/queries.csv) · [Back to directory](#projects)
