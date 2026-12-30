# Awesome Heuristic Learning

[简体中文](README.zh-CN.md) · **[All projects](#projects)** · [How HL works](docs/ANALYSIS.md) · [Dual arms](#manipulation) · [Simulation and hardware](#robotics) · [Dexterity and control](#control) · [Evaluation](#evaluation) · [X demos](#demos)

In **Heuristic Learning (HL)**, a coding agent observes a program in action, diagnoses failures and revises the program. A robot can run a local controller during a grasp. Between trials, an agent can use a replay to change the localization or retry logic that caused a miss.

## Start with a project

| Research question | Open the repository |
| --- | --- |
| Where did this line of work start? | [Learning Beyond Gradients](https://github.com/Trinkle23897/learning-beyond-gradients) · [Beating Neural Nets with Code](https://github.com/Trinkle23897/beating-neural-nets) |
| What changed after a failure? | [JEPA-HL](https://github.com/HHFBM/jepa-hl) · [Lenat](https://github.com/CoreSheep/lenat) · [Heuristic Hands](https://github.com/ImDipsy/heuristic-hands) |
| How can an agent iterate in simulation? | [ARISE](https://github.com/YolandaXZhu/ARISE-harness) · [Agentic Self-Learning](https://github.com/graph-robots/agentic-self-learning) · [X-Harness](https://github.com/google-research/x-as-policies) |
| What does hardware deployment involve? | [ENPIRE](https://github.com/NVlabs/ENPIRE) · [Pixel Code Policy](https://github.com/Jianghanxiao/PixelCodePolicy) · [GraspByCode](https://github.com/yusenthebot/GraspByCode) |
| How do we test an improvement? | [EvoPolicyGym](https://github.com/Linzwcs/EvoPolicyGym) · [HL Policy Audit](https://github.com/EZfan/hl-policy-audit) · [Pen spinning robustness](https://github.com/Chrisbryan17/pen-spin-robustness-evaluation) |

[First essay](https://trinkle23897.github.io/learning-beyond-gradients/) ([X](https://x.com/Trinkle23897/status/2052596837547495549)) · [Follow-up](https://trinkle23897.github.io/beating-neural-nets/) ([X](https://x.com/Trinkle23897/status/2136741783677829219)) · [Explicit HL](docs/hl.md) · [Project notes](docs/projects.md) · [X posts](docs/posts.md) · [Demos without a repo](docs/leads.md) · [Papers](docs/papers.md) · [Contribute](CONTRIBUTING.md)

## How to read an HL result

**Separate execution from revision.** Looking again after a missed grasp is feedback control. When an agent finds a repeated wrist-camera rejection in the replay and changes the program to remember the rejected object, it changes what will happen on the next run. [JEPA-HL revision notes](https://github.com/HHFBM/jepa-hl/blob/090defc19af493f9e28f71e0b68d6b7ea2cd863d/round2/U/freeze.md)

**Compare the same starts.** On 120 paired development trials, the first selected JEPA-HL revision recovered 49 failures and lost one previous success. On the next 200 trials, the incumbent and all four candidates tied at 200/200. Source length broke the tie. [Round-by-round analysis](docs/ANALYSIS.md)

**Change the conditions.** [2265](https://github.com/brian-muen/2265) observes RGB. Its author [reported a drop](https://x.com/brianmuen/status/2138197753528254863) at wider initial rotations. [PiPER Heuristics](https://github.com/LIHUA919/piper-heuristics) reads simulator state. Check observation access before comparing scores. [Nine challenge entries](docs/CHALLENGE.md) · [Seven evidence checks](docs/EVIDENCE.md)

**30 December 2026** · [260 GitHub repositories](data/projects.csv) · [153 X posts and replies](data/posts.csv) · [26 papers](data/papers.csv)

Of these repositories, **87** explicitly present HL work, **54** are follow-ups, **109** provide related methods, controls or derivatives, and **10** are curated lists. Five entries describe planned work or pending releases. Several repositories share an experiment. [Review method](docs/METHOD.md)

<!-- projects:start -->

<a id="projects"></a>

## Project directory

Select a project name to open its GitHub repository. The counts link to reviewed versions, notes and X posts. Names shared by multiple projects include the owner.

[Original work and reference environments](#origins) · [Dual-arm manipulation and the five-task challenge](#manipulation) · [Robot programs, simulation and real hardware](#robotics) · [Dexterous hands, locomotion and control](#control) · [Benchmarks, audits and failure analysis](#evaluation) · [Vision, generation and graphics](#vision) · [Language, audio and document processing](#language) · [Games, puzzles and reasoning](#games) · [Science, tabular prediction and optimization](#science) · [Agent loops and development tools](#tools) · [Research and applied systems](#applications) · [Adjacent work on compact programs](#compact) · [Other curated collections](#indexes) · [Announcements and boundary cases](#limited) · [X demos](#demos)

<a id="origins"></a>

### Original work and reference environments

[4](docs/projects.md#origins) project notes · [4](docs/posts.md#origins) X posts · [↑ Topics](#projects)

**HL**

- [Learning Beyond Gradients](https://github.com/Trinkle23897/learning-beyond-gradients) · [Beating Neural Nets with Code](https://github.com/Trinkle23897/beating-neural-nets)

**Related work**

- [envpool](https://github.com/sail-sg/envpool) (Baseline) · [unitree_dex5s_pen_spin](https://github.com/unitreerobotics/unitree_dex5s_pen_spin) (Baseline)

<a id="manipulation"></a>

### Dual-arm manipulation and the five-task challenge

[20](docs/projects.md#manipulation) project notes · [29](docs/posts.md#manipulation) X posts · [↑ Topics](#projects)

JEPA here often means four letters on a table. [Compare the nine challenge entries](docs/CHALLENGE.md) before comparing scores.

**HL**

- [Lenat](https://github.com/CoreSheep/lenat) · [intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) · [JEPA-HL](https://github.com/HHFBM/jepa-hl) · [piper-heuristics](https://github.com/LIHUA919/piper-heuristics)
- [heuristic-piper](https://github.com/hrm-666/heuristic-piper) · [solved-jepa-4plus1-hl](https://github.com/PzMNo1/solved-jepa-4plus1-hl) · [heuristic-jepa-3d](https://github.com/DrErwin/heuristic-jepa-3d) · [heuristic-learning-practice](https://github.com/yokipan77-gif/heuristic-learning-practice)
- [evocode](https://github.com/zirui/evocode)

**Follow-ups**

- [2265](https://github.com/brian-muen/2265) · [myjepa](https://github.com/HaochenZhao/myjepa) · [5kb-robot](https://github.com/ziangit/5kb-robot) · [Five on CPU](https://github.com/gaoypeng/gaoypeng.github.io) ([file](https://github.com/gaoypeng/gaoypeng.github.io/blob/4ee6d1f71594b4ecb7c70d24855195ea0638d203/code-solve-jepa/policy.py))
- [code2jepa](https://github.com/LinghaoChan/code2jepa) · [intact-zero-5kb](https://github.com/ZhiyaoWen999/intact-zero-5kb) · [jepa-rgb](https://github.com/jiayaoqijia/jepa-rgb) · [jepa-letters](https://github.com/KenWuqianghao/jepa-letters)
- [five-demos-mujoco](https://github.com/YasinOlin/five-demos-mujoco) · [airpods-499b](https://github.com/yuefengw/airpods-499b)

**Related work**

- [code-solve-jepa](https://github.com/allen-yi-95/code-solve-jepa)

<a id="robotics"></a>

### Robot programs, simulation and real hardware

[26](docs/projects.md#robotics) project notes · [24](docs/posts.md#robotics) X posts · [↑ Topics](#projects)

**HL**

- [ENPIRE](https://github.com/NVlabs/ENPIRE) · [GraspByCode](https://github.com/yusenthebot/GraspByCode) · [RoboDojo HL](https://github.com/tonyzhu163/robodojo-hl) · [RUA-Rule](https://github.com/WeiminWu2000/RUA-Rule)
- [Heuristic Air Hockey](https://github.com/study-overflow/Robotics-Final-HeuristicAirhockey)

**Follow-ups**

- [tiny-return](https://github.com/meiotoufa/tiny-return) · [SO-101 sim-to-real](https://github.com/XuyangZz/xuyangZz.github.io) ([file](https://github.com/XuyangZz/xuyangZz.github.io/blob/10e0d7823ec680666616a00d71391c1ff4ccc266/essays/so101-sim-to-real.md)) (Report)

**Related work**

- [ARISE Harness](https://github.com/YolandaXZhu/ARISE-harness) · [agentic-data-curation](https://github.com/YolandaXZhu/agentic-data-curation) · [agentic-self-learning](https://github.com/graph-robots/agentic-self-learning) · [graph-as-policy](https://github.com/graph-robots/graph-as-policy)
- [Berkeley Agentic Robotics Toolkit](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit) · [X-Harness](https://github.com/google-research/x-as-policies) · [Jianghanxiao/PixelCodePolicy](https://github.com/Jianghanxiao/PixelCodePolicy) · [AgenDexGrasp](https://github.com/ForthgoerGa/AgenDexGrasp)
- [aloha-fold-and-box](https://github.com/ZhongYeah1/aloha-fold-and-box) · [fold-by-code](https://github.com/smith-nathanh/fold-by-code) · [world-models-as-unit-tests](https://github.com/DongzheZheng/world-models-as-unit-tests) · [TouchMem](https://github.com/FVL-Repo/TouchMem)
- [Embodied Turing Machines](https://github.com/etmcode-bit/etmcode-bit.github.io) (Report) · [robotics-at-home-2x2](https://github.com/hzyjerry/robotics-at-home-2x2) (Report) · [ENPIRE-so101](https://github.com/shimamooo/ENPIRE-so101) · [push-alphabet](https://github.com/ehehee/push-alphabet)
- [JaxonZhu/PixelCodePolicy](https://github.com/JaxonZhu/PixelCodePolicy) · [open-robot-skills](https://github.com/graph-robots/open-robot-skills) · [robosimstudio](https://github.com/robosimstudio/robosimstudio)

<a id="control"></a>

### Dexterous hands, locomotion and control

[20](docs/projects.md#control) project notes · [23](docs/posts.md#control) X posts · [↑ Topics](#projects)

**HL**

- [revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning) · [g1-heuristic-learning](https://github.com/DavidLXu/g1-heuristic-learning) · [dex-piano](https://github.com/abenoharukas/dex-piano) · [elf3-heuristic-learning](https://github.com/MineSunshineone/elf3-heuristic-learning)
- [agent-humanoid-retargeter](https://github.com/skywalkertzh/agent-humanoid-retargeter) · [cbwbt_blog](https://github.com/fxxie2/cbwbt_blog) · [zero-nn-humanoid](https://github.com/ottoctrl/zero-nn-humanoid) · [codeTrack](https://github.com/Huy-Quang-Dao/codeTrack)

**Follow-ups**

- [Heuristic Hands](https://github.com/ImDipsy/heuristic-hands) · [PenRehearsal](https://github.com/ArtificialZeng/PenRehearsal) · [backflip-hl](https://github.com/ljding94/backflip-hl) · [mujoco-highwire](https://github.com/fangchenantek/mujoco-highwire)
- [beating-driving-nns-with-1kb](https://github.com/ziangit/beating-driving-nns-with-1kb)

**Related work**

- [Genesis-Robot-HL-Repro](https://github.com/Mozilla2004/Genesis-Robot-HL-Repro) · [g1-harness](https://github.com/amar3012005/g1-harness) · [acta-agentic-control](https://github.com/my-rice/acta-agentic-control) · [ReLink](https://github.com/ArtificialZeng/ReLink)
- [can-you-kick-like-ronaldo](https://github.com/gcgarychen25/can-you-kick-like-ronaldo) · [AL_Walker](https://github.com/AlanLiangC/AL_Walker) · [co-retargeting](https://github.com/mengchongxi/co-retargeting) (Report)

<a id="evaluation"></a>

### Benchmarks, audits and failure analysis

[15](docs/projects.md#evaluation) project notes · [1](docs/posts.md#evaluation) X post · [↑ Topics](#projects)

**HL**

- [hl-policy-audit](https://github.com/EZfan/hl-policy-audit) · [heuristic-learning-experiments](https://github.com/koriyoshi2041/heuristic-learning-experiments) · [EvoPolicyGym](https://github.com/Linzwcs/EvoPolicyGym) · [AAArena](https://github.com/THU-CST-SAST/AAArena)
- [How Far Can HL Go?](https://github.com/yks23/How-Far-Can-Heuristic-Learning-Go) (Report)

**Follow-ups**

- [GenesisBench](https://github.com/benchflow-ai/GenesisBench) · [CodeModels](https://github.com/Harzva/CodeModels) · [Image classifier analysis](https://github.com/Quriosity-agent/articles) ([file](https://github.com/Quriosity-agent/articles/blob/6f2062b034f5e7c07d6019329649f27c27f93653/2026-12-29/2026-12-29-heuristic-learning-code-as-model-en.md)) (Report) · [Pen spinning robustness](https://github.com/Chrisbryan17/pen-spin-robustness-evaluation)

**Related work**

- [RoboSWE-ADAPT](https://github.com/reinainblood/RoboSWE-ADAPT) · [embodied-first-exam](https://github.com/mll-lab-nu/embodied-first-exam) · [embodied-olympics](https://github.com/mll-lab-nu/embodied-olympics) · [kinetic-gym](https://github.com/semioz/kinetic-gym)
- [Autonomous Optimization Arena](https://github.com/namespace-ERI/AutonomousOptimizationArena-TrackA) · [code-as-model-bench](https://github.com/shangliy/code-as-model-bench)

<a id="vision"></a>

### Vision, generation and graphics

[15](docs/projects.md#vision) project notes · [22](docs/posts.md#vision) X posts · [↑ Topics](#projects)

**HL**

- [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) · [heuristic-learning-imagenet](https://github.com/shentonyan/heuristic-learning-imagenet) · [flashface-numpy](https://github.com/SnowingFox/flashface-numpy) · [code-golf](https://github.com/jiangyinzuo/code-golf)

**Follow-ups**

- [jacksonjp0311-gif/hl-imagenet](https://github.com/jacksonjp0311-gif/hl-imagenet) · [few-shot-imagenet](https://github.com/dangxingyu/few-shot-imagenet) · [cat-or-elephant](https://github.com/ChannelMinusOne/cat-or-elephant) · [Maskless](https://github.com/ZemingL/Maskless)
- [tiny-face-landmarks](https://github.com/XiaobenLi00/tiny-face-landmarks) · [ocr-without-neural-nets](https://github.com/YesianRohn/ocr-without-neural-nets) · [InkMatch](https://github.com/ArtificialZeng/InkMatch) · [Image generation with code](https://github.com/a-little-hoof/beating-neural-nets-in-generation)
- [heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field) · [Computational-Graphics-THU-2018](https://github.com/Trinkle23897/Computational-Graphics-THU-2018) · [MNIST under 1 KB](https://github.com/CoreSheep/MNIST-Under-1KB-Without-Neural-Nets)

<a id="language"></a>

### Language, audio and document processing

[13](docs/projects.md#language) project notes · [9](docs/posts.md#language) X posts · [↑ Topics](#projects)

**HL**

- [table-extract-hl](https://github.com/Saidgurbuz/table-extract-hl) · [pdf2epub-hl](https://github.com/sragnarsson/pdf2epub-hl) · [hl-webxtract](https://github.com/lyra-one/hl-webxtract) · [hl-lm](https://github.com/qianlihuang/hl-lm)
- [hl-agi](https://github.com/Zhuohao-Li/hl-agi)

**Follow-ups**

- [heuristic-nlp](https://github.com/SaladDay/heuristic-nlp) · [micro-langid](https://github.com/krisgale34/micro-langid) · [kws-without-neural-nets](https://github.com/swagshaw/kws-without-neural-nets) · [AlgoDig](https://github.com/nickfast2025/AlgoDig)

**Related work**

- [tiny-vad-hl](https://github.com/LIHUA919/tiny-vad-hl) · [pybot](https://github.com/huggingface/pybot) (Baseline) · [Blooduck](https://github.com/Mahdikalantari555/Blooduck) (Report) · [project-shijing](https://github.com/shanec7825/project-shijing)

<a id="games"></a>

### Games, puzzles and reasoning

[23](docs/projects.md#games) project notes · [7](docs/posts.md#games) X posts · [↑ Topics](#projects)

**HL**

- [pong-heuristic-learning](https://github.com/zpjbtdjm/pong-heuristic-learning) · [XiangqiHL](https://github.com/Hchnr/XiangqiHL) · [ARC-HL](https://github.com/carpenter-h/ARC-HL) · [polyphony-arc-3](https://github.com/Mininglamp-AI/polyphony-arc-3)
- [heuristic-learning-snake](https://github.com/hushicai/heuristic-learning-snake) · [snake-arena-hl-trainer](https://github.com/Mrchen116/snake-arena-hl-trainer) · [Always_try_to_learn](https://github.com/ChesterHsieh/Always_try_to_learn) · [software_as_llm](https://github.com/Luoject/software_as_llm)
- [poker-arena-starter-kit](https://github.com/devfun-org/poker-arena-starter-kit) · [doudizhu-hl](https://github.com/chchiuleroy/doudizhu-hl) · [thirteen-poker](https://github.com/chchiuleroy/thirteen-poker) · [darkchess_npc-with-hl](https://github.com/chchiuleroy/darkchess_npc-with-hl)
- [TetrisAiLab](https://github.com/AndyLongest/TetrisAiLab)

**Follow-ups**

- [tiny-2048](https://github.com/neelTheCoder/tiny-2048) · [1-byte-rock-paper-scissors](https://github.com/muto404/1-byte-rock-paper-scissors) · [xorex-fx](https://github.com/rndmcnlly/xorex-fx) (Report)

**Related work**

- [pachislot_mali_by_hl_design](https://github.com/chchiuleroy/pachislot_mali_by_hl_design) · [orbit-wars](https://github.com/evancbarnett/orbit-wars) · [blind-cube-robot](https://github.com/chinaflowdev/blind-cube-robot) · [drq](https://github.com/SakanaAI/drq)
- [lawnsonic-poker-agent](https://github.com/Lawnsonic/lawnsonic-poker-agent) · [arenadev_poker](https://github.com/LolExile/arenadev_poker) · [poker-bot](https://github.com/travelfromfuture/poker-bot)

<a id="science"></a>

### Science, tabular prediction and optimization

[12](docs/projects.md#science) project notes · [8](docs/posts.md#science) X posts · [↑ Topics](#projects)

**HL**

- [fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) (Protocol) · [hl-rsi-bubble-column](https://github.com/LZF1111/hl-rsi-bubble-column) · [QM9 energy prediction](https://github.com/JGong-CatenaryGong/beating-schnet-without-neural-nets) · [Heuristic-Learning-Tabular](https://github.com/NJUAgent/Heuristic-Learning-Tabular)
- [biology-heuristic-learning](https://github.com/linnnnCTCT/biology-heuristic-learning) · [medical-heuristic-learning](https://github.com/MPU-Li-OmicsLab/medical-heuristic-learning) · [HL-ECG](https://github.com/ZeroDevi1/HL-ECG) · [Wind power forecasting](https://github.com/chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-with-Heuristic-Learning-Sequential-Bayesian-Inference)
- [AI4SMT](https://github.com/LucianoXu/AI4SMT)

**Follow-ups**

- [life.zip](https://github.com/Open-SSI/life.zip) · [Fatigue limit inference](https://github.com/chchiuleroy/Random_fatigue_limit-full_baysian_inference-data_augmentation-heuristic_learning)

**Related work**

- [LitCEoH](https://github.com/nico-koltermann/LitCEoH)

<a id="tools"></a>

### Agent loops and development tools

[24](docs/projects.md#tools) project notes · [1](docs/posts.md#tools) X post · [↑ Topics](#projects)

**HL**

- [heuristic-learning-loop](https://github.com/zzzeal2026/heuristic-learning-loop) · [heuristic-learning-kit](https://github.com/nittygritty-zzy/heuristic-learning-kit) · [heuristic-learning-plugin](https://github.com/zgdllt/heuristic-learning-plugin) · [hl-template](https://github.com/sragnarsson/hl-template)
- [hl-framework](https://github.com/wonderful-0803/hl-framework) · [program-space](https://github.com/Beckettsapere824/program-space) · [loopback-hl](https://github.com/StefanRohringer/loopback-hl) · [mini_hl_lab](https://github.com/rrrKK318/mini_hl_lab)
- [heuristic-learning](https://github.com/felixlark/heuristic-learning) (Report) · [skillmentor](https://github.com/wangleye/skillmentor) · [harness-evolver](https://github.com/timwhitez/harness-evolver) · [LBG](https://github.com/LiuChaoXD/LBG)
- [weight-free-adapt](https://github.com/yellowstonely/weight-free-adapt) · [Infra-Skills](https://github.com/CUHKSZzxy/Infra-Skills) (Protocol)

**Follow-ups**

- [outer_loop](https://github.com/yzhu319/outer_loop) · [drsi-anything-programme](https://github.com/SMU-DIGA/drsi-anything-programme) (Report) · [heuristic-eval](https://github.com/vastaq/heuristic-eval) · [jev-heuristic-adapter](https://github.com/Ki-Seki/jev-heuristic-adapter)
- [Workflow-Learning-Agent-Runtime](https://github.com/MessyLab/Workflow-Learning-Agent-Runtime) · [GEPASE](https://github.com/luckyxinggo/GEPASE) · [self-improving-agent-v](https://github.com/glangzh/self-improving-agent-v)

**Related work**

- [escher-loop](https://github.com/scaling-group/escher-loop) · [noesis](https://github.com/nightwhite/noesis) · [helix](https://github.com/KE7/helix)

<a id="applications"></a>

### Research and applied systems

[17](docs/projects.md#applications) project notes · [↑ Topics](#projects)

**HL**

- [GrowLoop](https://github.com/AMAPVOICE/GrowLoop) (Report) · [PERFIT-Bench](https://github.com/jamessfbay/PERFIT-Bench) · [archive-classifier](https://github.com/misdolicc/archive-classifier) · [AtmaPlot](https://github.com/s010mn/AtmaPlot)
- [Product-to-patent HL](https://github.com/ZiAngGu1/product-to-patent-heuristic-learning) · [Fraud detection](https://github.com/geneweng/heuristic) · [hl-quant](https://github.com/toddwyl/hl-quant) · [LBG-Agent](https://github.com/Ivis4ml/LBG-Agent)
- [Hello Crystal](https://github.com/API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL) · [HSA-Heuristic-System-Analyst](https://github.com/Sqaard/HSA-Heuristic-System-Analyst)

**Follow-ups**

- [paper-heuristic-system](https://github.com/JerryLi1218/paper-heuristic-system) · [gristmill-heuristics](https://github.com/Br0kenSmi1e/gristmill-heuristics) · [heuris](https://github.com/timmyyuan/heuris) · [ita](https://github.com/zcs366/ita)

**Related work**

- [hl-log-compiler](https://github.com/EpsilonHQ/hl-log-compiler) · [PlaybookMate](https://github.com/Jnnndjjsnxbhhunheng/PlaybookMate) · [mimiclaw](https://github.com/memovai/mimiclaw) ([file](https://github.com/memovai/mimiclaw/blob/9d2ff9b2e3a8c8238783862770dcc1c3aba8f3d0/spiffs_data/skills/uc-heuristic/SKILL.md))

<a id="compact"></a>

### Adjacent work on compact programs

[54](docs/projects.md#compact) project notes · [23](docs/posts.md#compact) X posts · [↑ Topics](#projects)

Ports and short programs follow the [digit challenge](https://x.com/MilesCranmer/status/2137236204248764563). Size alone tells us little about the search process.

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

### Other curated collections

[10](docs/projects.md#indexes) project notes · [↑ Topics](#projects)

- [awesome-hl-experiments](https://github.com/qianjinhao/awesome-hl-experiments) · [awesome-physical-harness](https://github.com/acensia/awesome-physical-harness) · [awesome-solved-jepa](https://github.com/Tesla-SHT/awesome-solved-jepa) · [Coding2Anything](https://github.com/OpenDCAI/Coding2Anything)
- [Frontier Models as Robot Policies](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies) · [guozihang/awesome-heuristic-learning](https://github.com/guozihang/awesome-heuristic-learning) · [LV-Robotics-Lab/awesome-heuristic-learning](https://github.com/LV-Robotics-Lab/awesome-heuristic-learning) · [lyra-one/awesome-heuristic-learning](https://github.com/lyra-one/awesome-heuristic-learning)
- [mnist-byte-golf-bench](https://github.com/paperpaper886/mnist-byte-golf-bench) · [Ryanhu2001/awesome-heuristic-learning](https://github.com/Ryanhu2001/awesome-heuristic-learning)

<a id="limited"></a>

### Announcements and boundary cases

[7](docs/projects.md#limited) project notes · [2](docs/posts.md#limited) X posts · [↑ Topics](#projects)

Some projects have only a plan, an old workflow or a paper site. Check the release status before relying on code.

**HL**

- [jepa](https://github.com/pochenai/jepa) (Planned) · [Cognia](https://github.com/wxqdoit/Cognia) (Planned) · [proofs-without-neural-nets](https://github.com/wendinggao/proofs-without-neural-nets) (Planned)

**Follow-ups**

- [VibeKernel](https://github.com/silencelamb/VibeKernel) (Planned) · [embodex](https://github.com/zhudongming/embodex) (Report)

**Related work**

- [speech-runtime](https://github.com/CaiZongyuan/speech-runtime) (Planned) · [WISP](https://github.com/UM-ARM-Lab/wisp) (Report)

<a id="demos"></a>

### Demos on X

These [27 groups](docs/leads.md) have no confirmed author repository. Links go to the original X posts.

**Dual-arm manipulation and the five-task challenge**

- [JEPA compact policy · @cheng_zhenglin](https://x.com/cheng_zhenglin/status/2137841881212150237) · [JEPA 4287-byte demo · @dest1re](https://x.com/dest1re/status/2137850813922070931) (lead) · [Jiaxin Deng’s five tasks · @Luckystrik59211](https://x.com/Luckystrik59211/status/2137864788151808078)
- [Moving JEPA letters · @ziang_cao](https://x.com/ziang_cao/status/2137888749824639213) · [JEPA held-out trials · @ZenghaoTang](https://x.com/ZenghaoTang/status/2137949095679443322) · [Neon MuJoCo replication · @mylanyuer](https://x.com/mylanyuer/status/2138126863172247586)

**Robot programs, simulation and real hardware**

- [Peg insertion · @IanZhao0511](https://x.com/IanZhao0511/status/2138003573979971922) (lead) · [Online Heuristic Learning · @VectorWang2](https://x.com/VectorWang2/status/2138065188083339317) · [Washer demo · @MayonakaVending](https://x.com/MayonakaVending/status/2138118463508168751) (lead)

**Dexterous hands, locomotion and control**

- [Traffic light control · @MingshuoCai](https://x.com/MingshuoCai/status/2137474439961079872) · [Pen spinning replication · @junjie_fang_](https://x.com/junjie_fang_/status/2137805345745752381) · [Physical cube reorientation · @lengtx20](https://x.com/lengtx20/status/2138098344660754743)

**Vision, generation and graphics**

- [CIFAR-100 program size · @DmitryRybin1](https://x.com/DmitryRybin1/status/2136751578006909082) · [Compact face detector · @zsakib_](https://x.com/zsakib_/status/2137682189672448412) · [Voxel and point tasks · @leo_chenghui](https://x.com/leo_chenghui/status/2138029247583473830)

**Language, audio and document processing**

- [Speech Commands · @LotusDecoder](https://x.com/LotusDecoder/status/2137430681869492327)

**Science, tabular prediction and optimization**

- [Compact protein model · @yibo_02](https://x.com/yibo_02/status/2137397448003690606)

**Adjacent work on compact programs**

- [MNIST 147 bytes · @SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137307196853739661) · [PyLab digit experiment · @MechovaVila](https://x.com/MechovaVila/status/2137325525714759845) · [MNIST in x86-64 · @pmarreck](https://x.com/pmarreck/status/2137345226050084890)
- [PyLab MNIST · @ajanraj25](https://x.com/ajanraj25/status/2137349217542668606) · [Seven-segment digit conversion · @tmuskal](https://x.com/tmuskal/status/2137352142776119404) · [MNIST in Jelly · @_Wolfino](https://x.com/_Wolfino/status/2137360517400588661)
- [Jelly digit predictor · @ke_vgeniy](https://x.com/ke_vgeniy/status/2137479075799208140) · [Jelly digits · @wangyenjen](https://x.com/wangyenjen/status/2137519864122359994) · [Digit compression · @MancerAI_](https://x.com/MancerAI_/status/2137703007429263416)
- [Digit encoding · @PrateekVJoshi](https://x.com/PrateekVJoshi/status/2137722802421842348)

<!-- projects:end -->

## Check the data

[Seven recounts](docs/EVIDENCE.md) cover published experiment records. These checks do not rerun robot simulations or validate the authors’ broader claims. The [X index](docs/posts.md) includes releases, replies, critiques and corrections. A post without a confirmed repository keeps its original link.

```bash
python3 scripts/build.py --check
python3 scripts/recount.py
```

The first command checks the local index and compares README links with the project list. The second downloads [127 pinned data files](data/checks.csv) from public GitHub repositories, checks their hashes and recalculates the reported counts. No external project code runs.

[Suggest a missing project or correction](https://github.com/Sonder4/Awesome-Heuristic-Learning/issues/new/choose) · [Review criteria](docs/METHOD.md) · [Search queries](data/queries.csv)
