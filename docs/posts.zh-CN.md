# X 帖子与回复

[首页](../README.zh-CN.md) · [English](posts.md) · [GitHub 目录](projects.zh-CN.md) · [X](posts.zh-CN.md) · [论文](papers.zh-CN.md) · [分类判据](TAXONOMY.md#zh) · [筛选方法](METHOD.md#zh)

共 153 个不同帖号，来自 70 个账号。点击作者跳到原帖，日期按 UTC。质疑、限制或更正归入第 09 类，仓库可以在另一类。

首次收录时已通过 X 官方公开嵌入接口核对账号和帖号，可见性可能变化。仓库可为对照或项目页。横线表示未确认或不适用。线索仍待核实。

[待匹配仓库的演示与实验](leads.zh-CN.md) · [按原领域查找](#topics)

[01 原始文章、定义与讨论 (11)](#foundations) · [03 明确采用 HL 的工作 (6)](#explicit) · [04 相近方法与对照 (1)](#related) · [05 HL × 机器人 (44)](#robotics) · [06 HL × 神经网络 (3)](#neural) · [07 社区实验与演示 (53)](#community) · [08 基准、复现与评测 (6)](#evaluation) · [09 局限、反例与负结果 (29)](#limits)

<a id="foundations"></a>

## 01 · 原始文章、定义与讨论

| UTC 日期 | 原帖 | 类型 | 项目与证据 | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-26 | [@Trinkle23897](https://x.com/Trinkle23897/status/2136741783677829219) | 发布 | <a id="post-2136741783677829219"></a>**Beating Neural Nets with Code** · 比较程序分类器、围棋引擎与不同基线。 | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-27 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137075352849789240) | 结果 | <a id="post-2137075352849789240"></a>**CIFAR-100 without imports** · 讨论无导入版本的 CIFAR-100 分类器和程序长度。 | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-27 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137076470451495129) | 材料 | <a id="post-2137076470451495129"></a>**CIFAR-100 implementations** · 给出两套 CIFAR-100 程序的代码目录。 | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-27 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137249854938403273) | 背景 | <a id="post-2137249854938403273"></a>**Go control proposal** · 提出检查围棋先验知识影响的对照设想，未给出结果。 | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137789994047852852) | 发布 | <a id="post-2137789994047852852"></a>**Dex5s pen spinning** · 公布模拟转笔控制器，后续回复给出复现目录。 | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137790806480290032) | 材料 | <a id="post-2137790806480290032"></a>**Dex5s reproduction** · 给出宇树转笔实验的复现目录。 | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137797626754109469) | 背景 | <a id="post-2137797626754109469"></a>**Pen development** · 作者讨论转笔实验对示教和额外奖励的要求。 | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-05-08 | [@Trinkle23897](https://x.com/Trinkle23897/status/2052596837547495549) | 发布 | <a id="post-2052596837547495549"></a>**Learning Beyond Gradients** · 发布用程序策略完成 Breakout 与 MuJoCo 控制的早期实验。 | [Trinkle23897/learning-beyond-gradients](https://github.com/Trinkle23897/learning-beyond-gradients) |
| 2026-05-10 | [@Trinkle23897](https://x.com/Trinkle23897/status/2053284496116703620) | 发布 | <a id="post-2053284496116703620"></a>**VizDoom D3 Battle** · 用画面和公开游戏变量控制 ViZDoom，不读物体坐标。 | [Trinkle23897/learning-beyond-gradients](https://github.com/Trinkle23897/learning-beyond-gradients) |
| 2026-05-10 | [@Trinkle23897](https://x.com/Trinkle23897/status/2053287536852910260) | 材料 | <a id="post-2053287536852910260"></a>**VizDoom source** · 给出 ViZDoom D3 Battle 视觉策略文件。 | [Trinkle23897/learning-beyond-gradients](https://github.com/Trinkle23897/learning-beyond-gradients) |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2138031368449986759) | 背景 | <a id="post-2138031368449986759"></a>**Online updates** · 翁家翌推测罕见失败时在线改写策略的成本变化，属于假设。 | — |

<a id="explicit"></a>

## 03 · 明确采用 HL 的工作

| UTC 日期 | 原帖 | 类型 | 项目与证据 | GitHub |
| --- | --- | --- | --- | --- |
| 2026-05-18 | [@pg_dons](https://x.com/pg_dons/status/2056411691026354654) | 发布 | <a id="post-2056411691026354654"></a>**Fluid dynamics control** · 介绍流体控制和深度强化学习对照，附带迁移实验。 | [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) |
| 2026-05-18 | [@pg_dons](https://x.com/pg_dons/status/2056411926016528394) | 结果 | <a id="post-2056411926016528394"></a>**Flow control baselines** · 比较多个流体控制问题中的规则与强化学习基线。 | [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) |
| 2026-05-18 | [@pg_dons](https://x.com/pg_dons/status/2056412100180750641) | 方法 | <a id="post-2056412100180750641"></a>**Flow control rules** · 讨论生成策略的物理解释。 | [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) |
| 2026-05-18 | [@pg_dons](https://x.com/pg_dons/status/2056412223329669168) | 结果 | <a id="post-2056412223329669168"></a>**Flow transfer** · 报告同一控制思路在更难条件下的迁移。 | [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) |
| 2026-05-18 | [@pg_dons](https://x.com/pg_dons/status/2056412307614290146) | 材料 | <a id="post-2056412307614290146"></a>**Flow control notes** · 链接案例研究，说明当时计划公开的材料。 | [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) |
| 2026-06-10 | [@pg_dons](https://x.com/pg_dons/status/2064623617783066697) | 结果 | <a id="post-2064623617783066697"></a>**Fluid control follow-up** · 换用另一模型优化流体控制策略，讨论推理投入与成本差异。 | [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) |

<a id="related"></a>

## 04 · 相近方法与对照

| UTC 日期 | 原帖 | 类型 | 项目与证据 | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-28 | [@matei_zaharia](https://x.com/matei_zaharia/status/2137367710942273663) | 背景 | <a id="post-2137367710942273663"></a>**RHO and Agent Kits** · 从 RHO 和 Agent Kits 讨论泛化及样本效率。关联仓库提供 RHO 所用框架。 | [KE7/helix](https://github.com/KE7/helix) |

<a id="robotics"></a>

## 05 · HL × 机器人

| UTC 日期 | 原帖 | 类型 | 项目与证据 | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-30 | [@YolandaXZhu](https://x.com/YolandaXZhu/status/2138079676275044521) | 材料 | <a id="post-2138079676275044521"></a>**Berkeley Agentic Robotics Toolkit** · 给出 Berkeley 团队将代码策略用于真实设备的工具集合。 | [BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit) |
| 2026-12-29 | [@jiufeng0924](https://x.com/jiufeng0924/status/2137948968050975193) | 发布 | <a id="post-2137948968050975193"></a>**Code to JEPA without NN** · 同一串帖子展示机器人、转笔和 Atari，注意逐任务区分实验口径。 | [CoreSheep/trinkle](https://github.com/CoreSheep/trinkle) |
| 2026-12-29 | [@jiufeng0924](https://x.com/jiufeng0924/status/2137950119354134598) | 展示 | <a id="post-2137950119354134598"></a>**Pen spinning demo** · 单独展示综合任务集中的转笔任务。 | [CoreSheep/trinkle](https://github.com/CoreSheep/trinkle) |
| 2026-12-29 | [@jiufeng0924](https://x.com/jiufeng0924/status/2137950245132615684) | 展示 | <a id="post-2137950245132615684"></a>**Atari demo** · 展示在 Atari 中使用程序策略的部分。 | [CoreSheep/trinkle](https://github.com/CoreSheep/trinkle) |
| 2026-12-29 | [@jiufeng0924](https://x.com/jiufeng0924/status/2137950356445556751) | 材料 | <a id="post-2137950356445556751"></a>**Task logs** · 关联七项任务的实现和评估记录。 | [CoreSheep/trinkle](https://github.com/CoreSheep/trinkle) |
| 2026-12-29 | [@davidxulixin](https://x.com/davidxulixin/status/2138002034632856012) | 发布 | <a id="post-2138002034632856012"></a>**G1 locomotion** · 展示可响应指令变化的 G1 仿真控制器。 | [DavidLXu/g1-heuristic-learning](https://github.com/DavidLXu/g1-heuristic-learning) |
| 2026-12-29 | [@davidxulixin](https://x.com/davidxulixin/status/2138003846274392297) | 材料 | <a id="post-2138003846274392297"></a>**G1 source** · 附浏览器交互演示与 G1 控制器。 | [DavidLXu/g1-heuristic-learning](https://github.com/DavidLXu/g1-heuristic-learning) |
| 2026-12-28 | [@CmlCodes](https://x.com/CmlCodes/status/2137641353094082644) | 结果 | <a id="post-2137641353094082644"></a>**Revo3 sensitivity** · 第三方修改拇指参数的一个比特，两次短仿真的转动幅度差异很大。 | [DavidLXu/revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning) |
| 2026-12-27 | [@davidxulixin](https://x.com/davidxulixin/status/2137312305897746728) | 发布 | <a id="post-2137312305897746728"></a>**Revo3 rotation** · 展示以 103 字节编码的 Revo3 手内转球控制器。 | [DavidLXu/revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning) |
| 2026-12-27 | [@davidxulixin](https://x.com/davidxulixin/status/2137320362614620582) | 材料 | <a id="post-2137320362614620582"></a>**Revo3 source** · 作者给出 Revo3 转球程序。 | [DavidLXu/revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning) |
| 2026-12-29 | [@zhao_vector](https://x.com/zhao_vector/status/2137904726234841173) | 发布 | <a id="post-2137904726234841173"></a>**myjepa** · 展示自建随机化物理环境中的紧凑 RGB 操作程序。 | [HaochenZhao/myjepa](https://github.com/HaochenZhao/myjepa) |
| 2026-12-29 | [@DipsyXavier](https://x.com/DipsyXavier/status/2137858501645148417) | 发布 | <a id="post-2137858501645148417"></a>**Wuji Hand** · 展示用短控制器在 MuJoCo 中盘球、翻骰子。 | [ImDipsy/heuristic-hands](https://github.com/ImDipsy/heuristic-hands) |
| 2026-12-29 | [@DipsyXavier](https://x.com/DipsyXavier/status/2137859232645157054) | 结果 | <a id="post-2137859232645157054"></a>**Wuji finger feedback** · 展示同一初态下加不加小指反馈的差异，完整数据另附在仓库。 | [ImDipsy/heuristic-hands](https://github.com/ImDipsy/heuristic-hands) |
| 2026-12-29 | [@DipsyXavier](https://x.com/DipsyXavier/status/2137865892407246914) | 材料 | <a id="post-2137865892407246914"></a>**Wuji dice timing** · 给出带停顿的翻骰控制器及源码。 | [ImDipsy/heuristic-hands](https://github.com/ImDipsy/heuristic-hands) |
| 2026-12-26 | [@jiang_hanxiao](https://x.com/jiang_hanxiao/status/2136866111350038908) | 背景 | <a id="post-2136866111350038908"></a>**Pixel Code Policy** · 结合双臂、无人机和灵巧手讨论以程序表示策略。 | [Jianghanxiao/PixelCodePolicy](https://github.com/Jianghanxiao/PixelCodePolicy) |
| 2026-12-26 | [@jiang_hanxiao](https://x.com/jiang_hanxiao/status/2136867099578687493) | 发布 | <a id="post-2136867099578687493"></a>**Pixel Code Policy** · 介绍像素驱动的机器人操作、竞速无人机与灵巧手程序。 | [Jianghanxiao/PixelCodePolicy](https://github.com/Jianghanxiao/PixelCodePolicy) |
| 2026-12-29 | [@Evan_THU](https://x.com/Evan_THU/status/2137812814526099468) | 材料 | <a id="post-2137812814526099468"></a>**code2jepa** · 附五任务挑战的 Python 单文件程序。 | [LinghaoChan/code2jepa](https://github.com/LinghaoChan/code2jepa) |
| 2026-12-29 | [@sharpricha65871](https://x.com/sharpricha65871/status/2137955092813005272) | 展示 | <a id="post-2137955092813005272"></a>**SO-101 bar transfer** · SO-101 在两个槽位间搬运细杆。环件堆叠是另一项试验，见后续说明。 | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-29 | [@sharpricha65871](https://x.com/sharpricha65871/status/2137955659266261056) | 结果 | <a id="post-2137955659266261056"></a>**SO-101 ring stacking** · 两环堆叠实验完成 31/36 轮，作者同时说明使用了已训练分类器。 | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-29 | [@sharpricha65871](https://x.com/sharpricha65871/status/2137955909754331355) | 方法 | <a id="post-2137955909754331355"></a>**SO-101 bar transfer** · 澄清 30 次往返的对象是两个槽位间的细杆。 | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-30 | [@sharpricha65871](https://x.com/sharpricha65871/status/2138196092932284611) | 材料 | <a id="post-2138196092932284611"></a>**SO-101 calibration** · 给出真机与仿真之间关节摩擦、底座、相机误差的处理记录。 | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-30 | [@sharpricha65871](https://x.com/sharpricha65871/status/2138196527969607954) | 方法 | <a id="post-2138196527969607954"></a>**Human input on SO-101** · 实验者说明人工测量和反馈在智能体调试中的作用。 | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-30 | [@sharpricha65871](https://x.com/sharpricha65871/status/2138202965991473604) | 结果 | <a id="post-2138202965991473604"></a>**SO-101 simulation regression** · 在仿真中加入底座倾倒等失效现象，比较两版动作。 | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-30 | [@YolandaXZhu](https://x.com/YolandaXZhu/status/2138079670637940921) | 发布 | <a id="post-2138079670637940921"></a>**ARISE** · 介绍用编程智能体完成多项仿真任务的 ARISE 实验。 | [YolandaXZhu/ARISE-harness](https://github.com/YolandaXZhu/ARISE-harness) |
| 2026-12-30 | [@YolandaXZhu](https://x.com/YolandaXZhu/status/2138079672307212475) | 方法 | <a id="post-2138079672307212475"></a>**ARISE refinement loop** · 解释执行、失败分析及策略改写的循环。 | [YolandaXZhu/ARISE-harness](https://github.com/YolandaXZhu/ARISE-harness) |
| 2026-12-29 | [@WWWWzy3](https://x.com/WWWWzy3/status/2137816504498590143) | 发布 | <a id="post-2137816504498590143"></a>**Five tasks in MuJoCo** · 四项操作和一项扰动测试的早期版本。 | [ZhiyaoWen999/intact-zero-5kb](https://github.com/ZhiyaoWen999/intact-zero-5kb) |
| 2026-12-29 | [@WWWWzy3](https://x.com/WWWWzy3/status/2137923732312338530) | 结果 | <a id="post-2137923732312338530"></a>**Intact Zero 5KB** · 消融抓取侧和撤回逻辑，观察字母排列成败。 | [ZhiyaoWen999/intact-zero-5kb](https://github.com/ZhiyaoWen999/intact-zero-5kb) |
| 2026-12-29 | [@brianmuen](https://x.com/brianmuen/status/2137909978983747622) | 发布 | <a id="post-2137909978983747622"></a>**2265** · 双臂仿真从相机图像判断任务，不输入单独的任务编号。 | [brian-muen/2265](https://github.com/brian-muen/2265) |
| 2026-12-29 | [@brianmuen](https://x.com/brianmuen/status/2137909981793927238) | 材料 | <a id="post-2137909981793927238"></a>**2265 source** · 作者给出单文件控制器。 | [brian-muen/2265](https://github.com/brian-muen/2265) |
| 2026-12-29 | [@brianmuen](https://x.com/brianmuen/status/2137909983962341675) | 结果 | <a id="post-2137909983962341675"></a>**2265 evaluation** · 澄清 2265 为双 PiPER 仿真，列出逐项留出成绩。 | [brian-muen/2265](https://github.com/brian-muen/2265) |
| 2026-12-29 | [@JiarenCai](https://x.com/JiarenCai/status/2137975218140479567) | 发布 | <a id="post-2137975218140479567"></a>**Intact Zero HL** · 用双 PiPER 完成无示教仿真实验，核心策略可读仿真状态。 | [copula-lab/intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) |
| 2026-12-30 | [@kairuicarry](https://x.com/kairuicarry/status/2138119916725363059) | 发布 | <a id="post-2138119916725363059"></a>**Code-Only-as-Policy** · 作者将 Code-Only-as-Policy 与早期 HL 文章联系起来，提及仿真转真机演示。 | [etmcode-bit/etmcode-bit.github.io](https://github.com/etmcode-bit/etmcode-bit.github.io) |
| 2026-12-29 | [@GaoYipeng](https://x.com/GaoYipeng/status/2137851072702255502) | 发布 | <a id="post-2137851072702255502"></a>**Code Solve JEPA** · 早期帖子报告五任务实验。项目页当前版本与首帖所述程序体积不同。 | [gaoypeng/gaoypeng.github.io](https://github.com/gaoypeng/gaoypeng.github.io) |
| 2026-12-29 | [@GaoYipeng](https://x.com/GaoYipeng/status/2137851074891616600) | 材料 | <a id="post-2137851074891616600"></a>**Code Solve JEPA project page** · 链接项目主页，可进一步检查策略与评测细节。 | [gaoypeng/gaoypeng.github.io](https://github.com/gaoypeng/gaoypeng.github.io) |
| 2026-12-29 | [@_herobotics_](https://x.com/_herobotics_/status/2138000799385137497) | 背景 | <a id="post-2138000799385137497"></a>**Robotics at Home** · 关联家庭机器人项目，讨论用启发式程序实现控制。 | [hzyjerry/robotics-at-home-2x2](https://github.com/hzyjerry/robotics-at-home-2x2) |
| 2026-12-29 | [@meiotoufa](https://x.com/meiotoufa/status/2137896805451100438) | 发布 | <a id="post-2137896805451100438"></a>**Robot table tennis** · 用小型拟合预测器与规划器在仿真中完成乒乓球回球。 | [meiotoufa/tiny-return](https://github.com/meiotoufa/tiny-return) |
| 2026-12-29 | [@meiotoufa](https://x.com/meiotoufa/status/2137907390301503522) | 材料 | <a id="post-2137907390301503522"></a>**Table tennis evidence** · 链接机器人模型、控制器和每次尝试的记录。 | [meiotoufa/tiny-return](https://github.com/meiotoufa/tiny-return) |
| 2026-12-29 | [@chongximeng](https://x.com/chongximeng/status/2137793887901225202) | 背景 | <a id="post-2137793887901225202"></a>**Co-retargeting** · 作者将跨形态机器人重定向与智能体驱动搜索联系起来。 | [mengchongxi/co-retargeting](https://github.com/mengchongxi/co-retargeting) |
| 2026-11-25 | [@YusenTheBot](https://x.com/YusenTheBot/status/2125513194894750028) | 发布 | <a id="post-2125513194894750028"></a>**GraspByCode** · NERO 抓取实验，公开仓库反向链接此视频。 | [yusenthebot/GraspByCode](https://github.com/yusenthebot/GraspByCode) |
| 2026-12-29 | [@lonietzzz](https://x.com/lonietzzz/status/2137836300619370619) | 发布 | <a id="post-2137836300619370619"></a>**5kb-robot** · 五项任务共用一台相机，代码统计包含相机控制。 | [ziangit/5kb-robot](https://github.com/ziangit/5kb-robot) |
| 2026-12-29 | [@lonietzzz](https://x.com/lonietzzz/status/2137836419649585368) | 材料 | <a id="post-2137836419649585368"></a>**5kb-robot evaluation** · 说明如何查看策略、评估种子及结果。 | [ziangit/5kb-robot](https://github.com/ziangit/5kb-robot) |
| 2026-12-29 | [@IanZhao0511](https://x.com/IanZhao0511/status/2138003573979971922) | 线索 | <a id="post-2138003573979971922"></a>**Peg insertion** · 回复提及仿真小间隙插入实验，未给出协议或试验分母。 | — |
| 2026-12-30 | [@MayonakaVending](https://x.com/MayonakaVending/status/2138118463508168751) | 线索 | <a id="post-2138118463508168751"></a>**Washer demo** · 实物薄垫圈操作演示，未能确认控制器是否由智能体迭代生成。 | — |
| 2026-12-30 | [@VectorWang2](https://x.com/VectorWang2/status/2138065188083339317) | 展示 | <a id="post-2138065188083339317"></a>**Online Heuristic Learning** · 一次真实设备在线开柜取柠檬演示，展示卡住和掉落后的恢复。 | — |

<a id="neural"></a>

## 06 · HL × 神经网络

| UTC 日期 | 原帖 | 类型 | 项目与证据 | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-29 | [@ZiqianWang55](https://x.com/ZiqianWang55/status/2137930812150743469) | 背景 | <a id="post-2137930812150743469"></a>**WISP** · 讨论编辑策略权重和修改 Python 程序之间的联系。 | [UM-ARM-Lab/wisp](https://github.com/UM-ARM-Lab/wisp) |
| 2026-12-30 | [@YolandaXZhu](https://x.com/YolandaXZhu/status/2138079673976508763) | 发布 | <a id="post-2138079673976508763"></a>**Agentic Data Curation** · 由程序生成示教，再用于训练神经策略。 | [YolandaXZhu/agentic-data-curation](https://github.com/YolandaXZhu/agentic-data-curation) |
| 2026-12-29 | [@FanJiajun67938](https://x.com/FanJiajun67938/status/2137933682094575866) | 背景 | <a id="post-2137933682094575866"></a>**Self-rewriting** · 相邻实验将改写权重后的表现与原模型进行对照。 | — |

<a id="community"></a>

## 07 · 社区实验与演示

| UTC 日期 | 原帖 | 类型 | 项目与证据 | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-28 | [@yibo_02](https://x.com/yibo_02/status/2137397696864342398) | 材料 | <a id="post-2137397696864342398"></a>**Life.zip** · 作者给出相关模型的独立合集。 | [Open-SSI/life.zip](https://github.com/Open-SSI/life.zip) |
| 2026-12-28 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137579905693135005) | 发布 | <a id="post-2137579905693135005"></a>**Computational graphics** · 回顾图形渲染算法迭代，附项目仓库。 | [Trinkle23897/Computational-Graphics-THU-2018](https://github.com/Trinkle23897/Computational-Graphics-THU-2018) |
| 2026-12-29 | [@XiaoyuW9401147](https://x.com/XiaoyuW9401147/status/2137818236578406508) | 发布 | <a id="post-2137818236578406508"></a>**Image generation** · 展示程序如何基于类别原型生成图像。 | [a-little-hoof/beating-neural-nets-in-generation](https://github.com/a-little-hoof/beating-neural-nets-in-generation) |
| 2026-12-29 | [@XiaoyuW9401147](https://x.com/XiaoyuW9401147/status/2137818238243467651) | 材料 | <a id="post-2137818238243467651"></a>**Generation source** · 给出图像实验的源代码与笔记。 | [a-little-hoof/beating-neural-nets-in-generation](https://github.com/a-little-hoof/beating-neural-nets-in-generation) |
| 2026-12-29 | [@YuxiXiaohenry](https://x.com/YuxiXiaohenry/status/2138040038772662619) | 发布 | <a id="post-2138040038772662619"></a>**Heuristic code fields** · 将常用渲染测试场景表示为紧凑程序。 | [henry123-boy/heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field) |
| 2026-12-29 | [@YuxiXiaohenry](https://x.com/YuxiXiaohenry/status/2138040042321023103) | 材料 | <a id="post-2138040042321023103"></a>**Code field sources** · 附多档体积预算的场景程序。 | [henry123-boy/heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field) |
| 2026-12-30 | [@YuxiXiaohenry](https://x.com/YuxiXiaohenry/status/2138083000248397902) | 方法 | <a id="post-2138083000248397902"></a>**Scene compression** · 讨论如何在关注图像质量的同时搜索更短生成程序。 | [henry123-boy/heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field) |
| 2026-12-28 | [@joedzado](https://x.com/joedzado/status/2137631575751925765) | 材料 | <a id="post-2137631575751925765"></a>**C++ digit ports** · 发布多种数字程序的实现与运行时间比较。 | [joedzado/smallest-mnist](https://github.com/joedzado/smallest-mnist) |
| 2026-12-27 | [@joe_philleo](https://x.com/joe_philleo/status/2137287719919190290) | 材料 | <a id="post-2137287719919190290"></a>**Earlier MNIST experiment** · 在讨论中给出较早的 993 字节提交。 | [jphilleo/mnist-golf-1000](https://github.com/jphilleo/mnist-golf-1000) |
| 2026-12-28 | [@heydengai](https://x.com/heydengai/status/2137525329367589094) | 发布 | <a id="post-2137525329367589094"></a>**Micro LangID** · 用紧凑特征及内嵌参数做多语种识别。 | [krisgale34/micro-langid](https://github.com/krisgale34/micro-langid) |
| 2026-12-28 | [@heydengai](https://x.com/heydengai/status/2137525430764945507) | 材料 | <a id="post-2137525430764945507"></a>**Micro LangID browser test** · 给出在线特征观察、JavaScript 代码与测试集。 | [krisgale34/micro-langid](https://github.com/krisgale34/micro-langid) |
| 2026-12-28 | [@ynishi2015](https://x.com/ynishi2015/status/2137522356298109066) | 材料 | <a id="post-2137522356298109066"></a>**Executable digit model** · 展示如何将想法移植为小型 Windows 程序。 | [ynishi2014/tiny-mnist-exe](https://github.com/ynishi2014/tiny-mnist-exe) |
| 2026-12-28 | [@_Wolfino](https://x.com/_Wolfino/status/2137360517400588661) | 展示 | <a id="post-2137360517400588661"></a>**MNIST in Jelly** · 展示将分类器及参数合并计量的 Jelly 实现。 | — |
| 2026-12-28 | [@ajanraj25](https://x.com/ajanraj25/status/2137349217542668606) | 展示 | <a id="post-2137349217542668606"></a>**PyLab MNIST** · 发布缩短的 PyLab 手写数字分类程序。 | — |
| 2026-12-28 | [@ajanraj25](https://x.com/ajanraj25/status/2137349464503271766) | 方法 | <a id="post-2137349464503271766"></a>**MNIST 143 bytes** · 通过更短的变换调用缩减 PyLab 源码。 | — |
| 2026-12-29 | [@cheng_zhenglin](https://x.com/cheng_zhenglin/status/2137841881212150237) | 展示 | <a id="post-2137841881212150237"></a>**JEPA compact policy** · 作者展示含聚类逻辑的 999 字节程序，并提到分布偏移测试。 | — |
| 2026-12-29 | [@dest1re](https://x.com/dest1re/status/2137850813922070931) | 线索 | <a id="post-2137850813922070931"></a>**JEPA 4287-byte demo** · 简短演示，作者在回复中说明程序体积，未公开逐项数据。 | — |
| 2026-12-29 | [@dest1re](https://x.com/dest1re/status/2137851278718022025) | 线索 | <a id="post-2137851278718022025"></a>**JEPA size clarification** · 补充程序体积，仍未说明试验条件。 | — |
| 2026-12-26 | [@DmitryRybin1](https://x.com/DmitryRybin1/status/2136751578006909082) | 展示 | <a id="post-2136751578006909082"></a>**CIFAR-100 program size** · 讨论用更短的 Python 程序完成 CIFAR-100 图像分类。 | — |
| 2026-12-28 | [@IzumiHakumei](https://x.com/IzumiHakumei/status/2137449189445689497) | 方法 | <a id="post-2137449189445689497"></a>**Digit formula walkthrough** · 解释如何用短参数串生成分类器。 | — |
| 2026-12-29 | [@junjie_fang_](https://x.com/junjie_fang_/status/2137805345745752381) | 展示 | <a id="post-2137805345745752381"></a>**Pen spinning replication** · 报告用简短提示复现模拟转笔动作。 | — |
| 2026-12-28 | [@ke_vgeniy](https://x.com/ke_vgeniy/status/2137479075799208140) | 展示 | <a id="post-2137479075799208140"></a>**Jelly digit predictor** · 通过改变编程语言和计量规则缩小实现。 | — |
| 2026-12-28 | [@ke_vgeniy](https://x.com/ke_vgeniy/status/2137479677950230959) | 方法 | <a id="post-2137479677950230959"></a>**Jelly weight refit** · 解释删除倾斜校正后如何重新拟合编码。 | — |
| 2026-12-30 | [@lengtx20](https://x.com/lengtx20/status/2138098344660754743) | 展示 | <a id="post-2138098344660754743"></a>**Physical cube reorientation** · 实机方块重定向演示，输入当前和目标朝向，讨论扰动。 | — |
| 2026-12-30 | [@lengtx20](https://x.com/lengtx20/status/2138098347760115882) | 方法 | <a id="post-2138098347760115882"></a>**Cube controller size** · 解释查找表对真实方块重定向控制器体积的影响。 | — |
| 2026-12-29 | [@leo_chenghui](https://x.com/leo_chenghui/status/2138029247583473830) | 展示 | <a id="post-2138029247583473830"></a>**Voxel and point tasks** · 智能体编写新视角合成和三维分类规则，注意比较中的输入差异。 | — |
| 2026-12-30 | [@leo_chenghui](https://x.com/leo_chenghui/status/2138071857920352545) | 方法 | <a id="post-2138071857920352545"></a>**Voxel constraint** · 作者解释限制使用体素表示的原因。 | — |
| 2026-12-28 | [@LotusDecoder](https://x.com/LotusDecoder/status/2137430681869492327) | 展示 | <a id="post-2137430681869492327"></a>**Speech Commands** · 展示基于 NumPy 的小型语音指令分类器。 | — |
| 2026-12-28 | [@LotusDecoder](https://x.com/LotusDecoder/status/2137430865584238683) | 结果 | <a id="post-2137430865584238683"></a>**Speech Commands evaluation** · 区分说话人分离评估下的十二类平衡准确率和十条指令闭集准确率。 | — |
| 2026-12-28 | [@LotusDecoder](https://x.com/LotusDecoder/status/2137434392440287653) | 方法 | <a id="post-2137434392440287653"></a>**Speech Commands timing** · 解释如何应对说话速度及时间偏移。 | — |
| 2026-12-28 | [@LotusDecoder](https://x.com/LotusDecoder/status/2137434551811015070) | 方法 | <a id="post-2137434551811015070"></a>**Speech input** · 作者说明输入格式并给出评估示例。 | — |
| 2026-12-29 | [@Luckystrik59211](https://x.com/Luckystrik59211/status/2137864788151808078) | 展示 | <a id="post-2137864788151808078"></a>**Jiaxin Deng’s five tasks** · 作者说明使用了简化的自建 MuJoCo 场景，非官方环境和真机。 | — |
| 2026-12-29 | [@MancerAI_](https://x.com/MancerAI_/status/2137703007429263416) | 结果 | <a id="post-2137703007429263416"></a>**Digit compression** · 报告继续压缩分类器后的结果。 | — |
| 2026-12-27 | [@MechovaVila](https://x.com/MechovaVila/status/2137325525714759845) | 展示 | <a id="post-2137325525714759845"></a>**PyLab digit experiment** · 读者提供另一种 PyLab 实现。 | — |
| 2026-12-27 | [@MilesCranmer](https://x.com/MilesCranmer/status/2137236204248764563) | 挑战 | <a id="post-2137236204248764563"></a>**Tiny MNIST** · 发布由 Astra 和 PySR 搜索得到的 154 字节手写数字分类器。 | — |
| 2026-12-28 | [@MilesCranmer](https://x.com/MilesCranmer/status/2137489204334506114) | 背景 | <a id="post-2137489204334506114"></a>**Original MNIST rules** · Cranmer 说明最初只用 Python 的限制及原因。 | — |
| 2026-12-28 | [@MingshuoCai](https://x.com/MingshuoCai/status/2137474439961079872) | 结果 | <a id="post-2137474439961079872"></a>**Traffic light control** · 交通灯仿真中，短规则优于初始方案，但和调过的定时器差距很小。 | — |
| 2026-12-30 | [@mylanyuer](https://x.com/mylanyuer/status/2138126863172247586) | 展示 | <a id="post-2138126863172247586"></a>**Neon MuJoCo replication** · 作者报告自建 MuJoCo 五任务程序在新种子上通过 993/1,000 次。 | — |
| 2026-12-28 | [@pmarreck](https://x.com/pmarreck/status/2137345226050084890) | 展示 | <a id="post-2137345226050084890"></a>**MNIST in x86-64** · 给出 x86-64 机器码实现及作者自己的运行开销比较。 | — |
| 2026-12-29 | [@PrateekVJoshi](https://x.com/PrateekVJoshi/status/2137722802421842348) | 展示 | <a id="post-2137722802421842348"></a>**Digit encoding** · 展示短十六进制模型，比较长度时需检查解码器是否计入。 | — |
| 2026-12-27 | [@SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137307196853739661) | 展示 | <a id="post-2137307196853739661"></a>**MNIST 147 bytes** · 发布一版更短的 NumPy 手写数字分类器。 | — |
| 2026-12-28 | [@SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137352725448818863) | 结果 | <a id="post-2137352725448818863"></a>**Digit variants** · 比较两个计入权重的短分类器。 | — |
| 2026-12-28 | [@SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137418730401599770) | 结果 | <a id="post-2137418730401599770"></a>**Digit size comparison** · 同一数字测试集上比较更多源码长度。 | — |
| 2026-12-28 | [@SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137422133123063925) | 展示 | <a id="post-2137422133123063925"></a>**Jelly classifier** · 展示一版含拟合数据的 Jelly 实现。 | — |
| 2026-12-28 | [@SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137431230404755893) | 方法 | <a id="post-2137431230404755893"></a>**Digit split** · 说明评分与拟合时所用数据。 | — |
| 2026-12-28 | [@SolsticeEm73365](https://x.com/SolsticeEm73365/status/2137521440400249322) | 方法 | <a id="post-2137521440400249322"></a>**Digit feature model** · 拆解固定图像特征与紧凑类别权重。 | — |
| 2026-12-28 | [@tmuskal](https://x.com/tmuskal/status/2137352142776119404) | 展示 | <a id="post-2137352142776119404"></a>**Seven-segment digit conversion** · 冻结原始分类器权重，另外学习七段显示编码。 | — |
| 2026-12-30 | [@Trinkle23897](https://x.com/Trinkle23897/status/2138156935421755597) | 汇总 | <a id="post-2138156935421755597"></a>**Solved JEPA roundup** · 第一轮汇总六位参与者的尝试，复测使用作者自建环境。 | — |
| 2026-12-30 | [@Trinkle23897](https://x.com/Trinkle23897/status/2138187184964256041) | 汇总 | <a id="post-2138187184964256041"></a>**Solved JEPA addendum** · 补录三项挑战提交。不同人的仿真和初始条件并不统一。 | — |
| 2026-12-28 | [@wangyenjen](https://x.com/wangyenjen/status/2137519864122359994) | 展示 | <a id="post-2137519864122359994"></a>**Jelly digits** · 以标准 MNIST 测试集评估短程序。 | — |
| 2026-12-28 | [@yibo_02](https://x.com/yibo_02/status/2137397448003690606) | 展示 | <a id="post-2137397448003690606"></a>**Compact protein model** · 作者展示紧凑生物预测程序并提及两项早期挑战。 | — |
| 2026-12-29 | [@ziang_cao](https://x.com/ziang_cao/status/2137888749824639213) | 展示 | <a id="post-2137888749824639213"></a>**Moving JEPA letters** · 在两个旋转平台上移动字母，考察静态场景假设。 | — |
| 2026-12-28 | [@zsakib_](https://x.com/zsakib_/status/2137682189672448412) | 展示 | <a id="post-2137682189672448412"></a>**Compact face detector** · 由数字分类讨论延伸到短程序人脸检测。 | — |

<a id="evaluation"></a>

## 08 · 基准、复现与评测

| UTC 日期 | 原帖 | 类型 | 项目与证据 | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-26 | [@gamccarthy](https://x.com/gamccarthy/status/2136954864144105604) | 基线 | <a id="post-2136954864144105604"></a>**PyBot baseline** · 读者建议将公开的规则聊天程序作为对照。 | [huggingface/pybot](https://github.com/huggingface/pybot) |
| 2026-12-26 | [@Trinkle23897](https://x.com/Trinkle23897/status/2136948086408921100) | 结果 | <a id="post-2136948086408921100"></a>**PyBot comparison** · 报告以模型评分改写聊天程序的实验，链接对应公开基线。 | [huggingface/pybot](https://github.com/huggingface/pybot) |
| 2026-12-28 | [@UnitreeRobotics](https://x.com/UnitreeRobotics/status/2137506962111955271) | 基线 | <a id="post-2137506962111955271"></a>**Unitree Dex5-S baseline** · 宇树发布转笔任务和基线，后续短程序与其分开登记。 | [unitreerobotics/unitree_dex5s_pen_spin](https://github.com/unitreerobotics/unitree_dex5s_pen_spin) |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137792253796175998) | 挑战 | <a id="post-2137792253796175998"></a>**Solved JEPA challenge** · 提出五项操作挑战，给出共享代码体积目标。 | — |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137818220208046514) | 背景 | <a id="post-2137818220208046514"></a>**Solved JEPA evaluation** · 建议随机化位置并分离开发与测试种子，避免策略记住少数开局。 | — |
| 2026-12-29 | [@ZenghaoTang](https://x.com/ZenghaoTang/status/2137949095679443322) | 结果 | <a id="post-2137949095679443322"></a>**JEPA held-out trials** · 作者报告 4,868 字节策略在 1,000 次留出试验中失败两次。 | — |

<a id="limits"></a>

## 09 · 局限、反例与负结果

| UTC 日期 | 原帖 | 类型 | 项目与证据 | GitHub |
| --- | --- | --- | --- | --- |
| 2026-12-29 | [@LambdaDeltaAlph](https://x.com/LambdaDeltaAlph/status/2137801826598842534) | 质疑 | <a id="post-2137801826598842534"></a>**Pen transfer** · 读者质疑周期控制器在真实接触变化下的鲁棒性。 | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-29 | [@Trinkle23897](https://x.com/Trinkle23897/status/2137798350317752382) | 限制 | <a id="post-2137798350317752382"></a>**Pen thickness** · 区分直接测试加粗的仿真笔和针对加粗条件再调参。 | [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) |
| 2026-12-29 | [@sharpricha65871](https://x.com/sharpricha65871/status/2138000745651904853) | 限制 | <a id="post-2138000745651904853"></a>**SO-101 availability** · 作者当时只宣布计划开源，关联仓库提供研究记录。 | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-29 | [@sharpricha65871](https://x.com/sharpricha65871/status/2138002080921161980) | 限制 | <a id="post-2138002080921161980"></a>**SO-101 perception and tuning** · 作者确认视觉分类器用了人工标注的真机腕部图像，并进行了实机调参。 | [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) |
| 2026-12-30 | [@WWWWzy3](https://x.com/WWWWzy3/status/2138188138774458509) | 限制 | <a id="post-2138188138774458509"></a>**JEPA without yaw** · 报告 24 种起始顺序与 16 种布局，测试未增加偏航扰动。 | [ZhiyaoWen999/intact-zero-5kb](https://github.com/ZhiyaoWen999/intact-zero-5kb) |
| 2026-12-29 | [@XiaoyuW9401147](https://x.com/XiaoyuW9401147/status/2137827919502442714) | 限制 | <a id="post-2137827919502442714"></a>**Coverage check** · 回应质量指标疑问并补充覆盖率比较。 | [a-little-hoof/beating-neural-nets-in-generation](https://github.com/a-little-hoof/beating-neural-nets-in-generation) |
| 2026-12-30 | [@brianmuen](https://x.com/brianmuen/status/2138197753528254863) | 限制 | <a id="post-2138197753528254863"></a>**2265 generalization** · 将初始朝向从 ±37° 扩大到 ±60° 后，同一程序在部分任务上的表现下降。 | [brian-muen/2265](https://github.com/brian-muen/2265) |
| 2026-12-30 | [@YuxiXiaohenry](https://x.com/YuxiXiaohenry/status/2138094156035588446) | 限制 | <a id="post-2138094156035588446"></a>**Scene-specific encoding** · 说明程序所表示的几何信息和单场景局限。 | [henry123-boy/heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field) |
| 2026-05-12 | [@unifiedenergy11](https://x.com/unifiedenergy11/status/2054197597032546454) | 背景 | <a id="post-2054197597032546454"></a>**ImageNet fork history** · 初始分支只增加文档，尚未修改模型行为。 | [jacksonjp0311-gif/hl-imagenet](https://github.com/jacksonjp0311-gif/hl-imagenet) |
| 2026-05-13 | [@unifiedenergy11](https://x.com/unifiedenergy11/status/2054537333412712515) | 结果 | <a id="post-2054537333412712515"></a>**HL ImageNet fork** · 改进分支作者给出新一轮实验和文档。 | [jacksonjp0311-gif/hl-imagenet](https://github.com/jacksonjp0311-gif/hl-imagenet) |
| 2026-12-30 | [@ShuaizhiC54843](https://x.com/ShuaizhiC54843/status/2138211236999512437) | 发布 | <a id="post-2138211236999512437"></a>**Heuristic Learning Experiments** · 汇总灵巧操作、运动控制、多智能体运输、规划和推理等实验。 | [koriyoshi2041/heuristic-learning-experiments](https://github.com/koriyoshi2041/heuristic-learning-experiments) |
| 2026-12-29 | [@meiotoufa](https://x.com/meiotoufa/status/2137896810425532590) | 限制 | <a id="post-2137896810425532590"></a>**Table tennis split** · 935 次尝试复用 187 个球，早期划分曾暴露部分测试球，不能当作完全盲测。 | [meiotoufa/tiny-return](https://github.com/meiotoufa/tiny-return) |
| 2026-12-29 | [@neelahuja123](https://x.com/neelahuja123/status/2137975408578482280) | 发布 | <a id="post-2137975408578482280"></a>**Tiny 2048** · 首批对局全部达到目标，仓库还报告第二批有一次失败。 | [neelTheCoder/tiny-2048](https://github.com/neelTheCoder/tiny-2048) |
| 2026-12-29 | [@neelahuja123](https://x.com/neelahuja123/status/2137975411904807367) | 材料 | <a id="post-2137975411904807367"></a>**Tiny 2048 search** · 解释搜索启发式并给出源码。 | [neelTheCoder/tiny-2048](https://github.com/neelTheCoder/tiny-2048) |
| 2026-05-12 | [@learningPikachu](https://x.com/learningPikachu/status/2054186951616397583) | 更正 | <a id="post-2054186951616397583"></a>**HL ImageNet correction** · 撤回早期过强表述，提醒读者该探索无法作为标准 ImageNet 成绩。 | [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) |
| 2026-05-12 | [@learningPikachu](https://x.com/learningPikachu/status/2054189494207693244) | 更正 | <a id="post-2054189494207693244"></a>**ImageNet scope** · 作者解释撤回探索性结论的原因。 | [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) |
| 2026-05-25 | [@learningPikachu](https://x.com/learningPikachu/status/2058748470299619503) | 结果 | <a id="post-2058748470299619503"></a>**Tiny ImageNet phase 2** · 第二轮实验分开观察训练集拟合和规则迁移。 | [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) |
| 2026-05-25 | [@learningPikachu](https://x.com/learningPikachu/status/2058756052162609601) | 限制 | <a id="post-2058756052162609601"></a>**Rule complexity** · 作者建议约束规则复杂度以限制过拟合。 | [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) |
| 2026-05-25 | [@learningPikachu](https://x.com/learningPikachu/status/2058756236523262047) | 材料 | <a id="post-2058756236523262047"></a>**ImageNet logs** · 附第二阶段报告、日志与复现笔记。 | [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) |
| 2026-05-25 | [@Trinkle23897](https://x.com/Trinkle23897/status/2058754170241585639) | 背景 | <a id="post-2058754170241585639"></a>**Code complexity** · 翁家翌建议对规则复杂度施加限制。 | [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) |
| 2026-12-27 | [@AlanJiaqiChen](https://x.com/AlanJiaqiChen/status/2136990316372844676) | 质疑 | <a id="post-2136990316372844676"></a>**Go program analysis** · 分析棋盘大小如何改变原模型与第一版围棋程序之间的比较。 | — |
| 2026-12-29 | [@cheng_zhenglin](https://x.com/cheng_zhenglin/status/2137875146916655169) | 限制 | <a id="post-2137875146916655169"></a>**Cheng release status** · 作者说明已分享程序，这条回复未附仓库地址或完整评估器。 | — |
| 2026-12-30 | [@lengtx20](https://x.com/lengtx20/status/2138098349299384686) | 限制 | <a id="post-2138098349299384686"></a>**Cube controller limitations** · 讨论高维搜索结果被写入规则后可能存在的记忆现象。 | — |
| 2026-12-28 | [@LotusDecoder](https://x.com/LotusDecoder/status/2137434448136430075) | 限制 | <a id="post-2137434448136430075"></a>**Speech error analysis** · 探查紧凑语音指令模型的错误。 | — |
| 2026-12-27 | [@unixpickle](https://x.com/unixpickle/status/2137033105533739253) | 质疑 | <a id="post-2137033105533739253"></a>**Search versus discovery** · 质疑搜索既有算法与发现新算法在结果中各占多少。 | — |
| 2026-12-30 | [@VectorWang2](https://x.com/VectorWang2/status/2138067827688910994) | 限制 | <a id="post-2138067827688910994"></a>**Online Heuristic Learning latency** · 作者指出上述一次实机演示用时约半小时。 | — |
| 2026-12-30 | [@wtinchn773733](https://x.com/wtinchn773733/status/2138194206976008343) | 质疑 | <a id="post-2138194206976008343"></a>**JEPA replication critique** · 质疑颜色阈值、固定标定假设与压缩方式，提示复查计量范围。 | — |
| 2026-12-29 | [@YitingChen07](https://x.com/YitingChen07/status/2137844493449642312) | 质疑 | <a id="post-2137844493449642312"></a>**Dex5-S transfer challenge** · 质疑短转笔程序能否不经实机适配完成迁移。 | — |
| 2026-12-30 | [@YitingChen07](https://x.com/YitingChen07/status/2138165814343721454) | 质疑 | <a id="post-2138165814343721454"></a>**Cube transfer caveat** · 指出物体能否掉出手掌会影响反馈需求与迁移难度。 | — |

<a id="topics"></a>

## 按原领域查找帖子

<a id="origins"></a>

**源头工作与参考环境 · 4**

- [Online updates](#post-2138031368449986759) · [Search versus discovery](#post-2137033105533739253) · [Beating Neural Nets with Code](#post-2136741783677829219)
- [Learning Beyond Gradients](#post-2052596837547495549)

<a id="manipulation"></a>

**双臂操作与五任务挑战 · 29**

- [2265 generalization](#post-2138197753528254863) · [JEPA replication critique](#post-2138194206976008343) · [JEPA without yaw](#post-2138188138774458509)
- [Solved JEPA addendum](#post-2138187184964256041) · [Solved JEPA roundup](#post-2138156935421755597) · [Neon MuJoCo replication](#post-2138126863172247586)
- [Intact Zero HL](#post-2137975218140479567) · [Task logs](#post-2137950356445556751) · [JEPA held-out trials](#post-2137949095679443322)
- [Code to JEPA without NN](#post-2137948968050975193) · [Intact Zero 5KB](#post-2137923732312338530) · [2265 evaluation](#post-2137909983962341675)
- [2265 source](#post-2137909981793927238) · [2265](#post-2137909978983747622) · [myjepa](#post-2137904726234841173)
- [Moving JEPA letters](#post-2137888749824639213) · [Cheng release status](#post-2137875146916655169) · [Jiaxin Deng’s five tasks](#post-2137864788151808078)
- [JEPA size clarification](#post-2137851278718022025) · [Code Solve JEPA project page](#post-2137851074891616600) · [Code Solve JEPA](#post-2137851072702255502)
- [JEPA 4287-byte demo](#post-2137850813922070931) · [JEPA compact policy](#post-2137841881212150237) · [5kb-robot evaluation](#post-2137836419649585368)
- [5kb-robot](#post-2137836300619370619) · [Solved JEPA evaluation](#post-2137818220208046514) · [Five tasks in MuJoCo](#post-2137816504498590143)
- [code2jepa](#post-2137812814526099468) · [Solved JEPA challenge](#post-2137792253796175998)

**机器人程序、仿真与真机 · 24**

- [SO-101 simulation regression](#post-2138202965991473604) · [Human input on SO-101](#post-2138196527969607954) · [SO-101 calibration](#post-2138196092932284611)
- [Code-Only-as-Policy](#post-2138119916725363059) · [Washer demo](#post-2138118463508168751) · [Berkeley Agentic Robotics Toolkit](#post-2138079676275044521)
- [Agentic Data Curation](#post-2138079673976508763) · [ARISE refinement loop](#post-2138079672307212475) · [ARISE](#post-2138079670637940921)
- [Online Heuristic Learning latency](#post-2138067827688910994) · [Online Heuristic Learning](#post-2138065188083339317) · [Peg insertion](#post-2138003573979971922)
- [SO-101 perception and tuning](#post-2138002080921161980) · [Robotics at Home](#post-2138000799385137497) · [SO-101 availability](#post-2138000745651904853)
- [SO-101 bar transfer](#post-2137955909754331355) · [SO-101 ring stacking](#post-2137955659266261056) · [SO-101 bar transfer](#post-2137955092813005272)
- [Table tennis evidence](#post-2137907390301503522) · [Table tennis split](#post-2137896810425532590) · [Robot table tennis](#post-2137896805451100438)
- [Pixel Code Policy](#post-2136867099578687493) · [Pixel Code Policy](#post-2136866111350038908) · [GraspByCode](#post-2125513194894750028)

<a id="control"></a>

**灵巧手、步态与运动控制 · 23**

- [Cube transfer caveat](#post-2138165814343721454) · [Cube controller limitations](#post-2138098349299384686) · [Cube controller size](#post-2138098347760115882)
- [Physical cube reorientation](#post-2138098344660754743) · [G1 source](#post-2138003846274392297) · [G1 locomotion](#post-2138002034632856012)
- [Pen spinning demo](#post-2137950119354134598) · [Wuji dice timing](#post-2137865892407246914) · [Wuji finger feedback](#post-2137859232645157054)
- [Wuji Hand](#post-2137858501645148417) · [Dex5-S transfer challenge](#post-2137844493449642312) · [Pen spinning replication](#post-2137805345745752381)
- [Pen transfer](#post-2137801826598842534) · [Pen thickness](#post-2137798350317752382) · [Pen development](#post-2137797626754109469)
- [Co-retargeting](#post-2137793887901225202) · [Dex5s reproduction](#post-2137790806480290032) · [Dex5s pen spinning](#post-2137789994047852852)
- [Revo3 sensitivity](#post-2137641353094082644) · [Unitree Dex5-S baseline](#post-2137506962111955271) · [Traffic light control](#post-2137474439961079872)
- [Revo3 source](#post-2137320362614620582) · [Revo3 rotation](#post-2137312305897746728)

**评测、审计与失败分析 · 1**

- [Heuristic Learning Experiments](#post-2138211236999512437)

<a id="vision"></a>

**视觉、生成与图形学 · 22**

- [Scene-specific encoding](#post-2138094156035588446) · [Scene compression](#post-2138083000248397902) · [Voxel constraint](#post-2138071857920352545)
- [Code field sources](#post-2138040042321023103) · [Heuristic code fields](#post-2138040038772662619) · [Voxel and point tasks](#post-2138029247583473830)
- [Coverage check](#post-2137827919502442714) · [Generation source](#post-2137818238243467651) · [Image generation](#post-2137818236578406508)
- [Compact face detector](#post-2137682189672448412) · [Computational graphics](#post-2137579905693135005) · [CIFAR-100 implementations](#post-2137076470451495129)
- [CIFAR-100 without imports](#post-2137075352849789240) · [CIFAR-100 program size](#post-2136751578006909082) · [ImageNet logs](#post-2058756236523262047)
- [Rule complexity](#post-2058756052162609601) · [Code complexity](#post-2058754170241585639) · [Tiny ImageNet phase 2](#post-2058748470299619503)
- [HL ImageNet fork](#post-2054537333412712515) · [ImageNet fork history](#post-2054197597032546454) · [ImageNet scope](#post-2054189494207693244)
- [HL ImageNet correction](#post-2054186951616397583)

<a id="language"></a>

**语言、音频与文档处理 · 9**

- [Micro LangID browser test](#post-2137525430764945507) · [Micro LangID](#post-2137525329367589094) · [Speech input](#post-2137434551811015070)
- [Speech error analysis](#post-2137434448136430075) · [Speech Commands timing](#post-2137434392440287653) · [Speech Commands evaluation](#post-2137430865584238683)
- [Speech Commands](#post-2137430681869492327) · [PyBot baseline](#post-2136954864144105604) · [PyBot comparison](#post-2136948086408921100)

<a id="games"></a>

**游戏、谜题与推理 · 7**

- [Tiny 2048 search](#post-2137975411904807367) · [Tiny 2048](#post-2137975408578482280) · [Atari demo](#post-2137950245132615684)
- [Go control proposal](#post-2137249854938403273) · [Go program analysis](#post-2136990316372844676) · [VizDoom source](#post-2053287536852910260)
- [VizDoom D3 Battle](#post-2053284496116703620)

<a id="science"></a>

**科学计算、表格预测与优化 · 8**

- [Life.zip](#post-2137397696864342398) · [Compact protein model](#post-2137397448003690606) · [Fluid control follow-up](#post-2064623617783066697)
- [Flow control notes](#post-2056412307614290146) · [Flow transfer](#post-2056412223329669168) · [Flow control rules](#post-2056412100180750641)
- [Flow control baselines](#post-2056411926016528394) · [Fluid dynamics control](#post-2056411691026354654)

<a id="tools"></a>

**智能体迭代与开发工具 · 1**

- [RHO and Agent Kits](#post-2137367710942273663)

<a id="compact"></a>

**短程序及其衍生实现 · 23**

- [Digit encoding](#post-2137722802421842348) · [Digit compression](#post-2137703007429263416) · [C++ digit ports](#post-2137631575751925765)
- [Executable digit model](#post-2137522356298109066) · [Digit feature model](#post-2137521440400249322) · [Jelly digits](#post-2137519864122359994)
- [Original MNIST rules](#post-2137489204334506114) · [Jelly weight refit](#post-2137479677950230959) · [Jelly digit predictor](#post-2137479075799208140)
- [Digit formula walkthrough](#post-2137449189445689497) · [Digit split](#post-2137431230404755893) · [Jelly classifier](#post-2137422133123063925)
- [Digit size comparison](#post-2137418730401599770) · [MNIST in Jelly](#post-2137360517400588661) · [Digit variants](#post-2137352725448818863)
- [Seven-segment digit conversion](#post-2137352142776119404) · [MNIST 143 bytes](#post-2137349464503271766) · [PyLab MNIST](#post-2137349217542668606)
- [MNIST in x86-64](#post-2137345226050084890) · [PyLab digit experiment](#post-2137325525714759845) · [MNIST 147 bytes](#post-2137307196853739661)
- [Earlier MNIST experiment](#post-2137287719919190290) · [Tiny MNIST](#post-2137236204248764563)

<a id="limited"></a>

**发布预告与边界案例 · 2**

- [Self-rewriting](#post-2137933682094575866) · [WISP](#post-2137930812150743469)
