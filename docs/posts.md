# X posts and replies

[Home](../README.md) · [中文](posts.zh-CN.md) · [GitHub index](projects.md) · [X](posts.md) · [Papers](papers.md) · [Review method](METHOD.md)

153 distinct status IDs from 70 accounts. The author links open the original posts. Dates use UTC. Entries are summarized, not quoted.

A repository may be a comparison, a project page or a code release. A blank association means no specific repository was confirmed or applicable. The same project can have several posts. A lead needs further evidence.

The links were checked against X’s public oEmbed service. Display and login requirements can change. One post can discuss several artifacts. The association points to the main one.

[Browse demos awaiting a repository match](leads.md)

[Original work and reference environments (4)](#origins) · [Dual-arm manipulation and the five-task challenge (29)](#manipulation) · [Robot programs, simulation and real hardware (24)](#robotics) · [Dexterous hands, locomotion and control (23)](#control) · [Benchmarks, audits and failure analysis (1)](#evaluation) · [Vision, generation and graphics (22)](#vision) · [Language, audio and document processing (9)](#language) · [Games, puzzles and reasoning (7)](#games) · [Science, tabular prediction and optimization (8)](#science) · [Agent loops and development tools (1)](#tools) · [Adjacent work on compact programs (23)](#compact) · [Announcements and boundary cases (2)](#limited)

<a id="origins"></a>

## Original work and reference environments

| UTC | Original | Role | Project and evidence | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-26 | [@Trinkle23897](https://x.com/Trinkle23897/status/2136741783677829219) | Release | **Beating Neural Nets with Code** · Weng compares code-based classification and a generated Go engine against learned or model-only baselines. | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-05-08 | [@Trinkle23897](https://x.com/Trinkle23897/status/2052596837547495549) | Release | **Learning Beyond Gradients** · Weng introduces the feedback loop using Breakout and MuJoCo examples. | [Trinkle23897/learning-beyond-gradients](https://github.com/Trinkle23897/learning-beyond-gradients) |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2138031368449986759) | Context | **Online updates** · Weng speculates about the cost of online edits for rare failures. This is a hypothesis. | — |
| 2026-12-27 | [@unixpickle](https://x.com/unixpickle/status/2137033105533739253) | Critique | **Search versus discovery** · A critique asks how much of the reported improvement comes from tuning established methods. | — |

<a id="manipulation"></a>

## Dual-arm manipulation and the five-task challenge

| UTC | Original | Role | Project and evidence | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-29 | [@jiufeng0924](https://x.com/jiufeng0924/status/2137948968050975193) | Release | **Code to JEPA without NN** · Seven tasks are shown across a thread. Check which trials contribute to the aggregate before comparing. | [CoreSheep/code-to-jepa-without-nn](https://github.com/CoreSheep/code-to-jepa-without-nn) |
| 2026-12-29 | [@jiufeng0924](https://x.com/jiufeng0924/status/2137950356445556751) | Source | **Task logs** · Links the repository and recorded evaluations for the seven-task suite. | [CoreSheep/code-to-jepa-without-nn](https://github.com/CoreSheep/code-to-jepa-without-nn) |
| 2026-12-29 | [@zhao_vector](https://x.com/zhao_vector/status/2137904726234841173) | Release | **myjepa** · Zhao evaluates a compact RGB policy in a custom randomized physics environment. | [HaochenZhao/myjepa](https://github.com/HaochenZhao/myjepa) |
| 2026-12-29 | [@Evan_THU](https://x.com/Evan_THU/status/2137812814526099468) | Source | **code2jepa** · Chen links a generated Python solution to the five-task challenge. | [LinghaoChan/code2jepa](https://github.com/LinghaoChan/code2jepa) |
| 2026-12-29 | [@WWWWzy3](https://x.com/WWWWzy3/status/2137816504498590143) | Release | **Five tasks in MuJoCo** · Earlier version of four manipulation tasks plus a disturbance scenario. | [ZhiyaoWen999/intact-zero-5kb](https://github.com/ZhiyaoWen999/intact-zero-5kb) |
| 2026-12-29 | [@WWWWzy3](https://x.com/WWWWzy3/status/2137923732312338530) | Results | **Intact Zero 5KB** · Ablations separate the effects of pick-side choice and retraction on rearranging letters without yaw variation. | [ZhiyaoWen999/intact-zero-5kb](https://github.com/ZhiyaoWen999/intact-zero-5kb) |
| 2026-12-30 | [@WWWWzy3](https://x.com/WWWWzy3/status/2138188138774458509) | Caveat | **JEPA without yaw** · The author reports 378 successes over 384 letter arrangements while explicitly excluding added yaw. | [ZhiyaoWen999/intact-zero-5kb](https://github.com/ZhiyaoWen999/intact-zero-5kb) |
| 2026-12-29 | [@brianmuen](https://x.com/brianmuen/status/2137909978983747622) | Release | **2265** · A dual-arm simulation uses camera images alone without a task identifier. | [brian-muen/2265](https://github.com/brian-muen/2265) |
| 2026-12-29 | [@brianmuen](https://x.com/brianmuen/status/2137909981793927238) | Source | **2265 source** · Author links the single-file controller. | [brian-muen/2265](https://github.com/brian-muen/2265) |
| 2026-12-29 | [@brianmuen](https://x.com/brianmuen/status/2137909983962341675) | Results | **2265 evaluation** · The author clarifies that the dual PiPER trials ran in MuJoCo and supplies held-out results. | [brian-muen/2265](https://github.com/brian-muen/2265) |
| 2026-12-30 | [@brianmuen](https://x.com/brianmuen/status/2138197753528254863) | Caveat | **2265 generalization** · The author finds degraded performance after widening the initial object orientation range from 37 to 60 degrees in either direction. | [brian-muen/2265](https://github.com/brian-muen/2265) |
| 2026-12-29 | [@JiarenCai](https://x.com/JiarenCai/status/2137975218140479567) | Release | **Intact Zero HL** · Cai demonstrates five tasks in MuJoCo. The main release uses simulated object states. | [copula-lab/intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) |
| 2026-12-29 | [@GaoYipeng](https://x.com/GaoYipeng/status/2137851072702255502) | Release | **Code Solve JEPA** · An early report on five tasks. The linked project page now describes a different source size. | [gaoypeng/gaoypeng.github.io](https://github.com/gaoypeng/gaoypeng.github.io) |
| 2026-12-29 | [@GaoYipeng](https://x.com/GaoYipeng/status/2137851074891616600) | Source | **Code Solve JEPA project page** · The author links the project site containing the policy source and evaluation details. | [gaoypeng/gaoypeng.github.io](https://github.com/gaoypeng/gaoypeng.github.io) |
| 2026-12-29 | [@lonietzzz](https://x.com/lonietzzz/status/2137836300619370619) | Release | **5kb-robot** · One camera supplies observations for five tasks with a 4,948-byte controller. | [ziangit/5kb-robot](https://github.com/ziangit/5kb-robot) |
| 2026-12-29 | [@lonietzzz](https://x.com/lonietzzz/status/2137836419649585368) | Source | **5kb-robot evaluation** · The release includes seeds and evaluation results alongside the policy. | [ziangit/5kb-robot](https://github.com/ziangit/5kb-robot) |
| 2026-12-29 | [@cheng_zhenglin](https://x.com/cheng_zhenglin/status/2137841881212150237) | Demo | **JEPA compact policy** · Cheng reports five simulated tasks in 999 bytes and a separate distribution-shift check. | — |
| 2026-12-29 | [@cheng_zhenglin](https://x.com/cheng_zhenglin/status/2137875146916655169) | Caveat | **Cheng release status** · Cheng says the program was shared. This reply gives no repository URL or full evaluator. | — |
| 2026-12-29 | [@dest1re](https://x.com/dest1re/status/2137850813922070931) | Lead | **JEPA 4287-byte demo** · A short clip is followed by a size claim. No breakdown of trials is given. | — |
| 2026-12-29 | [@dest1re](https://x.com/dest1re/status/2137851278718022025) | Lead | **JEPA size clarification** · A short reply gives the claimed size, without test conditions. | — |
| 2026-12-29 | [@Luckystrik59211](https://x.com/Luckystrik59211/status/2137864788151808078) | Demo | **Jiaxin Deng’s five tasks** · Reports a simplified custom MuJoCo setup and gives its limits. | — |
| 2026-12-30 | [@mylanyuer](https://x.com/mylanyuer/status/2138126863172247586) | Demo | **Neon MuJoCo replication** · A five-task Python controller reportedly passed 993 of 1,000 trials on fresh seeds. | — |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137792253796175998) | Challenge | **Solved JEPA challenge** · Weng challenges others to solve five control tasks under a shared code budget. | — |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137818220208046514) | Context | **Solved JEPA evaluation** · Weng recommends randomizing starts and holding out seeds to detect policy overfitting. | — |
| 2026-12-30 | [@Trinkle23897](https://x.com/Trinkle23897/status/2138156935421755597) | Roundup | **Solved JEPA roundup** · Weng collects six submissions. His own evaluation uses a reconstructed environment. | — |
| 2026-12-30 | [@Trinkle23897](https://x.com/Trinkle23897/status/2138187184964256041) | Roundup | **Solved JEPA addendum** · Three more submissions join the roundup. The original task setups differ. | — |
| 2026-12-30 | [@wtinchn773733](https://x.com/wtinchn773733/status/2138194206976008343) | Critique | **JEPA replication critique** · A reader questions color thresholds, fixed calibration and compression in several challenge submissions. | — |
| 2026-12-29 | [@ZenghaoTang](https://x.com/ZenghaoTang/status/2137949095679443322) | Results | **JEPA held-out trials** · Tang reports two failures across a thousand held-out runs for a 4,868-byte policy. | — |
| 2026-12-29 | [@ziang_cao](https://x.com/ziang_cao/status/2137888749824639213) | Demo | **Moving JEPA letters** · Moving letter targets on rotating platforms probe the static-scene assumption. | — |

<a id="robotics"></a>

## Robot programs, simulation and real hardware

| UTC | Original | Role | Project and evidence | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-30 | [@YolandaXZhu](https://x.com/YolandaXZhu/status/2138079676275044521) | Source | **Berkeley Agentic Robotics Toolkit** · Zhu links the lab’s toolkit for extending code policies to physical robots. | [BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit) |
| 2026-12-26 | [@jiang_hanxiao](https://x.com/jiang_hanxiao/status/2136866111350038908) | Context | **Pixel Code Policy** · The author connects dual-arm, drone and hand experiments with writing policies as code. | [Jianghanxiao/PixelCodePolicy](https://github.com/Jianghanxiao/PixelCodePolicy) |
| 2026-12-26 | [@jiang_hanxiao](https://x.com/jiang_hanxiao/status/2136867099578687493) | Release | **Pixel Code Policy** · The author links physical manipulation, racing drones and dexterous hands to pixel-driven code policies. | [Jianghanxiao/PixelCodePolicy](https://github.com/Jianghanxiao/PixelCodePolicy) |
| 2026-12-29 | [@sharpricha65871](https://x.com/sharpricha65871/status/2137955092813005272) | Demo | **SO-101 bar transfer** · The 30 round trips concerned a bar between two slots. Ring stacking was a different test. | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-29 | [@sharpricha65871](https://x.com/sharpricha65871/status/2137955659266261056) | Results | **SO-101 ring stacking** · The separate two-ring task completed 31 of 36 rounds. The author also identifies a learned classifier. | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-29 | [@sharpricha65871](https://x.com/sharpricha65871/status/2137955909754331355) | Method | **SO-101 bar transfer** · Clarifies that the 30 round trips concerned a thin bar moving between slots. | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-29 | [@sharpricha65871](https://x.com/sharpricha65871/status/2138000745651904853) | Caveat | **SO-101 availability** · The author announces plans to share code. The linked GitHub entry hosts the write-up. | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-29 | [@sharpricha65871](https://x.com/sharpricha65871/status/2138002080921161980) | Caveat | **SO-101 perception and tuning** · The author clarifies that the classifier used labeled wrist-camera recordings and that the arm needed substantial tuning. | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-30 | [@sharpricha65871](https://x.com/sharpricha65871/status/2138196092932284611) | Source | **SO-101 calibration** · The project write-up details friction, base motion and camera alignment errors incorporated into MuJoCo. | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-30 | [@sharpricha65871](https://x.com/sharpricha65871/status/2138196527969607954) | Method | **Human input on SO-101** · The experimenter describes human measurements and corrections during agent-driven iteration. | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-30 | [@sharpricha65871](https://x.com/sharpricha65871/status/2138202965991473604) | Results | **SO-101 simulation regression** · A simulated tipping-base test compares gentler motion with the original ring placement trajectory. | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-30 | [@YolandaXZhu](https://x.com/YolandaXZhu/status/2138079670637940921) | Release | **ARISE** · Zhu presents experiments using coding agents to solve robot tasks. | [YolandaXZhu/ARISE-harness](https://github.com/YolandaXZhu/ARISE-harness) |
| 2026-12-30 | [@YolandaXZhu](https://x.com/YolandaXZhu/status/2138079672307212475) | Method | **ARISE refinement loop** · The author describes execution, failure analysis and iterative rewriting of Python policies. | [YolandaXZhu/ARISE-harness](https://github.com/YolandaXZhu/ARISE-harness) |
| 2026-12-30 | [@YolandaXZhu](https://x.com/YolandaXZhu/status/2138079673976508763) | Release | **Agentic Data Curation** · Code-generated demonstrations supply training data for neural policies. | [YolandaXZhu/agentic-data-curation](https://github.com/YolandaXZhu/agentic-data-curation) |
| 2026-12-30 | [@kairuicarry](https://x.com/kairuicarry/status/2138119916725363059) | Release | **Code-Only-as-Policy** · The author links Code-Only-as-Policy to HL and describes a transfer demo. The GitHub link is the paper site. | [etmcode-bit/etmcode-bit.github.io](https://github.com/etmcode-bit/etmcode-bit.github.io) |
| 2026-12-29 | [@_herobotics_](https://x.com/_herobotics_/status/2138000799385137497) | Context | **Robotics at Home** · A reply links a home robotics project and discusses implementing its control stack with heuristics. | [hzyjerry/robotics-at-home-2x2](https://github.com/hzyjerry/robotics-at-home-2x2) |
| 2026-12-29 | [@meiotoufa](https://x.com/meiotoufa/status/2137896805451100438) | Release | **Robot table tennis** · Applies small fitted predictors and a planner to a simulated return task. | [meiotoufa/tiny-return](https://github.com/meiotoufa/tiny-return) |
| 2026-12-29 | [@meiotoufa](https://x.com/meiotoufa/status/2137896810425532590) | Caveat | **Table tennis split** · The 935 trials reuse 187 shots. An earlier split exposed some test shots, so these results are not blind. | [meiotoufa/tiny-return](https://github.com/meiotoufa/tiny-return) |
| 2026-12-29 | [@meiotoufa](https://x.com/meiotoufa/status/2137907390301503522) | Source | **Table tennis evidence** · Links the robot model, controller and individual attempts. | [meiotoufa/tiny-return](https://github.com/meiotoufa/tiny-return) |
| 2026-11-25 | [@YusenTheBot](https://x.com/YusenTheBot/status/2125513194894750028) | Release | **GraspByCode** · A robot grasp experiment linked from the public NERO repository. | [yusenthebot/GraspByCode](https://github.com/yusenthebot/GraspByCode) |
| 2026-12-29 | [@IanZhao0511](https://x.com/IanZhao0511/status/2138003573979971922) | Lead | **Peg insertion** · A reply describes a simulated small-clearance test without a public protocol or trial count. | — |
| 2026-12-30 | [@MayonakaVending](https://x.com/MayonakaVending/status/2138118463508168751) | Lead | **Washer demo** · A related physical demo handles a small thin washer. The reply does not establish how the controller was generated. | — |
| 2026-12-30 | [@VectorWang2](https://x.com/VectorWang2/status/2138065188083339317) | Demo | **Online Heuristic Learning** · A single physical run shows an agent retrieving a lemon from a locked cabinet and recovering from failures. | — |
| 2026-12-30 | [@VectorWang2](https://x.com/VectorWang2/status/2138067827688910994) | Caveat | **Online Heuristic Learning latency** · Wang flags the roughly half-hour runtime as a limitation of the physical demonstration. | — |

<a id="control"></a>

## Dexterous hands, locomotion and control

| UTC | Original | Role | Project and evidence | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-29 | [@jiufeng0924](https://x.com/jiufeng0924/status/2137950119354134598) | Demo | **Pen spinning demo** · A dedicated clip shows the pen-spinning portion of the broader simulated suite. | [CoreSheep/code-to-jepa-without-nn](https://github.com/CoreSheep/code-to-jepa-without-nn) |
| 2026-12-29 | [@davidxulixin](https://x.com/davidxulixin/status/2138002034632856012) | Release | **G1 locomotion** · Presents a simulated G1 controller that responds to changing commands. | [DavidLXu/g1-heuristic-learning](https://github.com/DavidLXu/g1-heuristic-learning) |
| 2026-12-29 | [@davidxulixin](https://x.com/davidxulixin/status/2138003846274392297) | Source | **G1 source** · Links an interactive browser demonstration and the G1 controller. | [DavidLXu/g1-heuristic-learning](https://github.com/DavidLXu/g1-heuristic-learning) |
| 2026-12-28 | [@CmlCodes](https://x.com/CmlCodes/status/2137641353094082644) | Results | **Revo3 sensitivity** · A third party mutates one encoded thumb weight. Two short trials show a large difference in rotation. | [DavidLXu/revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning) |
| 2026-12-27 | [@davidxulixin](https://x.com/davidxulixin/status/2137312305897746728) | Release | **Revo3 rotation** · Xu presents an in-hand rotation controller encoded in 103 bytes. | [DavidLXu/revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning) |
| 2026-12-27 | [@davidxulixin](https://x.com/davidxulixin/status/2137320362614620582) | Source | **Revo3 source** · Author links the Revo3 sphere controller. | [DavidLXu/revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning) |
| 2026-12-29 | [@DipsyXavier](https://x.com/DipsyXavier/status/2137858501645148417) | Release | **Wuji Hand** · Introduces ball rotation and dice flipping with short MuJoCo controllers. | [ImDipsy/heuristic-hands](https://github.com/ImDipsy/heuristic-hands) |
| 2026-12-29 | [@DipsyXavier](https://x.com/DipsyXavier/status/2137859232645157054) | Results | **Wuji finger feedback** · Shows the same initial state with and without little-finger feedback. The full trial file is separate. | [ImDipsy/heuristic-hands](https://github.com/ImDipsy/heuristic-hands) |
| 2026-12-29 | [@DipsyXavier](https://x.com/DipsyXavier/status/2137865892407246914) | Source | **Wuji dice timing** · A second controller schedules pauses between dice flips. Source linked. | [ImDipsy/heuristic-hands](https://github.com/ImDipsy/heuristic-hands) |
| 2026-12-29 | [@LambdaDeltaAlph](https://x.com/LambdaDeltaAlph/status/2137801826598842534) | Critique | **Pen transfer** · A reader questions the robustness of a periodic controller to real contact changes. | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137789994047852852) | Release | **Dex5s pen spinning** · Weng embeds a compact simulated controller with encoded parameters and links reproduction code in a reply. | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137790806480290032) | Source | **Dex5s reproduction** · Weng points to the Unitree reproduction directory. | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137797626754109469) | Context | **Pen development** · The author describes assumptions on demonstrations and external rewards in the pen experiment. | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137798350317752382) | Caveat | **Pen thickness** · Weng distinguishes transfer to a thicker simulated pen from retuning for it. | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-29 | [@chongximeng](https://x.com/chongximeng/status/2137793887901225202) | Context | **Co-retargeting** · Meng relates an earlier robot retargeting project to agent-driven heuristic search. | [mengchongxi/co-retargeting](https://github.com/mengchongxi/co-retargeting) |
| 2026-12-28 | [@UnitreeRobotics](https://x.com/UnitreeRobotics/status/2137506962111955271) | Baseline | **Unitree Dex5-S baseline** · Unitree releases the pen-spinning task used in Weng’s subsequent controller experiment. | [unitreerobotics/unitree_dex5s_pen_spin](https://github.com/unitreerobotics/unitree_dex5s_pen_spin) |
| 2026-12-29 | [@junjie_fang_](https://x.com/junjie_fang_/status/2137805345745752381) | Demo | **Pen spinning replication** · Fang reports reproducing the trajectory-based simulation with a short prompt. | — |
| 2026-12-30 | [@lengtx20](https://x.com/lengtx20/status/2138098344660754743) | Demo | **Physical cube reorientation** · The team reports target-conditioned real-world cube rotation and discusses perturbations and deployment size. | — |
| 2026-12-30 | [@lengtx20](https://x.com/lengtx20/status/2138098347760115882) | Method | **Cube controller size** · The authors attribute much of their 14 MB controller to lookup tables and compare it with PPO. | — |
| 2026-12-30 | [@lengtx20](https://x.com/lengtx20/status/2138098349299384686) | Caveat | **Cube controller limitations** · The authors discuss memorization when converting high-dimensional search results into rules. | — |
| 2026-12-28 | [@MingshuoCai](https://x.com/MingshuoCai/status/2137474439961079872) | Results | **Traffic light control** · A short rule cut simulated waiting versus the starting policy but barely beat a tuned timer across 25 intersections. | — |
| 2026-12-29 | [@YitingChen07](https://x.com/YitingChen07/status/2137844493449642312) | Critique | **Dex5-S transfer challenge** · Chen challenges simulation-only pen spinning results to demonstrate zero-shot hardware transfer. | — |
| 2026-12-30 | [@YitingChen07](https://x.com/YitingChen07/status/2138165814343721454) | Critique | **Cube transfer caveat** · Chen notes that mechanical constraints on dropping the cube affect how much feedback is necessary. | — |

<a id="evaluation"></a>

## Benchmarks, audits and failure analysis

| UTC | Original | Role | Project and evidence | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-30 | [@ShuaizhiC54843](https://x.com/ShuaizhiC54843/status/2138211236999512437) | Release | **Heuristic Learning Experiments** · A multi-domain collection spans dexterity, locomotion, multi-agent transport, planning, puzzles and reasoning. | [koriyoshi2041/heuristic-learning-experiments](https://github.com/koriyoshi2041/heuristic-learning-experiments) |

<a id="vision"></a>

## Vision, generation and graphics

| UTC | Original | Role | Project and evidence | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-28 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137579905693135005) | Release | **Computational graphics** · Weng links an earlier rendering implementation while discussing image quality and speed. | [Trinkle23897/Computational-Graphics-THU-2018](https://github.com/Trinkle23897/Computational-Graphics-THU-2018) |
| 2026-12-27 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137075352849789240) | Results | **CIFAR-100 without imports** · Weng discusses compact Python classifiers and the effect of generator capability on program size. | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-27 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137076470451495129) | Source | **CIFAR-100 implementations** · A follow-up locates both variants of the classification experiment. | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-29 | [@XiaoyuW9401147](https://x.com/XiaoyuW9401147/status/2137818236578406508) | Release | **Image generation** · Presents image generation by code from a class prototype. | [a-little-hoof/beating-neural-nets-in-generation](https://github.com/a-little-hoof/beating-neural-nets-in-generation) |
| 2026-12-29 | [@XiaoyuW9401147](https://x.com/XiaoyuW9401147/status/2137818238243467651) | Source | **Generation source** · Links code and notes for the image experiment. | [a-little-hoof/beating-neural-nets-in-generation](https://github.com/a-little-hoof/beating-neural-nets-in-generation) |
| 2026-12-29 | [@XiaoyuW9401147](https://x.com/XiaoyuW9401147/status/2137827919502442714) | Caveat | **Coverage check** · Adds a coverage comparison after a question about the quality metric. | [a-little-hoof/beating-neural-nets-in-generation](https://github.com/a-little-hoof/beating-neural-nets-in-generation) |
| 2026-12-29 | [@YuxiXiaohenry](https://x.com/YuxiXiaohenry/status/2138040038772662619) | Release | **Heuristic code fields** · Represents a familiar rendering test scene as a compact program. | [henry123-boy/heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field) |
| 2026-12-29 | [@YuxiXiaohenry](https://x.com/YuxiXiaohenry/status/2138040042321023103) | Source | **Code field sources** · Links a sweep of scene programs at several size budgets. | [henry123-boy/heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field) |
| 2026-12-30 | [@YuxiXiaohenry](https://x.com/YuxiXiaohenry/status/2138083000248397902) | Method | **Scene compression** · Discusses searching for a shorter generator while tracking image quality. | [henry123-boy/heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field) |
| 2026-12-30 | [@YuxiXiaohenry](https://x.com/YuxiXiaohenry/status/2138094156035588446) | Caveat | **Scene-specific encoding** · Clarifies what geometry is represented by the program and the narrow scope of the example. | [henry123-boy/heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field) |
| 2026-05-12 | [@unifiedenergy11](https://x.com/unifiedenergy11/status/2054197597032546454) | Context | **ImageNet fork history** · The initial fork added documentation without changing the model behavior. | [jacksonjp0311-gif/hl-imagenet](https://github.com/jacksonjp0311-gif/hl-imagenet) |
| 2026-05-13 | [@unifiedenergy11](https://x.com/unifiedenergy11/status/2054537333412712515) | Results | **HL ImageNet fork** · A contributor links additional experiments on a fork using a chat interface to iterate on the classifier. | [jacksonjp0311-gif/hl-imagenet](https://github.com/jacksonjp0311-gif/hl-imagenet) |
| 2026-05-12 | [@learningPikachu](https://x.com/learningPikachu/status/2054186951616397583) | Correction | **HL ImageNet correction** · The experimenter cautions against treating a preliminary classical vision experiment as a clean ImageNet benchmark. | [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) |
| 2026-05-12 | [@learningPikachu](https://x.com/learningPikachu/status/2054189494207693244) | Correction | **ImageNet scope** · The author explains why the exploratory result was withdrawn. | [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) |
| 2026-05-25 | [@learningPikachu](https://x.com/learningPikachu/status/2058748470299619503) | Results | **Tiny ImageNet phase 2** · A second experiment separates the effects of fitting the training set and transferring rules. | [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) |
| 2026-05-25 | [@learningPikachu](https://x.com/learningPikachu/status/2058756052162609601) | Caveat | **Rule complexity** · The author recommends controlling code complexity to limit overfitting. | [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) |
| 2026-05-25 | [@learningPikachu](https://x.com/learningPikachu/status/2058756236523262047) | Source | **ImageNet logs** · Links the second-phase report, logs and reproduction notes. | [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) |
| 2026-05-25 | [@Trinkle23897](https://x.com/Trinkle23897/status/2058754170241585639) | Context | **Code complexity** · Weng suggests testing a complexity constraint on learned rules. | [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) |
| 2026-12-26 | [@DmitryRybin1](https://x.com/DmitryRybin1/status/2136751578006909082) | Demo | **CIFAR-100 program size** · Rybin discusses minimizing program length for image classification. | — |
| 2026-12-29 | [@leo_chenghui](https://x.com/leo_chenghui/status/2138029247583473830) | Demo | **Voxel and point tasks** · A coding agent builds rules for view synthesis and 3D classification. Inputs differ from some comparisons. | — |
| 2026-12-30 | [@leo_chenghui](https://x.com/leo_chenghui/status/2138071857920352545) | Method | **Voxel constraint** · The author explains restricting the scene representation to voxels. | — |
| 2026-12-28 | [@zsakib_](https://x.com/zsakib_/status/2137682189672448412) | Demo | **Compact face detector** · A follow-up to the digit classifier thread demonstrates face detection in 254 characters. | — |

<a id="language"></a>

## Language, audio and document processing

| UTC | Original | Role | Project and evidence | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-26 | [@gamccarthy](https://x.com/gamccarthy/status/2136954864144105604) | Baseline | **PyBot baseline** · A reader suggests the published rule-based chatbot as a comparison. | [huggingface/pybot](https://github.com/huggingface/pybot) |
| 2026-12-26 | [@Trinkle23897](https://x.com/Trinkle23897/status/2136948086408921100) | Results | **PyBot comparison** · Weng reports an eight-hour bot optimization. The repository linked here is the original baseline. | [huggingface/pybot](https://github.com/huggingface/pybot) |
| 2026-12-28 | [@heydengai](https://x.com/heydengai/status/2137525329367589094) | Release | **Micro LangID** · A compact detector distinguishes twenty languages with a browser test interface linked in the thread. | [krisgale34/micro-langid](https://github.com/krisgale34/micro-langid) |
| 2026-12-28 | [@heydengai](https://x.com/heydengai/status/2137525430764945507) | Source | **Micro LangID browser test** · The author links interactive feature inspection, a JavaScript implementation and a test dataset. | [krisgale34/micro-langid](https://github.com/krisgale34/micro-langid) |
| 2026-12-28 | [@LotusDecoder](https://x.com/LotusDecoder/status/2137430681869492327) | Demo | **Speech Commands** · The authors test a small Python and NumPy spoken-command classifier on a single CPU core. | — |
| 2026-12-28 | [@LotusDecoder](https://x.com/LotusDecoder/status/2137430865584238683) | Results | **Speech Commands evaluation** · The speaker-disjoint evaluation separates twelve-class balanced accuracy from ten-command closed-set accuracy. | — |
| 2026-12-28 | [@LotusDecoder](https://x.com/LotusDecoder/status/2137434392440287653) | Method | **Speech Commands timing** · The author explains how the short program handles variations in speaking rate. | — |
| 2026-12-28 | [@LotusDecoder](https://x.com/LotusDecoder/status/2137434448136430075) | Caveat | **Speech error analysis** · Investigates failure cases in a compact spoken-command model. | — |
| 2026-12-28 | [@LotusDecoder](https://x.com/LotusDecoder/status/2137434551811015070) | Method | **Speech input** · The author specifies the input format and evaluation example. | — |

<a id="games"></a>

## Games, puzzles and reasoning

| UTC | Original | Role | Project and evidence | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-29 | [@jiufeng0924](https://x.com/jiufeng0924/status/2137950245132615684) | Demo | **Atari demo** · The final task clip extends the code-policy demonstration to Atari. | [CoreSheep/code-to-jepa-without-nn](https://github.com/CoreSheep/code-to-jepa-without-nn) |
| 2026-12-27 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137249854938403273) | Context | **Go control proposal** · A suggested test for prior exposure to Go knowledge. No result is claimed. | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-05-10 | [@Trinkle23897](https://x.com/Trinkle23897/status/2053284496116703620) | Release | **VizDoom D3 Battle** · Weng reports visual feedback control using NumPy and OpenCV without access to object coordinates. | [Trinkle23897/learning-beyond-gradients](https://github.com/Trinkle23897/learning-beyond-gradients) |
| 2026-05-10 | [@Trinkle23897](https://x.com/Trinkle23897/status/2053287536852910260) | Source | **VizDoom source** · Weng links the implementation of the D3 Battle vision policy. | [Trinkle23897/learning-beyond-gradients](https://github.com/Trinkle23897/learning-beyond-gradients) |
| 2026-12-29 | [@neelahuja123](https://x.com/neelahuja123/status/2137975408578482280) | Release | **Tiny 2048** · The first batch reached the target in every game. The repository reports a failure in a second batch. | [neelTheCoder/tiny-2048](https://github.com/neelTheCoder/tiny-2048) |
| 2026-12-29 | [@neelahuja123](https://x.com/neelahuja123/status/2137975411904807367) | Source | **Tiny 2048 search** · Explains the search heuristic and links code. | [neelTheCoder/tiny-2048](https://github.com/neelTheCoder/tiny-2048) |
| 2026-12-27 | [@AlanJiaqiChen](https://x.com/AlanJiaqiChen/status/2136990316372844676) | Critique | **Go program analysis** · Chen examines how board size changes the comparison between a model and its first generated program. | — |

<a id="science"></a>

## Science, tabular prediction and optimization

| UTC | Original | Role | Project and evidence | GitHub |
| --- | --- | --- | --- | --- |
| 2026-05-18 | [@pg_dons](https://x.com/pg_dons/status/2056411691026354654) | Release | **Fluid dynamics control** · The thread compares generated rules with deep reinforcement learning and discusses transfer to harder flows. | [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) |
| 2026-05-18 | [@pg_dons](https://x.com/pg_dons/status/2056411926016528394) | Results | **Flow control baselines** · Compares the learned rules with reinforcement learning across control problems. | [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) |
| 2026-05-18 | [@pg_dons](https://x.com/pg_dons/status/2056412100180750641) | Method | **Flow control rules** · Discusses physical interpretation of the generated strategies. | [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) |
| 2026-05-18 | [@pg_dons](https://x.com/pg_dons/status/2056412223329669168) | Results | **Flow transfer** · Reports how the same control ideas transfer to harder conditions. | [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) |
| 2026-05-18 | [@pg_dons](https://x.com/pg_dons/status/2056412307614290146) | Source | **Flow control notes** · Links the case study and describes the materials planned for release. | [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) |
| 2026-06-10 | [@pg_dons](https://x.com/pg_dons/status/2064623617783066697) | Results | **Fluid control follow-up** · A follow-up compares optimization runs with Fable and discusses effort and cost differences. | [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) |
| 2026-12-28 | [@yibo_02](https://x.com/yibo_02/status/2137397696864342398) | Source | **Life.zip** · The author points readers to a separate collection of related models. | [Open-SSI/life.zip](https://github.com/Open-SSI/life.zip) |
| 2026-12-28 | [@yibo_02](https://x.com/yibo_02/status/2137397448003690606) | Demo | **Compact protein model** · An author presents a short biological prediction program and cites the two earlier challenges. | — |

<a id="tools"></a>

## Agent loops and development tools

| UTC | Original | Role | Project and evidence | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-28 | [@matei_zaharia](https://x.com/matei_zaharia/status/2137367710942273663) | Context | **RHO and Agent Kits** · Zaharia relates RHO and Agent Kits to sample efficiency. The linked HELIX repository provides the search framework used in RHO. | [KE7/helix](https://github.com/KE7/helix) |

<a id="compact"></a>

## Adjacent work on compact programs

| UTC | Original | Role | Project and evidence | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-28 | [@joedzado](https://x.com/joedzado/status/2137631575751925765) | Source | **C++ digit ports** · Links implementation and runtime comparisons for multiple variants. | [joedzado/smallest-mnist](https://github.com/joedzado/smallest-mnist) |
| 2026-12-27 | [@joe_philleo](https://x.com/joe_philleo/status/2137287719919190290) | Source | **Earlier MNIST experiment** · Links a previous 993-byte submission to the discussion. | [jphilleo/mnist-golf-1000](https://github.com/jphilleo/mnist-golf-1000) |
| 2026-12-28 | [@ynishi2015](https://x.com/ynishi2015/status/2137522356298109066) | Source | **Executable digit model** · Shows how the idea was adapted to a small Windows executable. | [ynishi2014/tiny-mnist-exe](https://github.com/ynishi2014/tiny-mnist-exe) |
| 2026-12-28 | [@_Wolfino](https://x.com/_Wolfino/status/2137360517400588661) | Demo | **MNIST in Jelly** · A Jelly implementation packs classifier and weights into 128 bytes. | — |
| 2026-12-28 | [@ajanraj25](https://x.com/ajanraj25/status/2137349217542668606) | Demo | **PyLab MNIST** · The standalone post presents a shortened version of Cranmer’s digit classifier. | — |
| 2026-12-28 | [@ajanraj25](https://x.com/ajanraj25/status/2137349464503271766) | Method | **MNIST 143 bytes** · A PyLab variant saves bytes by shortening the transform call. | — |
| 2026-12-28 | [@IzumiHakumei](https://x.com/IzumiHakumei/status/2137449189445689497) | Method | **Digit formula walkthrough** · Explains how a short parameter string generates a classifier. | — |
| 2026-12-28 | [@ke_vgeniy](https://x.com/ke_vgeniy/status/2137479075799208140) | Demo | **Jelly digit predictor** · A shorter implementation changes the language and size convention. | — |
| 2026-12-28 | [@ke_vgeniy](https://x.com/ke_vgeniy/status/2137479677950230959) | Method | **Jelly weight refit** · Explains removing deskewing and refitting the numerical encoding. | — |
| 2026-12-29 | [@MancerAI_](https://x.com/MancerAI_/status/2137703007429263416) | Results | **Digit compression** · Compares results after further compression of the previous classifier. | — |
| 2026-12-27 | [@MechovaVila](https://x.com/MechovaVila/status/2137325525714759845) | Demo | **PyLab digit experiment** · A reader contributes an alternative PyLab implementation. | — |
| 2026-12-27 | [@MilesCranmer](https://x.com/MilesCranmer/status/2137236204248764563) | Challenge | **Tiny MNIST** · Cranmer combines Astra and PySR to search for a 154-byte digit classifier. | — |
| 2026-12-28 | [@MilesCranmer](https://x.com/MilesCranmer/status/2137489204334506114) | Context | **Original MNIST rules** · Cranmer explains his Python-only constraint and why language choice matters. | — |
| 2026-12-28 | [@pmarreck](https://x.com/pmarreck/status/2137345226050084890) | Demo | **MNIST in x86-64** · A respondent reports a 153-byte native implementation and compares runtime and memory. | — |
| 2026-12-29 | [@PrateekVJoshi](https://x.com/PrateekVJoshi/status/2137722802421842348) | Demo | **Digit encoding** · Presents a small hexadecimal model. Check the decoder boundary before comparing lengths. | — |
| 2026-12-27 | [@SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137307196853739661) | Demo | **MNIST 147 bytes** · A reply gives a shorter NumPy classifier and reports 95.26 percent test accuracy. | — |
| 2026-12-28 | [@SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137352725448818863) | Results | **Digit variants** · Contrasts two shorter predictors with weights included. | — |
| 2026-12-28 | [@SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137418730401599770) | Results | **Digit size comparison** · Compares additional program lengths on the same digit test set. | — |
| 2026-12-28 | [@SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137422133123063925) | Demo | **Jelly classifier** · Publishes a version with fitted data embedded in the code. | — |
| 2026-12-28 | [@SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137431230404755893) | Method | **Digit split** · Clarifies which data were used for scoring and fitting. | — |
| 2026-12-28 | [@SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137521440400249322) | Method | **Digit feature model** · Breaks down the fixed visual features and compact class-weight representation. | — |
| 2026-12-28 | [@tmuskal](https://x.com/tmuskal/status/2137352142776119404) | Demo | **Seven-segment digit conversion** · The experiment freezes the original classifier weights and learns an extension for display encoding. | — |
| 2026-12-28 | [@wangyenjen](https://x.com/wangyenjen/status/2137519864122359994) | Demo | **Jelly digits** · A compact submission on the standard MNIST test split. | — |

<a id="limited"></a>

## Announcements and boundary cases

| UTC | Original | Role | Project and evidence | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-29 | [@ZiqianWang55](https://x.com/ZiqianWang55/status/2137930812150743469) | Context | **WISP** · Discusses editing policy weights as a comparison with editing Python. | [UM-ARM-Lab/wisp](https://github.com/UM-ARM-Lab/wisp) |
| 2026-12-29 | [@FanJiajun67938](https://x.com/FanJiajun67938/status/2137933682094575866) | Context | **Self-rewriting** · An adjacent experiment compares proposed weight changes with an unmodified model. | — |
