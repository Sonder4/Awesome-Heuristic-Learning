# 明确以 HL 介绍的项目

[首页](../README.zh-CN.md) · [English](hl.md) · [GitHub 目录](projects.zh-CN.md) · [X](posts.zh-CN.md) · [论文](papers.zh-CN.md) · [筛选方法](METHOD.md)

**87 个仓库**，按实际发布的材料分类。名称只是查找依据。有的仓库提供完整的改写过程，有的只有策略、协议或计划。完整目录还包含使用其他术语的关联实验。

[实现 (50)](#code) · [工具 (23)](#tool) · [报告 (3)](#report) · [协议 (2)](#protocol) · [待发布 (3)](#plan) · [分析 (6)](#audit)

<a id="code"></a>

## 实现

| 项目 | 领域 | 看什么 | 核查入口 |
| --- | --- | --- | --- |
| [Trinkle23897/learning-beyond-gradients](https://github.com/Trinkle23897/learning-beyond-gradients) | [源头工作与参考环境](projects.zh-CN.md#origins) | 通过 Atari、MuJoCo 和 ViZDoom 示例解释 HL 的迭代过程，以及每轮保留什么。 | [2026-12-28](https://github.com/Trinkle23897/learning-beyond-gradients/blob/7cff1ca13f6e41c63ac283e3c4ba5c10cb850b15/learning-beyond-gradient.en.md) |
| [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) | [源头工作与参考环境](projects.zh-CN.md#origins) | 将实验扩展到图像分类、围棋和手内操作。搜索成本与最终程序大小要分开看。 | [2026-12-29](https://github.com/Trinkle23897/beating-neural-nets/blob/bbf62bc062c414a93d293769867ca0a9adfae2ae/REPRODUCE.md) |
| [CoreSheep/code-to-jepa-without-nn](https://github.com/CoreSheep/code-to-jepa-without-nn) | [双臂操作与五任务挑战](projects.zh-CN.md#manipulation) | 六项机器人仿真与一项 Atari。四项每回合只看一帧，字母纠偏会再次检测移动。 | [2026-12-30](https://github.com/CoreSheep/code-to-jepa-without-nn/blob/e6274b329c6c2e7073f85ddfd0fd0b80de98ec02/REPRODUCE.md) |
| [copula-lab/intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) | [双臂操作与五任务挑战](projects.zh-CN.md#manipulation) | 五项接触式 MuJoCo 任务。主策略读取物体位姿和关节状态，另有 RGB 实验。 | [2026-12-30](https://github.com/copula-lab/intact-zero-hl/blob/220c9d79ebeed0d71e7586128f36a83a58465a45/sim/policy.py) |
| [HHFBM/jepa-hl](https://github.com/HHFBM/jepa-hl) | [双臂操作与五任务挑战](projects.zh-CN.md#manipulation) | 用相同初始条件比较两版策略，通过颜色归一化和重试逻辑应对相机增益变化。 | [2026-12-29](https://github.com/HHFBM/jepa-hl/blob/090defc19af493f9e28f71e0b68d6b7ea2cd863d/policy_readable.py) |
| [LIHUA919/piper-heuristics](https://github.com/LIHUA919/piper-heuristics) | [双臂操作与五任务挑战](projects.zh-CN.md#manipulation) | 双 PiPER 直接读仿真状态。物体被推走后，评估器撤销之前的抓取得分。 | [2026-12-30](https://github.com/LIHUA919/piper-heuristics/blob/ef6c4ae88a89514ee3686ba79dee8634691d3392/sim/policy.py) |
| [hrm-666/heuristic-piper](https://github.com/hrm-666/heuristic-piper) | [双臂操作与五任务挑战](projects.zh-CN.md#manipulation) | 双 PiPER 在 Isaac Sim 中使用 RGB-D 和关节反馈，仿真器与代码预算均有别于多数实现。 | [2026-12-29](https://github.com/hrm-666/heuristic-piper/blob/caa3709d4880ed2083079cb6f7c870692df674a1/policy.py) |
| [PzMNo1/solved-jepa-4plus1-hl](https://github.com/PzMNo1/solved-jepa-4plus1-hl) | [双臂操作与五任务挑战](projects.zh-CN.md#manipulation) | 沿用 Copula 的任务重建与接触判定，策略可读取物体状态和目标。 | [2026-12-30](https://github.com/PzMNo1/solved-jepa-4plus1-hl/blob/5a00756bd0161f524bd21f2a29b2ae99c5649360/RESULTS.md) |
| [DrErwin/heuristic-jepa-3d](https://github.com/DrErwin/heuristic-jepa-3d) | [双臂操作与五任务挑战](projects.zh-CN.md#manipulation) | 对比彩色字母策略与更大的视觉原型方案，另测未见单词和字体。 | [2026-12-30](https://github.com/DrErwin/heuristic-jepa-3d/tree/853ad169aab6ade81a75749ee9ff09e9aecff7a8/mj_demo) |
| [yokipan77-gif/heuristic-learning-practice](https://github.com/yokipan77-gif/heuristic-learning-practice) | [双臂操作与五任务挑战](projects.zh-CN.md#manipulation) | 分开提供五段策略，涵盖魔方求解和视觉引导操作。主要材料是控制器源码。 | [2026-12-29](https://github.com/yokipan77-gif/heuristic-learning-practice/tree/3be9daad88860f23cbe2cc01988bafdc5882e1ae/slices) |
| [zirui/evocode](https://github.com/zirui/evocode) | [双臂操作与五任务挑战](projects.zh-CN.md#manipulation) | 按开发集反馈修改程序，包含双帧字母摆放及独立的数字生成任务。 | [2026-12-30](https://github.com/zirui/evocode/tree/40d7a94ca043237208373d194be26032eb807c36/solve_jepa) |
| [yusenthebot/GraspByCode](https://github.com/yusenthebot/GraspByCode) | [机器人程序、仿真与真机](projects.zh-CN.md#robotics) | AgileX NERO 用腕部 RGB-D 抓取。分清试验间的规则编辑与每次抓取后的 LinUCB 排序。 | [2026-12-30](https://github.com/yusenthebot/GraspByCode/blob/ebdc0f6c91a42e4d35952a57df42e5c37912d294/docs/heuristic-learning.md) |
| [tonyzhu163/robodojo-hl](https://github.com/tonyzhu163/robodojo-hl) | [机器人程序、仿真与真机](projects.zh-CN.md#robotics) | 42 项任务共用头部 RGB 与语言策略，开发集和验证集出现明显落差。 | [2026-12-30](https://github.com/tonyzhu163/robodojo-hl/blob/7a35322f2884124e7aa619f791bb04068c12124c/official/RGBCode/policy.py) |
| [WeiminWu2000/RUA-Rule](https://github.com/WeiminWu2000/RUA-Rule) | [机器人程序、仿真与真机](projects.zh-CN.md#robotics) | RUABench Panda 控制器公开了两个开发初始场景的录像，尚无配对的全套任务比较。 | [2026-12-29](https://github.com/WeiminWu2000/RUA-Rule/blob/43c4edcedcba06729926c448d9ddf9ee2ff8bf6d/rulerua/policy.py) |
| [study-overflow/Robotics-Final-HeuristicAirhockey](https://github.com/study-overflow/Robotics-Final-HeuristicAirhockey) | [机器人程序、仿真与真机](projects.zh-CN.md#robotics) | 编码智能体迭代三自由度平面机械臂的气垫球进攻策略。 | [2026-07-02](https://github.com/study-overflow/Robotics-Final-HeuristicAirhockey/tree/2bd51cd08927dbf120f606d974861609e8b5ed28/hl_benchmark) |
| [DavidLXu/revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning) | [灵巧手、步态与运动控制](projects.zh-CN.md#control) | 仿真 Revo3 灵巧手按时间驱动球体转动，短表达式内含逐关节参数。 | [2026-12-27](https://github.com/DavidLXu/revo3-heuristic-learning/blob/02a6f6889383f280f6ab8ff1b3fbbaef496f2983/minimal.py) |
| [DavidLXu/g1-heuristic-learning](https://github.com/DavidLXu/g1-heuristic-learning) | [灵巧手、步态与运动控制](projects.zh-CN.md#control) | MuJoCo 中的 G1 行走控制，用状态反馈改变速度和方向。 | [2026-12-29](https://github.com/DavidLXu/g1-heuristic-learning/blob/5f46cce8d5ef7f24faa5c3469204b6073acebc75/minimal.py) |
| [abenoharukas/dex-piano](https://github.com/abenoharukas/dex-piano) | [灵巧手、步态与运动控制](projects.zh-CN.md#control) | 为仿真 Dex5-S 双手规划按键，用钢琴模型核对触键事件。 | [2026-12-30](https://github.com/abenoharukas/dex-piano/blob/5370515f0420ea0436735ca8cb0e9087dcc5b2c7/src/pianist_policy.py) |
| [MineSunshineone/elf3-heuristic-learning](https://github.com/MineSunshineone/elf3-heuristic-learning) | [灵巧手、步态与运动控制](projects.zh-CN.md#control) | 根据 IMU 和关节读数控制 ELF3 行走，实机视频中有人扶持。 | [2026-12-30](https://github.com/MineSunshineone/elf3-heuristic-learning/tree/faccdd84fc9f02d219c40d15a6d1533c262bc2fa/policy) |
| [skywalkertzh/agent-humanoid-retargeter](https://github.com/skywalkertzh/agent-humanoid-retargeter) | [灵巧手、步态与运动控制](projects.zh-CN.md#control) | 记录将 LAFAN1 动作映射到 G1 的求解器迭代，分开评估开发片段和未见步态。 | [2026-12-28](https://github.com/skywalkertzh/agent-humanoid-retargeter/blob/44f03d466a5478e0723f292db66b74b86e46e9c8/history.jsonl) |
| [fxxie2/cbwbt_blog](https://github.com/fxxie2/cbwbt_blog) | [灵巧手、步态与运动控制](projects.zh-CN.md#control) | 结合接触规划与平衡规则完成智元 X2 仿真跟踪，同时提供部署接口。 | [2026-12-30](https://github.com/fxxie2/cbwbt_blog/tree/c29d0765c2f0b531aa83bc6556a1b44fc08a675e/code) |
| [ottoctrl/zero-nn-humanoid](https://github.com/ottoctrl/zero-nn-humanoid) | [灵巧手、步态与运动控制](projects.zh-CN.md#control) | 分析式 G1 行走与跌倒恢复控制，另含 Gymnasium 控制任务。 | [2026-12-29](https://github.com/ottoctrl/zero-nn-humanoid/tree/86726ac1c7bb0800e167e36335677295d4e6c6f1/g1_hl) |
| [Huy-Quang-Dao/codeTrack](https://github.com/Huy-Quang-Dao/codeTrack) | [灵巧手、步态与运动控制](projects.zh-CN.md#control) | 在仿真中迭代 G1 动作跟踪反馈律，实机演示的起止站立由另一套学习策略处理。 | [2026-12-30](https://github.com/Huy-Quang-Dao/codeTrack/blob/d8d49ca71bb942029c98166ef3deeb31d15816c5/docs/balance_readable.cpp) |
| [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) | [视觉、生成与图形学](projects.zh-CN.md#vision) | Tiny ImageNet 规则分类实验，第二阶段报告了增加规则后的训练与验证落差。 | [2026-05-25](https://github.com/xisen-w/hl-imagenet/blob/64cf016273a511edf1b89a8620b2c9dc996c7b11/docs/phase2/blog.md) |
| [shentonyan/heuristic-learning-imagenet](https://github.com/shentonyan/heuristic-learning-imagenet) | [视觉、生成与图形学](projects.zh-CN.md#vision) | 扩展翁家翌的 ImageNet 流程，提供归档结果和重放说明。 | [2026-12-28](https://github.com/shentonyan/heuristic-learning-imagenet/blob/28f47124797c680a9e138b79ab47244974a40ccc/REPRODUCE.md) |
| [SnowingFox/flashface-numpy](https://github.com/SnowingFox/flashface-numpy) | [视觉、生成与图形学](projects.zh-CN.md#vision) | NumPy 人脸识别，公开评估协议，需关注参考图像的使用方式。 | [2026-12-30](https://github.com/SnowingFox/flashface-numpy/blob/7e59c8af3df0c6a878aa13664cce20ab08b3b1e4/PROTOCOL.md) |
| [jiangyinzuo/code-golf](https://github.com/jiangyinzuo/code-golf) | [视觉、生成与图形学](projects.zh-CN.md#vision) | 用内嵌参数的小程序对 Quick, Draw! 简笔画分类。 | [2026-12-29](https://github.com/jiangyinzuo/code-golf/tree/6a4f32d44653e9e044eaee1de31e342ec53af34d/quickdraw-doodles) |
| [Saidgurbuz/table-extract-hl](https://github.com/Saidgurbuz/table-extract-hl) | [语言、音频与文档处理](projects.zh-CN.md#language) | 用几何规则和拟合树恢复表格网格及合并单元格，树参数属于方案的一部分。 | [2026-12-28](https://github.com/Saidgurbuz/table-extract-hl/tree/4b3fe55fdae278868ec80ceccefa34ce51d52c38/table_extract_hl) |
| [sragnarsson/pdf2epub-hl](https://github.com/sragnarsson/pdf2epub-hl) | [语言、音频与文档处理](projects.zh-CN.md#language) | 为 PDF 转 EPUB 搜索版式规则，保留开发中的取舍记录。 | [2026-12-30](https://github.com/sragnarsson/pdf2epub-hl/tree/388cd4c18d25cc76552ebc34251096b1ce06a931/policy) |
| [lyra-one/hl-webxtract](https://github.com/lyra-one/hl-webxtract) | [语言、音频与文档处理](projects.zh-CN.md#language) | 迭代浏览器端正文和文档元数据抽取规则。 | [2026-12-30](https://github.com/lyra-one/hl-webxtract/tree/ca08c97d28159acc0e7edece7bfacc7008bb3fe8/src) |
| [Zhuohao-Li/hl-agi](https://github.com/Zhuohao-Li/hl-agi) | [语言、音频与文档处理](projects.zh-CN.md#language) | 根据失败记录改写策略，语音实验在推理时仍需拟合过的统计模型。 | [2026-12-30](https://github.com/Zhuohao-Li/hl-agi/tree/0cd83d5bedccd590efe5bec782ed4df373aa9e64/experiments) |
| [zpjbtdjm/pong-heuristic-learning](https://github.com/zpjbtdjm/pong-heuristic-learning) | [游戏、谜题与推理](projects.zh-CN.md#games) | 保留多轮智能体改写的 Pong 策略，用评估种子核对适用范围。 | [2026-06-07](https://github.com/zpjbtdjm/pong-heuristic-learning/blob/c81573d573b183f02d9437dadf9b63d886655d2d/eval_policy_archive.py) |
| [Hchnr/XiangqiHL](https://github.com/Hchnr/XiangqiHL) | [游戏、谜题与推理](projects.zh-CN.md#games) | 象棋引擎，包含开发对局、独立裁判和版本筛选。 | [2026-12-30](https://github.com/Hchnr/XiangqiHL/tree/b572003c62d15a84c337da3cbaf96a1e041cb152/arena) |
| [carpenter-h/ARC-HL](https://github.com/carpenter-h/ARC-HL) | [游戏、谜题与推理](projects.zh-CN.md#games) | 为 ARC 搜索能解释样例的程序，ARC-AGI-1 的主要数字针对训练题。 | [2026-12-30](https://github.com/carpenter-h/ARC-HL/tree/8c55b6d9893664e87e9f2d6275b53bc49cfa2b36/arc_heuristic) |
| [Mininglamp-AI/polyphony-arc-3](https://github.com/Mininglamp-AI/polyphony-arc-3) | [游戏、谜题与推理](projects.zh-CN.md#games) | 用语言模型、工具和检查器构建 ARC-AGI-3 启发式系统，运行中仍调用模型。 | [2026-07-06](https://github.com/Mininglamp-AI/polyphony-arc-3/tree/9bb384c25d1bc95501cb08a124af7871c9ea24eb/arc_hs) |
| [hushicai/heuristic-learning-snake](https://github.com/hushicai/heuristic-learning-snake) | [游戏、谜题与推理](projects.zh-CN.md#games) | 贪吃蛇策略与裁判分离，便于逐轮检查。 | [2026-05-09](https://github.com/hushicai/heuristic-learning-snake/blob/23e36b0eb0d155f35f15486c2519143643c166c2/policy.py) |
| [ChesterHsieh/Always_try_to_learn](https://github.com/ChesterHsieh/Always_try_to_learn) | [游戏、谜题与推理](projects.zh-CN.md#games) | 综合学习仓库里的一项 LunarLander-v3 实验，对照规则策略和学习策略。 | [2026-09-30](https://github.com/ChesterHsieh/Always_try_to_learn/blob/d527f13db2c3cbea65f97edf6921d4a570808cbf/README.md) |
| [Luoject/software_as_llm](https://github.com/Luoject/software_as_llm) | [游戏、谜题与推理](projects.zh-CN.md#games) | 智能体迭代月球着陆程序，附 PPO 对照和开发笔记。 | [2026-05-17](https://github.com/Luoject/software_as_llm/blob/91053c6c12282e1c8610f4120afd04ab37bc4a03/HL_and_HS.md) |
| [chchiuleroy/doudizhu-hl](https://github.com/chchiuleroy/doudizhu-hl) | [游戏、谜题与推理](projects.zh-CN.md#games) | 使用相同发牌种子评估斗地主策略，按角色分别统计。 | [2026-11-27](https://github.com/chchiuleroy/doudizhu-hl/blob/e7f18fd9e3129e80e2833547af52d2faafbadbe5/compare.py) |
| [chchiuleroy/thirteen-poker](https://github.com/chchiuleroy/thirteen-poker) | [游戏、谜题与推理](projects.zh-CN.md#games) | 通过模拟牌局评估十三张的牌型排列策略。 | [2026-12-17](https://github.com/chchiuleroy/thirteen-poker/tree/bde4a3bac025def45df1f2e2e008bf29020e8135/sim) |
| [chchiuleroy/darkchess_npc-with-hl](https://github.com/chchiuleroy/darkchess_npc-with-hl) | [游戏、谜题与推理](projects.zh-CN.md#games) | 记录暗棋决策规则演进，含 Python 与浏览器实现。 | [2026-08-06](https://github.com/chchiuleroy/darkchess_npc-with-hl/blob/7d3208feb7dde46a8f88b7f1a16055207d709874/VERSION_LOG.md) |
| [AndyLongest/TetrisAiLab](https://github.com/AndyLongest/TetrisAiLab) | [游戏、谜题与推理](projects.zh-CN.md#games) | 智能体通过回放和失败分析迭代方块游戏策略，另有 DQN 训练分支。 | [2026-05-26](https://github.com/AndyLongest/TetrisAiLab/blob/bd73601cbbd465d84e2ae4c4e354c53115a34c58/docs/HL_MEMORY.md) |
| [LZF1111/hl-rsi-bubble-column](https://github.com/LZF1111/hl-rsi-bubble-column) | [科学计算、表格预测与优化](projects.zh-CN.md#science) | 通过计算流体力学仿真评估鼓泡塔控制程序的改动，并与 SAC 比较。 | [2026-10-16](https://github.com/LZF1111/hl-rsi-bubble-column/tree/85d4f509ed1d269fbc7d3a4776b8217adbea834f/src) |
| [JGong-CatenaryGong/beating-schnet-without-neural-nets](https://github.com/JGong-CatenaryGong/beating-schnet-without-neural-nets) | [科学计算、表格预测与优化](projects.zh-CN.md#science) | 智能体在 QM9 能量预测上搜索程序，最终回归仍依赖拟合系数。 | [2026-12-30](https://github.com/JGong-CatenaryGong/beating-schnet-without-neural-nets/blob/ac3d38422b17661625d6a886a153f0ec47b34fbc/evaluate_snapshot.py) |
| [NJUAgent/Heuristic-Learning-Tabular](https://github.com/NJUAgent/Heuristic-Learning-Tabular) | [科学计算、表格预测与优化](projects.zh-CN.md#science) | 表格欺诈预测采用符号表达式，其中一条蒸馏路线使用神经教师模型。 | [2026-12-28](https://github.com/NJUAgent/Heuristic-Learning-Tabular/blob/15103b96bc80495245ba436435323a14a2595aaa/symbolic_full.py) |
| [MPU-Li-OmicsLab/medical-heuristic-learning](https://github.com/MPU-Li-OmicsLab/medical-heuristic-learning) | [科学计算、表格预测与优化](projects.zh-CN.md#science) | 研究类别不平衡下的可解释分类规则，未由此推断临床可用性。 | [2026-12-24](https://github.com/MPU-Li-OmicsLab/medical-heuristic-learning/blob/ab7f2913fe3f54d292afa7c16b1f808dc4936ec2/example_inference.py) |
| [ZeroDevi1/HL-ECG](https://github.com/ZeroDevi1/HL-ECG) | [科学计算、表格预测与优化](projects.zh-CN.md#science) | 以心搏模板和岭回归研究心电标签预测，发布物包含拟合参数。 | [2026-12-29](https://github.com/ZeroDevi1/HL-ECG/tree/688f9e9ab75b9aec89d4e4be58913091971911d2/scripts) |
| [chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-wit…](https://github.com/chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-with-Heuristic-Learning-Sequential-Bayesian-Inference) | [科学计算、表格预测与优化](projects.zh-CN.md#science) | 为统计风电预测流程添加可编辑的策略层。 | [2026-06-12](https://github.com/chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-with-Heuristic-Learning-Sequential-Bayesian-Inference/blob/f2a533ec62fa645901a73dc4f1018dce916ba60c/README.md) |
| [LucianoXu/AI4SMT](https://github.com/LucianoXu/AI4SMT) | [科学计算、表格预测与优化](projects.zh-CN.md#science) | 编码智能体调整求解器启发式规则，同时跟踪正确性与基准得分。 | [2026-06-12](https://github.com/LucianoXu/AI4SMT/tree/f776e73ff722d2f92a56d98307724b4b95a5cb7b/docs) |
| [geneweng/heuristic](https://github.com/geneweng/heuristic) | [研究工具与其他应用](projects.zh-CN.md#applications) | 欺诈检测原型，利用漏判日志及审核反馈改写规则。 | [2026-05-12](https://github.com/geneweng/heuristic/blob/de07419b83e73786f057e36c91196fd96226ba32/README.md) |

<a id="tool"></a>

## 工具

| 项目 | 领域 | 看什么 | 核查入口 |
| --- | --- | --- | --- |
| [NVlabs/ENPIRE](https://github.com/NVlabs/ENPIRE) | [机器人程序、仿真与真机](projects.zh-CN.md#robotics) | 真机实验支持修改 Python 技能或神经策略，研究 HL 时看 Code-as-Policy 路径。 | [2026-09-09](https://github.com/NVlabs/ENPIRE/tree/99ee90acf65b5b18957c8382ad580db999528be3/enpire) |
| [Linzwcs/EvoPolicyGym](https://github.com/Linzwcs/EvoPolicyGym) | [评测、审计与失败分析](projects.zh-CN.md#evaluation) | 限制智能体与环境的交互预算，评估可执行策略的迭代过程。 | [2026-09-14](https://github.com/Linzwcs/EvoPolicyGym/blob/a3d96691c2145b35d2bb80e74d9277c929815538/README.md) |
| [THU-CST-SAST/AAArena](https://github.com/THU-CST-SAST/AAArena) | [评测、审计与失败分析](projects.zh-CN.md#evaluation) | 在持续博弈中观察智能体如何根据对手选择、回放和反馈改写程序。 | [2026-12-18](https://github.com/THU-CST-SAST/AAArena/tree/c265e7950cbe0ac4ccad3a2d2e471c321c49e5ca/results) |
| [qianlihuang/hl-lm](https://github.com/qianlihuang/hl-lm) | [语言、音频与文档处理](projects.zh-CN.md#language) | 以验证集每字节比特数为指标的语言建模挑战，明确规定提交条件。 | [2026-12-30](https://github.com/qianlihuang/hl-lm/blob/53f6d7b1bac631ca52229d5e2040b833355cfba9/RULES.md) |
| [Mrchen116/snake-arena-hl-trainer](https://github.com/Mrchen116/snake-arena-hl-trainer) | [游戏、谜题与推理](projects.zh-CN.md#games) | 另一套贪吃蛇试验环境，含评估协议和实验目录。 | [2026-05-26](https://github.com/Mrchen116/snake-arena-hl-trainer/blob/64a18c44f0fbdbdcaf80fddff18f40d17bf64817/EVAL_PROTOCOL.md) |
| [devfun-org/poker-arena-starter-kit](https://github.com/devfun-org/poker-arena-starter-kit) | [游戏、谜题与推理](projects.zh-CN.md#games) | 通过对局反馈指导智能体修改博弈程序的入门工具。 | [2026-05-29](https://github.com/devfun-org/poker-arena-starter-kit/blob/fc19bb25e9c6e8fabc26099d6a767241fc99fc2f/SKILL.md) |
| [zzzeal2026/heuristic-learning-loop](https://github.com/zzzeal2026/heuristic-learning-loop) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 多次独立会话从同一程序出发，按固定开发指标选择下一版。 | [2026-12-28](https://github.com/zzzeal2026/heuristic-learning-loop/blob/78ea3e56b0edb33d1c3f1218cf98f65b350f08d5/SKILL.md) |
| [nittygritty-zzy/heuristic-learning-kit](https://github.com/nittygritty-zzy/heuristic-learning-kit) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 面向 Claude Code 的模板，分开记录策略、实验与验证。 | [2026-08-27](https://github.com/nittygritty-zzy/heuristic-learning-kit/tree/be2e0f17e0efeb848f42ab3afa136624f1aa1b2b/templates) |
| [zgdllt/heuristic-learning-plugin](https://github.com/zgdllt/heuristic-learning-plugin) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 面向 Codex 的插件，在迭代优化时记录证据。 | [2026-07-12](https://github.com/zgdllt/heuristic-learning-plugin/tree/1d869e3a70d1a7fc09587d03f1b40e1050f62d14/plugins) |
| [sragnarsson/hl-template](https://github.com/sragnarsson/hl-template) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 可复用的策略和裁判结构，分别记录采纳与拒绝的修改。 | [2026-12-30](https://github.com/sragnarsson/hl-template/tree/928476a98215b4e35dbcd5f004ef100b95fb7f69/referee) |
| [wonderful-0803/hl-framework](https://github.com/wonderful-0803/hl-framework) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 在本地管理验收条件、冻结版本和对照样本。 | [2026-12-30](https://github.com/wonderful-0803/hl-framework/tree/b27266d89f21748b94a522a276b0db8fb4844d83/hl) |
| [Beckettsapere824/program-space](https://github.com/Beckettsapere824/program-space) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 本地验证器按复杂度预算筛选改动，附预先写明的协议。 | [2026-12-29](https://github.com/Beckettsapere824/program-space/blob/18757d02f207ef30ab1aeec4d597e598f6c47599/PROTOCOL.md) |
| [StefanRohringer/loopback-hl](https://github.com/StefanRohringer/loopback-hl) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 将残余错误转化为候选规则改动，并区分不同智能体的职责。 | [2026-12-29](https://github.com/StefanRohringer/loopback-hl/tree/e61c144dabfe36b26b4c840a96a801c1f357a0b1/loopback_hl) |
| [rrrKK318/mini_hl_lab](https://github.com/rrrKK318/mini_hl_lab) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 通过小型虚拟环境说明回放、记忆与回归测试的作用。 | [2026-05-18](https://github.com/rrrKK318/mini_hl_lab/blob/42b97cbeedd8bd41946eb85634233b80af61ae55/main.py) |
| [wangleye/skillmentor](https://github.com/wangleye/skillmentor) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 研究强模型反馈如何在验证重试后转化为可复用技能。 | [2026-05-11](https://github.com/wangleye/skillmentor/tree/3102a6060b4486af42f5cf066bd8ed0a613df09f/feedback) |
| [timwhitez/harness-evolver](https://github.com/timwhitez/harness-evolver) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 基于任务验证结果修改编程智能体的运行框架。 | [2026-12-15](https://github.com/timwhitez/harness-evolver/tree/01034ce0b8400f98ec3c49709dd26e8b574d2808/bench) |
| [LiuChaoXD/LBG](https://github.com/LiuChaoXD/LBG) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 智能体围绕固定评估器改写技能，并记录每轮结果。 | [2026-08-05](https://github.com/LiuChaoXD/LBG/tree/ed511107d695cd4bfab168a81f25f2ba0ef3f2bd/hl) |
| [misdolicc/archive-classifier](https://github.com/misdolicc/archive-classifier) | [研究工具与其他应用](projects.zh-CN.md#applications) | 按现有目录结构改写可复用的文档归类规则。 | [2026-12-30](https://github.com/misdolicc/archive-classifier/tree/c910f4cee6effd8bbb803a6416f0cafb3a2eccde/templates) |
| [s010mn/AtmaPlot](https://github.com/s010mn/AtmaPlot) | [研究工具与其他应用](projects.zh-CN.md#applications) | 研究如何按规则生成可编辑科研图表，并记录实验取舍。 | [2026-12-30](https://github.com/s010mn/AtmaPlot/blob/a38db8e5baf6c655ac568f2516c7e1c47a58cb09/docs/wayfinder.md) |
| [ZiAngGu1/product-to-patent-heuristic-learning](https://github.com/ZiAngGu1/product-to-patent-heuristic-learning) | [研究工具与其他应用](projects.zh-CN.md#applications) | 研究智能体在文档初筛任务中如何记录证据。 | [2026-06-05](https://github.com/ZiAngGu1/product-to-patent-heuristic-learning/tree/51a7638a61a9738de9e39e35f3c4de02e095350d/heuristics) |
| [toddwyl/hl-quant](https://github.com/toddwyl/hl-quant) | [研究工具与其他应用](projects.zh-CN.md#applications) | 把可修改策略和固定历史评估器分开，未验证实际交易表现。 | [2026-06-22](https://github.com/toddwyl/hl-quant/tree/0b9835dcb1d00335dab2f38ced922c06e0c0370d/example) |
| [Ivis4ml/LBG-Agent](https://github.com/Ivis4ml/LBG-Agent) | [研究工具与其他应用](projects.zh-CN.md#applications) | 由模型修改策略，另设历史评估阶段。 | [2026-05-24](https://github.com/Ivis4ml/LBG-Agent/blob/d77e5a2fa35c8de50708e6342c53ae54757967db/backtest.py) |
| [API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL](https://github.com/API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL) | [研究工具与其他应用](projects.zh-CN.md#applications) | 记录模型提出的策略改动与独立的仿真评估。 | [2026-07-26](https://github.com/API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL/blob/ea7c1ddce5e9602cd01c9d0385042ed522de2b06/EXPERIMENT_LOGBOOK.md) |

<a id="report"></a>

## 报告

| 项目 | 领域 | 看什么 | 核查入口 |
| --- | --- | --- | --- |
| [yks23/How-Far-Can-Heuristic-Learning-Go](https://github.com/yks23/How-Far-Can-Heuristic-Learning-Go) | [评测、审计与失败分析](projects.zh-CN.md#evaluation) | 关于博弈学习曲线、程序复杂度与样本效率的论文草稿。 | [2026-08-23](https://github.com/yks23/How-Far-Can-Heuristic-Learning-Go/blob/5490407beade66e1474361be85e3269c349f9e98/main.tex) |
| [felixlark/heuristic-learning](https://github.com/felixlark/heuristic-learning) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 中文启发式学习课程与动手笔记。 | [2026-12-30](https://github.com/felixlark/heuristic-learning/blob/a1699a278c957fd6f37b9e6472be5051342a9676/README.md) |
| [AMAPVOICE/GrowLoop](https://github.com/AMAPVOICE/GrowLoop) | [研究工具与其他应用](projects.zh-CN.md#applications) | 从人工标注迭代对话评价规则，仓库提供论文。 | [2026-06-23](https://github.com/AMAPVOICE/GrowLoop/blob/62e170d2f70bcae7442c83f392de7965ea9c6510/README.md) |

<a id="protocol"></a>

## 协议

| 项目 | 领域 | 看什么 | 核查入口 |
| --- | --- | --- | --- |
| [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) | [科学计算、表格预测与优化](projects.zh-CN.md#science) | FluidGym 与 BEACON 控制任务。仓库主要提供提示词和目标，结果见研究原文。 | [2026-05-27](https://github.com/DonsetPG/fluid-heuristic-learning/tree/3a947219d30c27f0de5067fe54561a401cfd1d12/all_prompt_markdowns) |
| [CUHKSZzxy/Infra-Skills](https://github.com/CUHKSZzxy/Infra-Skills) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 用协议判断反复出现的开发问题应当怎样改变技能、测试或参考资料。 | [2026-09-20](https://github.com/CUHKSZzxy/Infra-Skills/blob/b79abffc960a2508e3f494f803b131e8b179c586/docs/heuristic-learning.md) |

<a id="plan"></a>

## 待发布

| 项目 | 领域 | 看什么 | 核查入口 |
| --- | --- | --- | --- |
| [pochenai/jepa](https://github.com/pochenai/jepa) | [发布预告与边界案例](projects.zh-CN.md#limited) | 该版本声明了 JEPA 实验，核对时只有说明和元数据。 | [2026-12-30](https://github.com/pochenai/jepa/blob/7a84c86fcd2b6b203a4adfb814d5efdd51a35b6c/README.md) |
| [wxqdoit/Cognia](https://github.com/wxqdoit/Cognia) | [发布预告与边界案例](projects.zh-CN.md#limited) | 描述通用启发式学习智能体，核对时没有看到实现。 | [2026-12-30](https://github.com/wxqdoit/Cognia/blob/94cfc97ce5fe83e387e989675f201a1f1231e574/README.md) |
| [wendinggao/proofs-without-neural-nets](https://github.com/wendinggao/proofs-without-neural-nets) | [发布预告与边界案例](projects.zh-CN.md#limited) | 仓库简介提及 miniF2F 实验，核对时仍无默认分支提交。 | — |

<a id="audit"></a>

## 分析

| 项目 | 领域 | 看什么 | 核查入口 |
| --- | --- | --- | --- |
| [EZfan/hl-policy-audit](https://github.com/EZfan/hl-policy-audit) | [评测、审计与失败分析](projects.zh-CN.md#evaluation) | 对程序策略施加物理与传感偏移，并删减程序模块检查作用。 | [2026-12-30](https://github.com/EZfan/hl-policy-audit/tree/f01af16142d1988925ec2e78d6c61c03f7082082/src) |
| [koriyoshi2041/heuristic-learning-experiments](https://github.com/koriyoshi2041/heuristic-learning-experiments) | [评测、审计与失败分析](projects.zh-CN.md#evaluation) | 把整只手的摩擦变化与笔接触面的变化分开测试，也涵盖步行、谜题和规划。 | [2026-12-30](https://github.com/koriyoshi2041/heuristic-learning-experiments/blob/1eee18e784b768a96a762386da5f245502f4fa72/EXPERIMENTS.md) |
| [linnnnCTCT/biology-heuristic-learning](https://github.com/linnnnCTCT/biology-heuristic-learning) | [科学计算、表格预测与优化](projects.zh-CN.md#science) | 序列预测实验记录了相对常规学习基线未能建立优势的结果。 | [2026-12-28](https://github.com/linnnnCTCT/biology-heuristic-learning/blob/29072141902464a2109daa930ab849e5d4ace10b/METHOD.md) |
| [yellowstonely/weight-free-adapt](https://github.com/yellowstonely/weight-free-adapt) | [智能体迭代与开发工具](projects.zh-CN.md#tools) | 固定模型权重，对比程序改写、提示词演化与上下文路由。 | [2026-05-19](https://github.com/yellowstonely/weight-free-adapt/tree/a23c2e557e4f04d6322ded74c9e97ada22c35983/experiments) |
| [jamessfbay/PERFIT-Bench](https://github.com/jamessfbay/PERFIT-Bench) | [研究工具与其他应用](projects.zh-CN.md#applications) | 在检索实验中分开统计新找回的证据和规则改动造成的退步。 | [2026-12-30](https://github.com/jamessfbay/PERFIT-Bench/blob/d2b908f6b4226a6aa1ddeea865a2b4a931ac28e3/HEURISTIC_LOOP.md) |
| [Sqaard/HSA-Heuristic-System-Analyst](https://github.com/Sqaard/HSA-Heuristic-System-Analyst) | [研究工具与其他应用](projects.zh-CN.md#applications) | 用分阶段证据检查可解释决策策略的修改。 | [2026-06-22](https://github.com/Sqaard/HSA-Heuristic-System-Analyst/tree/b0656b7fae9e7456f42b17eeb6e93c16c4d9217b/data) |
