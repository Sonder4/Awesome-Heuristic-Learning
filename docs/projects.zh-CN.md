# GitHub 项目目录

[首页](../README.zh-CN.md) · [English](projects.md) · [GitHub 目录](projects.zh-CN.md) · [X](posts.zh-CN.md) · [论文](papers.zh-CN.md) · [筛选方法](METHOD.md)

共 245 个仓库。项目名指向当前仓库，材料链接固定到核对版本。相邻工作和预告有单独标签。

**明确提及 HL** 表示项目或关联发布使用了该名称。**关联实验** 回应原文、挑战或已有实验。**相邻方向** 包含相关方法、依赖和对照。标签只说明来源关系，无法证明实验效果。

许可证标识取自 GitHub 元数据，横线表示未识别或非标准许可，复用前请查看上游说明。

[源头工作与参考环境 (4)](#origins) · [双臂操作与五任务挑战 (20)](#manipulation) · [机器人程序、仿真与真机 (26)](#robotics) · [灵巧手、步态与运动控制 (20)](#control) · [评测、审计与失败分析 (14)](#evaluation) · [视觉、生成与图形学 (15)](#vision) · [语言、音频与文档处理 (13)](#language) · [游戏、谜题与推理 (21)](#games) · [科学计算、表格预测与优化 (12)](#science) · [智能体迭代与开发工具 (21)](#tools) · [研究工具与其他应用 (17)](#applications) · [附录 · 短程序及其衍生实现 (48)](#compact) · [其他专题清单 (9)](#indexes) · [发布预告与边界案例 (5)](#limited)

<a id="origins"></a>

## 源头工作与参考环境

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [Trinkle23897/learning-beyond-gradients](https://github.com/Trinkle23897/learning-beyond-gradients) | 明确提及 HL | 通过 Atari、MuJoCo 和 ViZDoom 示例解释 HL 的迭代过程，以及每轮保留什么。 | [实现 · 2026-12-28](https://github.com/Trinkle23897/learning-beyond-gradients/blob/7cff1ca13f6e41c63ac283e3c4ba5c10cb850b15/learning-beyond-gradient.en.md)<br>— | [X1](https://x.com/Trinkle23897/status/2052596837547495549) · [X2](https://x.com/Trinkle23897/status/2053284496116703620) · [X3](https://x.com/Trinkle23897/status/2053287536852910260) |
| [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) | 明确提及 HL | 将实验扩展到图像分类、围棋和手内操作。搜索成本与最终程序大小要分开看。 | [实现 · 2026-12-29](https://github.com/Trinkle23897/beating-neural-nets/blob/bbf62bc062c414a93d293769867ca0a9adfae2ae/REPRODUCE.md)<br>— | [X1](https://x.com/Trinkle23897/status/2136741783677829219) · [X2](https://x.com/Trinkle23897/status/2137789994047852852) · [X3](https://x.com/Trinkle23897/status/2137075352849789240) · [X4](https://x.com/Trinkle23897/status/2137076470451495129) · [X5](https://x.com/Trinkle23897/status/2137249854938403273) · [X6](https://x.com/Trinkle23897/status/2137790806480290032) · [X7](https://x.com/Trinkle23897/status/2137797626754109469) · [X8](https://x.com/Trinkle23897/status/2137798350317752382) · [X9](https://x.com/LambdaDeltaAlph/status/2137801826598842534) |
| [sail-sg/envpool](https://github.com/sail-sg/envpool) | 相邻方向 | 早期实验使用的环境运行库。复现时要核对版本与任务配置。 | [基线 · 2026-12-26](https://github.com/sail-sg/envpool/blob/3baecd0ce50c0e9b1664b4a9e291ed0c8e68dd74/README.md)<br>Apache-2.0 | — |
| [unitreerobotics/unitree_dex5s_pen_spin](https://github.com/unitreerobotics/unitree_dex5s_pen_spin) | 相邻方向 | 原始转笔任务与已训练的检查点。翁家翌的短控制器另见上方第二个仓库。 | [基线 · 2026-12-29](https://github.com/unitreerobotics/unitree_dex5s_pen_spin/blob/3f11f6ecd60caf33df4acaa15f22f1a0933143ef/evaluate.py)<br>BSD-3-Clause | [X1](https://x.com/UnitreeRobotics/status/2137506962111955271) |

<a id="manipulation"></a>

## 双臂操作与五任务挑战

这里的 JEPA 常指桌面上的四个字母。完成重建场景无法验证学习型世界模型。各项目的几何、观测权限和代码计量范围不同。

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [brian-muen/2265](https://github.com/brian-muen/2265) | 关联实验 | MuJoCo 双 PiPER 从 RGB 判断任务。作者补测发现扩大初始物体转角后表现下降。 | [实现 · 2026-12-30](https://github.com/brian-muen/2265/blob/b1e4271737ced929d0bee74a064f362596ab4372/main.py)<br>— | [X1](https://x.com/brianmuen/status/2137909978983747622) · [X2](https://x.com/brianmuen/status/2137909981793927238) · [X3](https://x.com/brianmuen/status/2137909983962341675) · [X4](https://x.com/brianmuen/status/2138197753528254863) |
| [HaochenZhao/myjepa](https://github.com/HaochenZhao/myjepa) | 关联实验 | 五个带颜色标记的 RGB 任务。字节统计不含共享逆运动学与渲染。 | [实现 · 2026-12-29](https://github.com/HaochenZhao/myjepa/blob/e95d4ab2b841a7b1eec80c48d42be0c1657407fc/rgb/policy.py)<br>— | [X1](https://x.com/zhao_vector/status/2137904726234841173) |
| [ziangit/5kb-robot](https://github.com/ziangit/5kb-robot) | 关联实验 | 五个任务共用一台移动相机，代码大小同时计入观测与动作逻辑。 | [实现 · 2026-12-29](https://github.com/ziangit/5kb-robot/blob/399c40902f9535fe8506730e3f0efdbcb32bf3bb/targets/brain.py)<br>— | [X1](https://x.com/lonietzzz/status/2137836300619370619) · [X2](https://x.com/lonietzzz/status/2137836419649585368) |
| [CoreSheep/code-to-jepa-without-nn](https://github.com/CoreSheep/code-to-jepa-without-nn) | 明确提及 HL | 六项机器人仿真与一项 Atari。四项每回合只看一帧，字母纠偏会再次检测移动。 | [实现 · 2026-12-30](https://github.com/CoreSheep/code-to-jepa-without-nn/blob/e6274b329c6c2e7073f85ddfd0fd0b80de98ec02/REPRODUCE.md)<br>MIT | [X1](https://x.com/jiufeng0924/status/2137948968050975193) · [X2](https://x.com/jiufeng0924/status/2137950119354134598) · [X3](https://x.com/jiufeng0924/status/2137950245132615684) · [X4](https://x.com/jiufeng0924/status/2137950356445556751) |
| [gaoypeng/gaoypeng.github.io](https://github.com/gaoypeng/gaoypeng.github.io) | 关联实验 | 作者个人站点的子目录提供策略、评估脚本及同色物体测试。 | [实现 · 2026-12-29](https://github.com/gaoypeng/gaoypeng.github.io/blob/4ee6d1f71594b4ecb7c70d24855195ea0638d203/code-solve-jepa/policy.py)<br>— | [X1](https://x.com/GaoYipeng/status/2137851072702255502) · [X2](https://x.com/GaoYipeng/status/2137851074891616600) |
| [copula-lab/intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) | 明确提及 HL | 五项接触式 MuJoCo 任务。主策略读取物体位姿和关节状态，另有 RGB 实验。 | [实现 · 2026-12-30](https://github.com/copula-lab/intact-zero-hl/blob/220c9d79ebeed0d71e7586128f36a83a58465a45/sim/policy.py)<br>— | [X1](https://x.com/JiarenCai/status/2137975218140479567) |
| [LinghaoChan/code2jepa](https://github.com/LinghaoChan/code2jepa) | 关联实验 | 挑战帖关联的单文件 Python 提交。该版本没有配套场景或评估器。 | [实现 · 2026-12-29](https://github.com/LinghaoChan/code2jepa/blob/fafabb14dea6f3e115ccf520ff78235f52577b4a/code2jepa.py)<br>— | [X1](https://x.com/Evan_THU/status/2137812814526099468) |
| [HHFBM/jepa-hl](https://github.com/HHFBM/jepa-hl) | 明确提及 HL | 用相同初始条件比较两版策略，通过颜色归一化和重试逻辑应对相机增益变化。 | [实现 · 2026-12-29](https://github.com/HHFBM/jepa-hl/blob/090defc19af493f9e28f71e0b68d6b7ea2cd863d/policy_readable.py)<br>— | — |
| [ZhiyaoWen999/intact-zero-5kb](https://github.com/ZhiyaoWen999/intact-zero-5kb) | 关联实验 | 分析双臂分工和撤回动作。前四项各用一次观测，扰动恢复按预定时刻再拍照。 | [实现 · 2026-12-29](https://github.com/ZhiyaoWen999/intact-zero-5kb/blob/0df5431e7e44b763e40d9a66d12c296a73e6da48/ARMS.md)<br>— | [X1](https://x.com/WWWWzy3/status/2137816504498590143) · [X2](https://x.com/WWWWzy3/status/2137923732312338530) · [X3](https://x.com/WWWWzy3/status/2138188138774458509) |
| [LIHUA919/piper-heuristics](https://github.com/LIHUA919/piper-heuristics) | 明确提及 HL | 双 PiPER 直接读仿真状态。物体被推走后，评估器撤销之前的抓取得分。 | [实现 · 2026-12-30](https://github.com/LIHUA919/piper-heuristics/blob/ef6c4ae88a89514ee3686ba79dee8634691d3392/sim/policy.py)<br>MIT | — |
| [hrm-666/heuristic-piper](https://github.com/hrm-666/heuristic-piper) | 明确提及 HL | 双 PiPER 在 Isaac Sim 中使用 RGB-D 和关节反馈，仿真器与代码预算均有别于多数实现。 | [实现 · 2026-12-29](https://github.com/hrm-666/heuristic-piper/blob/caa3709d4880ed2083079cb6f7c870692df674a1/policy.py)<br>— | — |
| [PzMNo1/solved-jepa-4plus1-hl](https://github.com/PzMNo1/solved-jepa-4plus1-hl) | 明确提及 HL | 沿用 Copula 的任务重建与接触判定，策略可读取物体状态和目标。 | [实现 · 2026-12-30](https://github.com/PzMNo1/solved-jepa-4plus1-hl/blob/5a00756bd0161f524bd21f2a29b2ae99c5649360/RESULTS.md)<br>— | — |
| [jiayaoqijia/jepa-rgb](https://github.com/jiayaoqijia/jepa-rgb) | 关联实验 | 用 RGB 复查被碰走的字母。协议解释了相机标定和两种源码计量方式。 | [实现 · 2026-12-30](https://github.com/jiayaoqijia/jepa-rgb/blob/4133fbb22bf748aa8a85bb4fb6faa271e5bf0c44/controller.py)<br>MIT | — |
| [KenWuqianghao/jepa-letters](https://github.com/KenWuqianghao/jepa-letters) | 关联实验 | 在漏抓、掉落下排列字母。使用头部相机和上一条指令，与对照模型的输入不同。 | [实现 · 2026-12-30](https://github.com/KenWuqianghao/jepa-letters/blob/6cfcd3618db84fabcf90656a986b2e806506cc4f/readable.py)<br>MIT | — |
| [DrErwin/heuristic-jepa-3d](https://github.com/DrErwin/heuristic-jepa-3d) | 明确提及 HL | 对比彩色字母策略与更大的视觉原型方案，另测未见单词和字体。 | [实现 · 2026-12-30](https://github.com/DrErwin/heuristic-jepa-3d/tree/853ad169aab6ade81a75749ee9ff09e9aecff7a8/mj_demo)<br>MIT | — |
| [YasinOlin/five-demos-mujoco](https://github.com/YasinOlin/five-demos-mujoco) | 关联实验 | 自建场景用笛卡尔夹具，对比带噪位姿、RGB-D 标记与更强传感器偏差。 | [实现 · 2026-12-29](https://github.com/YasinOlin/five-demos-mujoco/blob/443f7e3352bf3539ed4e2a0c7ee99a70fee92655/policy.py)<br>MIT | — |
| [yokipan77-gif/heuristic-learning-practice](https://github.com/yokipan77-gif/heuristic-learning-practice) | 明确提及 HL | 分开提供五段策略，涵盖魔方求解和视觉引导操作。主要材料是控制器源码。 | [实现 · 2026-12-29](https://github.com/yokipan77-gif/heuristic-learning-practice/tree/3be9daad88860f23cbe2cc01988bafdc5882e1ae/slices)<br>MIT | — |
| [allen-yi-95/code-solve-jepa](https://github.com/allen-yi-95/code-solve-jepa) | 相邻方向 | RGB 加编码器。五个挑选的开发案例展示轨迹，不能据此估计未见场景成功率。 | [实现 · 2026-12-30](https://github.com/allen-yi-95/code-solve-jepa/tree/7dd10adba8be65619b4b8ea1572ec8b7e526697e/policies)<br>— | — |
| [zirui/evocode](https://github.com/zirui/evocode) | 明确提及 HL | 按开发集反馈修改程序，包含双帧字母摆放及独立的数字生成任务。 | [实现 · 2026-12-30](https://github.com/zirui/evocode/tree/40d7a94ca043237208373d194be26032eb807c36/solve_jepa)<br>MIT | — |
| [yuefengw/airpods-499b](https://github.com/yuefengw/airpods-499b) | 关联实验 | MuJoCo 双耳机入盒，初始位姿带噪，后续用位置反馈判断插入是否受阻。 | [实现 · 2026-12-30](https://github.com/yuefengw/airpods-499b/blob/525fd4095e6bbc0e6113a6e412b72bb547ff8050/docklab/characters/policy499.py)<br>— | — |

<a id="robotics"></a>

## 机器人程序、仿真与真机

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [YolandaXZhu/ARISE-harness](https://github.com/YolandaXZhu/ARISE-harness) | 相邻方向 | 每项任务分别编写、测试和修改程序。关联论文介绍其数据生成流程。 | [工具 · 2026-12-30](https://github.com/YolandaXZhu/ARISE-harness/tree/e339d7017951f79d4791a711f29cad19252d5ab1/programs)<br>MIT | [arXiv](https://arxiv.org/abs/2612.06252) · [X1](https://x.com/YolandaXZhu/status/2138079670637940921) · [X2](https://x.com/YolandaXZhu/status/2138079672307212475) |
| [YolandaXZhu/agentic-data-curation](https://github.com/YolandaXZhu/agentic-data-curation) | 相邻方向 | 特权程序生成示教，再用于训练神经策略。教师和学生需要分别评价。 | [实现 · 2026-12-30](https://github.com/YolandaXZhu/agentic-data-curation/tree/b913f50d7d274fef0d346772365e92791777933e/privileged_code)<br>MIT | [arXiv](https://arxiv.org/abs/2612.06252) · [X1](https://x.com/YolandaXZhu/status/2138079673976508763) |
| [graph-robots/agentic-self-learning](https://github.com/graph-robots/agentic-self-learning) | 相邻方向 | 在统一框架下改变策略编写智能体能获得的仿真反馈。 | [工具 · 2026-11-11](https://github.com/graph-robots/agentic-self-learning/tree/6987542273c3f2e6e360e5ff7e36ed67460860a2/examples)<br>Apache-2.0 | [arXiv](https://arxiv.org/abs/2611.09030) |
| [graph-robots/graph-as-policy](https://github.com/graph-robots/graph-as-policy) | 相邻方向 | 用可执行图表示机器人策略，可与上面的自学习循环结合进行迭代。 | [工具 · 2026-11-11](https://github.com/graph-robots/graph-as-policy/tree/e572392cce48475d1ca4ba0f564d306e437a69cc/gap)<br>Apache-2.0 | [arXiv](https://arxiv.org/abs/2607.05369) |
| [BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit) | 相邻方向 | 串联真实场景转仿真、技能库、代码生成和自改进，各子项目独立维护。 | [工具 · 2026-12-18](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/README.md)<br>— | [X1](https://x.com/YolandaXZhu/status/2138079676275044521) |
| [NVlabs/ENPIRE](https://github.com/NVlabs/ENPIRE) | 明确提及 HL | 真机实验支持修改 Python 技能或神经策略，研究 HL 时看 Code-as-Policy 路径。 | [工具 · 2026-09-09](https://github.com/NVlabs/ENPIRE/tree/99ee90acf65b5b18957c8382ad580db999528be3/enpire)<br>Apache-2.0 | [arXiv](https://arxiv.org/abs/2606.19980) |
| [google-research/x-as-policies](https://github.com/google-research/x-as-policies) | 相邻方向 | X-Harness 修改能调用运动工具或 VLA 的策略程序，只算源码大小会漏掉这些依赖。 | [工具 · 2026-12-28](https://github.com/google-research/x-as-policies/tree/186e18bf75d792a01da38efa4f39855a9c30db14/x_harness)<br>Apache-2.0 | [arXiv](https://arxiv.org/abs/2611.34778) |
| [Jianghanxiao/PixelCodePolicy](https://github.com/Jianghanxiao/PixelCodePolicy) | 相邻方向 | 智能体从示教编写视觉策略，可查真机插入与 RoboTwin 任务代码。 | [实现 · 2026-12-23](https://github.com/Jianghanxiao/PixelCodePolicy/tree/5ff98aa107f3326cef1c5fc96ab97d45a1784c9f/real_world)<br>MIT | [arXiv](https://arxiv.org/abs/2611.40331) · [X1](https://x.com/jiang_hanxiao/status/2136867099578687493) · [X2](https://x.com/jiang_hanxiao/status/2136866111350038908) |
| [yusenthebot/GraspByCode](https://github.com/yusenthebot/GraspByCode) | 明确提及 HL | AgileX NERO 用腕部 RGB-D 抓取。分清试验间的规则编辑与每次抓取后的 LinUCB 排序。 | [实现 · 2026-12-30](https://github.com/yusenthebot/GraspByCode/blob/ebdc0f6c91a42e4d35952a57df42e5c37912d294/docs/heuristic-learning.md)<br>— | [X1](https://x.com/YusenTheBot/status/2125513194894750028) |
| [ForthgoerGa/AgenDexGrasp](https://github.com/ForthgoerGa/AgenDexGrasp) | 相邻方向 | 智能体借助仿真改写灵巧抓取策略。需分别查看本体几何和实机试验。 | [实现 · 2026-12-29](https://github.com/ForthgoerGa/AgenDexGrasp/tree/d0ca3214d900e2d0169bf88c6ff218debdd81a1c/experiments)<br>MIT | [arXiv](https://arxiv.org/abs/2612.37328) |
| [tonyzhu163/robodojo-hl](https://github.com/tonyzhu163/robodojo-hl) | 明确提及 HL | 42 项任务共用头部 RGB 与语言策略，开发集和验证集出现明显落差。 | [实现 · 2026-12-30](https://github.com/tonyzhu163/robodojo-hl/blob/7a35322f2884124e7aa619f791bb04068c12124c/official/RGBCode/policy.py)<br>— | — |
| [WeiminWu2000/RUA-Rule](https://github.com/WeiminWu2000/RUA-Rule) | 明确提及 HL | RUABench Panda 控制器公开了两个开发初始场景的录像，尚无配对的全套任务比较。 | [实现 · 2026-12-29](https://github.com/WeiminWu2000/RUA-Rule/blob/43c4edcedcba06729926c448d9ddf9ee2ff8bf6d/rulerua/policy.py)<br>— | — |
| [ZhongYeah1/aloha-fold-and-box](https://github.com/ZhongYeah1/aloha-fold-and-box) | 相邻方向 | 真实 ALOHA 折衣装盒，复用人类动作并做调整，部分尺寸和偏置针对固定工作台。 | [实现 · 2026-12-30](https://github.com/ZhongYeah1/aloha-fold-and-box/blob/23acdc1c4120ae7efa89e793f930191218867ad8/policy.py)<br>— | — |
| [smith-nathanh/fold-by-code](https://github.com/smith-nathanh/fold-by-code) | 相邻方向 | 两台仿真 SO-101 折叠衣物，练习和留出服装清单分开。 | [实现 · 2026-12-23](https://github.com/smith-nathanh/fold-by-code/tree/fac7c57c282522eb6af519c4c17ad545e0dc7f7a/experiments)<br>— | — |
| [DongzheZheng/world-models-as-unit-tests](https://github.com/DongzheZheng/world-models-as-unit-tests) | 相邻方向 | 从观测日志拟合小型可执行世界模型，先检查拟议的机器人程序。 | [工具 · 2026-11-21](https://github.com/DongzheZheng/world-models-as-unit-tests/tree/acb3f82fa0ef709ce12d1f6af0b00a30534b7443/harness)<br>MIT | — |
| [study-overflow/Robotics-Final-HeuristicAirhockey](https://github.com/study-overflow/Robotics-Final-HeuristicAirhockey) | 明确提及 HL | 编码智能体迭代三自由度平面机械臂的气垫球进攻策略。 | [实现 · 2026-07-02](https://github.com/study-overflow/Robotics-Final-HeuristicAirhockey/tree/2bd51cd08927dbf120f606d974861609e8b5ed28/hl_benchmark)<br>— | — |
| [meiotoufa/tiny-return](https://github.com/meiotoufa/tiny-return) | 关联实验 | 用真实比赛记录拟合小型预测器，回球结果来自仿真和独立规划器。 | [实现 · 2026-12-29](https://github.com/meiotoufa/tiny-return/blob/bdf2c6ae5a9c967c038fdf976fdf765585b37f12/project/active.cpp)<br>— | [X1](https://x.com/meiotoufa/status/2137896805451100438) · [X2](https://x.com/meiotoufa/status/2137896810425532590) · [X3](https://x.com/meiotoufa/status/2137907390301503522) |
| [FVL-Repo/TouchMem](https://github.com/FVL-Repo/TouchMem) | 相邻方向 | 研究具身编程智能体如何使用触觉记忆。 | [工具 · 2026-12-08](https://github.com/FVL-Repo/TouchMem/tree/51b7f9407dabde0ca3384a9959b197b347e32c1d/TouchMem)<br>MIT | [arXiv](https://arxiv.org/abs/2612.01109) |
| [etmcode-bit/etmcode-bit.github.io](https://github.com/etmcode-bit/etmcode-bit.github.io) | 相邻方向 | Embodied Turing Machines 研究带状态的程序策略，此仓库托管项目页。 | [报告 · 2026-10-16](https://github.com/etmcode-bit/etmcode-bit.github.io/blob/b581ad123c71eb4578cf4b063cb04beb8e5b0ac3/index.html)<br>— | [arXiv](https://arxiv.org/abs/2610.12369) · [X1](https://x.com/kairuicarry/status/2138119916725363059) |
| [hzyjerry/robotics-at-home-2x2](https://github.com/hzyjerry/robotics-at-home-2x2) | 相邻方向 | 真机讨论中提及的家庭机器人文章讨论区，该仓库没有控制器。 | [报告 · 2026-12-28](https://github.com/hzyjerry/robotics-at-home-2x2/blob/991c68b00a32a82e5504d57025962514a7d5115c/README.md)<br>— | [X1](https://x.com/_herobotics_/status/2138000799385137497) |
| [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) | 关联实验 | SO-101 仿真转真机记录。作者说明了视觉分类器训练和真实装置调参过程。 | [报告 · 2026-12-30](https://github.com/XuyangZz/xuyangZz.github.io/blob/10e0d7823ec680666616a00d71391c1ff4ccc266/essays/so101-sim-to-real.md)<br>— | [X1](https://x.com/sharpricha65871/status/2137955092813005272) · [X2](https://x.com/sharpricha65871/status/2137955659266261056) · [X3](https://x.com/sharpricha65871/status/2137955909754331355) · [X4](https://x.com/sharpricha65871/status/2138000745651904853) · [X5](https://x.com/sharpricha65871/status/2138002080921161980) · [X6](https://x.com/sharpricha65871/status/2138196092932284611) · [X7](https://x.com/sharpricha65871/status/2138196527969607954) · [X8](https://x.com/sharpricha65871/status/2138202965991473604) |
| [shimamooo/ENPIRE-so101](https://github.com/shimamooo/ENPIRE-so101) | 相邻方向 | ENPIRE 的 SO-101 适配版，包含设备配置说明和工作站代码。 | [工具 · 2026-09-30](https://github.com/shimamooo/ENPIRE-so101/blob/c6983d0a037abca1354cc8ec0bf6ea75e7dd7886/enpire/env/docs/SO101_SETUP.md)<br>Apache-2.0 | — |
| [ehehee/push-alphabet](https://github.com/ehehee/push-alphabet) | 相邻方向 | 由编程智能体调整模型预测控制器，驱动两台仿真 UR5e 推动字母。 | [实现 · 2026-12-24](https://github.com/ehehee/push-alphabet/tree/1a807faed517dec58a3d09b6308d8002dcadc18e/agent)<br>Apache-2.0 | — |
| [JaxonZhu/PixelCodePolicy](https://github.com/JaxonZhu/PixelCodePolicy) | 相邻方向 | Pixel Code Policy 适配版，新增数据转换和运动学检查，与上游共用原策略库。 | [工具 · 2026-12-24](https://github.com/JaxonZhu/PixelCodePolicy/blob/658f47ddb4f76e0f555c910c5197662604b2ae65/scripts/verify_h1_2_fk.py)<br>MIT | — |
| [graph-robots/open-robot-skills](https://github.com/graph-robots/open-robot-skills) | 相邻方向 | 供 Graph-as-Policy 复用的工具，比较策略字节数前需核对可调用的技能。 | [工具 · 2026-09-13](https://github.com/graph-robots/open-robot-skills/tree/752dfbd96968d4d08379f8111765efbf6457800b/skills)<br>Apache-2.0 | — |
| [robosimstudio/robosimstudio](https://github.com/robosimstudio/robosimstudio) | 相邻方向 | 为智能体自学习和推字母实验提供仿真与重建工具。 | [工具 · 2026-12-08](https://github.com/robosimstudio/robosimstudio/blob/c418751a39d524c67cb117af9ba20bb1f27c5efb/README.md)<br>Apache-2.0 | — |

<a id="control"></a>

## 灵巧手、步态与运动控制

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [ImDipsy/heuristic-hands](https://github.com/ImDipsy/heuristic-hands) | 关联实验 | Wuji Hand 盘球与翻骰子，在相同初始条件下比较定时动作与小指双关节反馈。 | [实现 · 2026-12-29](https://github.com/ImDipsy/heuristic-hands/blob/45ec5ddd429d387a174d81a9b6acdc2f13886058/baoding/pinky.py)<br>MIT | [X1](https://x.com/DipsyXavier/status/2137858501645148417) · [X2](https://x.com/DipsyXavier/status/2137859232645157054) · [X3](https://x.com/DipsyXavier/status/2137865892407246914) |
| [DavidLXu/revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning) | 明确提及 HL | 仿真 Revo3 灵巧手按时间驱动球体转动，短表达式内含逐关节参数。 | [实现 · 2026-12-27](https://github.com/DavidLXu/revo3-heuristic-learning/blob/02a6f6889383f280f6ab8ff1b3fbbaef496f2983/minimal.py)<br>— | [X1](https://x.com/davidxulixin/status/2137312305897746728) · [X2](https://x.com/davidxulixin/status/2137320362614620582) · [X3](https://x.com/CmlCodes/status/2137641353094082644) |
| [DavidLXu/g1-heuristic-learning](https://github.com/DavidLXu/g1-heuristic-learning) | 明确提及 HL | MuJoCo 中的 G1 行走控制，用状态反馈改变速度和方向。 | [实现 · 2026-12-29](https://github.com/DavidLXu/g1-heuristic-learning/blob/5f46cce8d5ef7f24faa5c3469204b6073acebc75/minimal.py)<br>— | [X1](https://x.com/davidxulixin/status/2138002034632856012) · [X2](https://x.com/davidxulixin/status/2138003846274392297) |
| [ArtificialZeng/PenRehearsal](https://github.com/ArtificialZeng/PenRehearsal) | 关联实验 | 在场景模型中预演接笔时机。规划器和场景文件的大小应单独计算。 | [实现 · 2026-12-30](https://github.com/ArtificialZeng/PenRehearsal/blob/6616530a650d6fbe1a734e5c7d988b2031fe4b55/rehearse.py)<br>MIT | — |
| [abenoharukas/dex-piano](https://github.com/abenoharukas/dex-piano) | 明确提及 HL | 为仿真 Dex5-S 双手规划按键，用钢琴模型核对触键事件。 | [实现 · 2026-12-30](https://github.com/abenoharukas/dex-piano/blob/5370515f0420ea0436735ca8cb0e9087dcc5b2c7/src/pianist_policy.py)<br>— | — |
| [MineSunshineone/elf3-heuristic-learning](https://github.com/MineSunshineone/elf3-heuristic-learning) | 明确提及 HL | 根据 IMU 和关节读数控制 ELF3 行走，实机视频中有人扶持。 | [实现 · 2026-12-30](https://github.com/MineSunshineone/elf3-heuristic-learning/tree/faccdd84fc9f02d219c40d15a6d1533c262bc2fa/policy)<br>— | — |
| [skywalkertzh/agent-humanoid-retargeter](https://github.com/skywalkertzh/agent-humanoid-retargeter) | 明确提及 HL | 记录将 LAFAN1 动作映射到 G1 的求解器迭代，分开评估开发片段和未见步态。 | [实现 · 2026-12-28](https://github.com/skywalkertzh/agent-humanoid-retargeter/blob/44f03d466a5478e0723f292db66b74b86e46e9c8/history.jsonl)<br>MIT | — |
| [fxxie2/cbwbt_blog](https://github.com/fxxie2/cbwbt_blog) | 明确提及 HL | 结合接触规划与平衡规则完成智元 X2 仿真跟踪，同时提供部署接口。 | [实现 · 2026-12-30](https://github.com/fxxie2/cbwbt_blog/tree/c29d0765c2f0b531aa83bc6556a1b44fc08a675e/code)<br>MIT | — |
| [ottoctrl/zero-nn-humanoid](https://github.com/ottoctrl/zero-nn-humanoid) | 明确提及 HL | 分析式 G1 行走与跌倒恢复控制，另含 Gymnasium 控制任务。 | [实现 · 2026-12-29](https://github.com/ottoctrl/zero-nn-humanoid/tree/86726ac1c7bb0800e167e36335677295d4e6c6f1/g1_hl)<br>MIT | — |
| [ljding94/backflip-hl](https://github.com/ljding94/backflip-hl) | 关联实验 | Hopper 后空翻修改了回合终止条件，对比时需固定该条件。 | [实现 · 2026-12-30](https://github.com/ljding94/backflip-hl/blob/246784b86fe5e134da53671ef436b5a848d010c1/policy.py)<br>MIT | — |
| [fangchenantek/mujoco-highwire](https://github.com/fangchenantek/mujoco-highwire) | 关联实验 | 受转笔策略启发的 MuJoCo 走钢丝平衡实验，支持外部扰动。 | [实现 · 2026-12-29](https://github.com/fangchenantek/mujoco-highwire/blob/6ac0ca4a13d5d1d24245ae3aa216207489a21fb7/README.md)<br>— | — |
| [ziangit/beating-driving-nns-with-1kb](https://github.com/ziangit/beating-driving-nns-with-1kb) | 关联实验 | 在配对仿真场景中评估小型驾驶策略，控制器体积与仿真成本分开计算。 | [实现 · 2026-12-29](https://github.com/ziangit/beating-driving-nns-with-1kb/tree/10c87b66fed2b8c02708f4b889f26abbb7154330/policies)<br>— | — |
| [Mozilla2004/Genesis-Robot-HL-Repro](https://github.com/Mozilla2004/Genesis-Robot-HL-Repro) | 相邻方向 | 在 MuJoCo HalfCheetah 中组合步态搜索、回归测试和残差模型预测控制。 | [实现 · 2026-05-10](https://github.com/Mozilla2004/Genesis-Robot-HL-Repro/tree/37f983993499dea08d8b6d458683351f28725151/policies)<br>— | — |
| [amar3012005/g1-harness](https://github.com/amar3012005/g1-harness) | 相邻方向 | G1 技能改写依赖冻结的平衡控制器，作者说明全新环境的安装流程仍有缺项。 | [工具 · 2026-12-29](https://github.com/amar3012005/g1-harness/blob/9a35e4122ed735a7bf2bebd264e7b547cc65ae57/README.md)<br>— | — |
| [my-rice/acta-agentic-control](https://github.com/my-rice/acta-agentic-control) | 相邻方向 | 编程智能体按数值或自然语言反馈调整控制器，部分任务会调节学习组件。 | [工具 · 2026-12-11](https://github.com/my-rice/acta-agentic-control/blob/7ff1281db9d8d8044e7b10451973fb125361d368/README.md)<br>— | — |
| [ArtificialZeng/ReLink](https://github.com/ArtificialZeng/ReLink) | 相邻方向 | 通过人为共享的变换，测试已有技能在指令接口改变后能否恢复。 | [实现 · 2026-12-30](https://github.com/ArtificialZeng/ReLink/blob/d1bbbd1c8e7162c148730079d0ad6bd2b81f7b6a/relink.py)<br>MIT | — |
| [gcgarychen25/can-you-kick-like-ronaldo](https://github.com/gcgarychen25/can-you-kick-like-ronaldo) | 相邻方向 | 视觉编程智能体结合预训练动作跟踪器完成人形机器人踢球。 | [实现 · 2026-12-10](https://github.com/gcgarychen25/can-you-kick-like-ronaldo/tree/6ae5139169c292500522c6811bf0f1d020ce2a6a/controller_suite)<br>MIT | — |
| [AlanLiangC/AL_Walker](https://github.com/AlanLiangC/AL_Walker) | 相邻方向 | 以显式技能库进行城市导航，可对照不同评估中的规划器与传感器接口。 | [实现 · 2026-12-15](https://github.com/AlanLiangC/AL_Walker/blob/073870652047c32ec8c27db363a7b3b6baded8ea/README.md)<br>— | — |
| [mengchongxi/co-retargeting](https://github.com/mengchongxi/co-retargeting) | 相邻方向 | 跨形态本体和运动重定向项目页，部分场景使用仿真约束连接。 | [报告 · 2026-12-17](https://github.com/mengchongxi/co-retargeting/blob/f66ea98aa9f189ee3f8da3b7643fae931dc78284/index.html)<br>— | [arXiv](https://arxiv.org/abs/2612.08684) · [X1](https://x.com/chongximeng/status/2137793887901225202) |
| [Huy-Quang-Dao/codeTrack](https://github.com/Huy-Quang-Dao/codeTrack) | 明确提及 HL | 在仿真中迭代 G1 动作跟踪反馈律，实机演示的起止站立由另一套学习策略处理。 | [实现 · 2026-12-30](https://github.com/Huy-Quang-Dao/codeTrack/blob/d8d49ca71bb942029c98166ef3deeb31d15816c5/docs/balance_readable.cpp)<br>— | — |

<a id="evaluation"></a>

## 评测、审计与失败分析

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [EZfan/hl-policy-audit](https://github.com/EZfan/hl-policy-audit) | 明确提及 HL | 对程序策略施加物理与传感偏移，并删减程序模块检查作用。 | [分析 · 2026-12-30](https://github.com/EZfan/hl-policy-audit/tree/f01af16142d1988925ec2e78d6c61c03f7082082/src)<br>— | — |
| [koriyoshi2041/heuristic-learning-experiments](https://github.com/koriyoshi2041/heuristic-learning-experiments) | 明确提及 HL | 把整只手的摩擦变化与笔接触面的变化分开测试，也涵盖步行、谜题和规划。 | [分析 · 2026-12-30](https://github.com/koriyoshi2041/heuristic-learning-experiments/blob/1eee18e784b768a96a762386da5f245502f4fa72/EXPERIMENTS.md)<br>MIT | [X1](https://x.com/ShuaizhiC54843/status/2138211236999512437) |
| [Linzwcs/EvoPolicyGym](https://github.com/Linzwcs/EvoPolicyGym) | 明确提及 HL | 限制智能体与环境的交互预算，评估可执行策略的迭代过程。 | [工具 · 2026-09-14](https://github.com/Linzwcs/EvoPolicyGym/blob/a3d96691c2145b35d2bb80e74d9277c929815538/README.md)<br>MIT | [arXiv](https://arxiv.org/abs/2607.02440) |
| [benchflow-ai/GenesisBench](https://github.com/benchflow-ai/GenesisBench) | 关联实验 | 评估智能体对初始控制器、规划器及训练系统的修改，有与翁家翌原文对应的任务组。 | [工具 · 2026-12-09](https://github.com/benchflow-ai/GenesisBench/blob/d1989f7f23c8dc46e4971c31e6f1c794ddc87468/README.md)<br>GPL-3.0 | — |
| [THU-CST-SAST/AAArena](https://github.com/THU-CST-SAST/AAArena) | 明确提及 HL | 在持续博弈中观察智能体如何根据对手选择、回放和反馈改写程序。 | [工具 · 2026-12-18](https://github.com/THU-CST-SAST/AAArena/tree/c265e7950cbe0ac4ccad3a2d2e471c321c49e5ca/results)<br>MIT | [arXiv](https://arxiv.org/abs/2610.12341) |
| [reinainblood/RoboSWE-ADAPT](https://github.com/reinainblood/RoboSWE-ADAPT) | 相邻方向 | 评估编程智能体能否用试验记录改善机器人动作程序。 | [工具 · 2026-10-26](https://github.com/reinainblood/RoboSWE-ADAPT/tree/ea454407bc146b72685ce02c9a3ce12b2f51e94d/experiments)<br>Apache-2.0 | — |
| [mll-lab-nu/embodied-first-exam](https://github.com/mll-lab-nu/embodied-first-exam) | 相邻方向 | 覆盖不同机器人、任务集和本体的编程智能体基准，可用于比较评估接口。 | [工具 · 2026-12-25](https://github.com/mll-lab-nu/embodied-first-exam/blob/75bb0f787e39aa44653fd1e85b9586785041d648/README.md)<br>MIT | [arXiv](https://arxiv.org/abs/2611.12177) |
| [mll-lab-nu/embodied-olympics](https://github.com/mll-lab-nu/embodied-olympics) | 相邻方向 | 评估编程智能体能否持续开发和改善具身系统。 | [工具 · 2026-12-19](https://github.com/mll-lab-nu/embodied-olympics/blob/74c4ddb7b2c9ea0540ceb6fe820afc9cb8e5df11/README.md)<br>MIT | — |
| [semioz/kinetic-gym](https://github.com/semioz/kinetic-gym) | 相邻方向 | 智能体编写控制器时 MuJoCo 持续运行，决策用时会影响表现。 | [工具 · 2026-12-27](https://github.com/semioz/kinetic-gym/blob/cce39d1976065673ef0913d8a396377d9a834185/README.md)<br>Apache-2.0 | — |
| [namespace-ERI/AutonomousOptimizationArena-TrackA](https://github.com/namespace-ERI/AutonomousOptimizationArena-TrackA) | 相邻方向 | 通用优化基准，策略分区关联早期 Atari 实验。 | [工具 · 2026-07-31](https://github.com/namespace-ERI/AutonomousOptimizationArena-TrackA/tree/2130d653647088131cf59b91b3376f4f563afe0c/tracks)<br>— | — |
| [Harzva/CodeModels](https://github.com/Harzva/CodeModels) | 关联实验 | 独立程序登记库和验证工具，需逐项核对测试引入的上游模型。 | [工具 · 2026-12-29](https://github.com/Harzva/CodeModels/tree/cc58cc0672941df252eddd25f80da810c320c567/benchmarks)<br>MIT | — |
| [shangliy/code-as-model-bench](https://github.com/shangliy/code-as-model-bench) | 相邻方向 | 跨任务比较经典机器学习、纯程序模型和 C 语言实现。 | [工具 · 2026-12-30](https://github.com/shangliy/code-as-model-bench/blob/617ed595781b39e8fdbbc6e2ea6988f3bea3f290/README.md)<br>MIT | — |
| [yks23/How-Far-Can-Heuristic-Learning-Go](https://github.com/yks23/How-Far-Can-Heuristic-Learning-Go) | 明确提及 HL | 关于博弈学习曲线、程序复杂度与样本效率的论文草稿。 | [报告 · 2026-08-23](https://github.com/yks23/How-Far-Can-Heuristic-Learning-Go/blob/5490407beade66e1474361be85e3269c349f9e98/main.tex)<br>— | — |
| [Quriosity-agent/articles](https://github.com/Quriosity-agent/articles) | 关联实验 | 通过图像分类逐例对照，分析同一修改怎样修复一批样本又破坏另一批。 | [报告 · 2026-12-30](https://github.com/Quriosity-agent/articles/blob/6f2062b034f5e7c07d6019329649f27c27f93653/2026-12-29/2026-12-29-heuristic-learning-code-as-model-en.md)<br>— | — |

<a id="vision"></a>

## 视觉、生成与图形学

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) | 明确提及 HL | Tiny ImageNet 规则分类实验，第二阶段报告了增加规则后的训练与验证落差。 | [实现 · 2026-05-25](https://github.com/xisen-w/hl-imagenet/blob/64cf016273a511edf1b89a8620b2c9dc996c7b11/docs/phase2/blog.md)<br>— | [X1](https://x.com/learningPikachu/status/2054186951616397583) · [X2](https://x.com/learningPikachu/status/2054189494207693244) · [X3](https://x.com/learningPikachu/status/2058748470299619503) · [X4](https://x.com/Trinkle23897/status/2058754170241585639) · [X5](https://x.com/learningPikachu/status/2058756052162609601) · [X6](https://x.com/learningPikachu/status/2058756236523262047) |
| [jacksonjp0311-gif/hl-imagenet](https://github.com/jacksonjp0311-gif/hl-imagenet) | 关联实验 | 沿用上游实验的分支，补充归因诊断和未采纳改动的记录。 | [分析 · 2026-05-13](https://github.com/jacksonjp0311-gif/hl-imagenet/tree/f62ac2e5bbf2ce4153bacb7a66639ec0109cb9d5/docs)<br>— | [X1](https://x.com/unifiedenergy11/status/2054197597032546454) · [X2](https://x.com/unifiedenergy11/status/2054537333412712515) |
| [shentonyan/heuristic-learning-imagenet](https://github.com/shentonyan/heuristic-learning-imagenet) | 明确提及 HL | 扩展翁家翌的 ImageNet 流程，提供归档结果和重放说明。 | [实现 · 2026-12-28](https://github.com/shentonyan/heuristic-learning-imagenet/blob/28f47124797c680a9e138b79ab47244974a40ccc/REPRODUCE.md)<br>— | — |
| [dangxingyu/few-shot-imagenet](https://github.com/dangxingyu/few-shot-imagenet) | 关联实验 | 考察小样本条件，重新拟合早期图像特征并与学习基线对照。 | [实现 · 2026-12-27](https://github.com/dangxingyu/few-shot-imagenet/blob/9c879525f0146afd19c1cf263f4acdb5583cca40/handwritten.py)<br>MIT | — |
| [ChannelMinusOne/cat-or-elephant](https://github.com/ChannelMinusOne/cat-or-elephant) | 关联实验 | 通过交互分类示例观察影响决策的视觉线索。 | [实现 · 2026-12-26](https://github.com/ChannelMinusOne/cat-or-elephant/blob/37ca8a4dde55249c9981d7dbb22888268814576a/look.py)<br>MIT | — |
| [ZemingL/Maskless](https://github.com/ZemingL/Maskless) | 关联实验 | 从首帧掩码向后跟踪视频中的物体，示例也展示了目标丢失。 | [实现 · 2026-12-29](https://github.com/ZemingL/Maskless/blob/306994860edf42668151c2e1e3fcf6d4d14b67cc/kernel_readable.py)<br>— | — |
| [XiaobenLi00/tiny-face-landmarks](https://github.com/XiaobenLi00/tiny-face-landmarks) | 关联实验 | 比较不同源码预算下的人脸关键点定位，计入内嵌参数。 | [实现 · 2026-12-29](https://github.com/XiaobenLi00/tiny-face-landmarks/blob/65646595bcce54d801532fe98918b4a1448197a8/face4k_readable.py)<br>— | — |
| [SnowingFox/flashface-numpy](https://github.com/SnowingFox/flashface-numpy) | 明确提及 HL | NumPy 人脸识别，公开评估协议，需关注参考图像的使用方式。 | [实现 · 2026-12-30](https://github.com/SnowingFox/flashface-numpy/blob/7e59c8af3df0c6a878aa13664cce20ab08b3b1e4/PROTOCOL.md)<br>— | — |
| [YesianRohn/ocr-without-neural-nets](https://github.com/YesianRohn/ocr-without-neural-nets) | 关联实验 | 比较手工 OCR 特征、拟合预测器与常规文字识别引擎。 | [实现 · 2026-12-30](https://github.com/YesianRohn/ocr-without-neural-nets/blob/587aabab02e1996a672d336d1a97a3369655be3e/benchmark.py)<br>— | — |
| [ArtificialZeng/InkMatch](https://github.com/ArtificialZeng/InkMatch) | 关联实验 | 用笔画变形匹配单样本字符，在新划分上与归档基线比较。 | [实现 · 2026-12-30](https://github.com/ArtificialZeng/InkMatch/blob/48df330dd15231bd13db6aa68def0452f4336627/README.md)<br>MIT | — |
| [a-little-hoof/beating-neural-nets-in-generation](https://github.com/a-little-hoof/beating-neural-nets-in-generation) | 关联实验 | 用程序生成 CIFAR-10 和 ImageNet64 图像，质量得分需结合覆盖率看。 | [实现 · 2026-12-29](https://github.com/a-little-hoof/beating-neural-nets-in-generation/blob/46ab4d92d75df611eee744e859361332ad8def49/initial_prompt.md)<br>— | [X1](https://x.com/XiaoyuW9401147/status/2137818236578406508) · [X2](https://x.com/XiaoyuW9401147/status/2137818238243467651) · [X3](https://x.com/XiaoyuW9401147/status/2137827919502442714) |
| [henry123-boy/heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field) | 关联实验 | 在字节预算下用程序表示单个三维场景，评估这些场景的新视角合成。 | [实现 · 2026-12-30](https://github.com/henry123-boy/heuristic-code-field/tree/8a318a1c8836d28eb4e4a90b79b0fe0476afcfa6/fields)<br>MIT | [X1](https://x.com/YuxiXiaohenry/status/2138040038772662619) · [X2](https://x.com/YuxiXiaohenry/status/2138040042321023103) · [X3](https://x.com/YuxiXiaohenry/status/2138083000248397902) · [X4](https://x.com/YuxiXiaohenry/status/2138094156035588446) |
| [Trinkle23897/Computational-Graphics-THU-2018](https://github.com/Trinkle23897/Computational-Graphics-THU-2018) | 关联实验 | 作者在 X 上讨论渲染算法迭代时引用的图形学仓库。 | [实现 · 2026-08-14](https://github.com/Trinkle23897/Computational-Graphics-THU-2018/blob/725af8f5ddea05f597231f1f1416567934a2f973/README.md)<br>MIT | [X1](https://x.com/Trinkle23897/status/2137579905693135005) |
| [CoreSheep/MNIST-Under-1KB-Without-Neural-Nets](https://github.com/CoreSheep/MNIST-Under-1KB-Without-Neural-Nets) | 关联实验 | 按体积约束做手写数字识别，核对预测程序的计量范围。 | [实现 · 2026-12-28](https://github.com/CoreSheep/MNIST-Under-1KB-Without-Neural-Nets/blob/e09413711f227d591508bc6e7f9ba263451959e7/predict.py)<br>— | — |
| [jiangyinzuo/code-golf](https://github.com/jiangyinzuo/code-golf) | 明确提及 HL | 用内嵌参数的小程序对 Quick, Draw! 简笔画分类。 | [实现 · 2026-12-29](https://github.com/jiangyinzuo/code-golf/tree/6a4f32d44653e9e044eaee1de31e342ec53af34d/quickdraw-doodles)<br>— | — |

<a id="language"></a>

## 语言、音频与文档处理

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [Saidgurbuz/table-extract-hl](https://github.com/Saidgurbuz/table-extract-hl) | 明确提及 HL | 用几何规则和拟合树恢复表格网格及合并单元格，树参数属于方案的一部分。 | [实现 · 2026-12-28](https://github.com/Saidgurbuz/table-extract-hl/tree/4b3fe55fdae278868ec80ceccefa34ce51d52c38/table_extract_hl)<br>— | — |
| [sragnarsson/pdf2epub-hl](https://github.com/sragnarsson/pdf2epub-hl) | 明确提及 HL | 为 PDF 转 EPUB 搜索版式规则，保留开发中的取舍记录。 | [实现 · 2026-12-30](https://github.com/sragnarsson/pdf2epub-hl/tree/388cd4c18d25cc76552ebc34251096b1ce06a931/policy)<br>— | — |
| [lyra-one/hl-webxtract](https://github.com/lyra-one/hl-webxtract) | 明确提及 HL | 迭代浏览器端正文和文档元数据抽取规则。 | [实现 · 2026-12-30](https://github.com/lyra-one/hl-webxtract/tree/ca08c97d28159acc0e7edece7bfacc7008bb3fe8/src)<br>MIT | — |
| [SaladDay/heuristic-nlp](https://github.com/SaladDay/heuristic-nlp) | 关联实验 | 英译中规则实验，新增规则需通过单独的验收流程。 | [实现 · 2026-12-28](https://github.com/SaladDay/heuristic-nlp/blob/ce4ed4a58464660b6f69a0a493d23137207ed401/BENCHMARK.md)<br>— | — |
| [krisgale34/micro-langid](https://github.com/krisgale34/micro-langid) | 关联实验 | 小型语种识别器，提供可查看的特征计数、网页演示及基准。 | [实现 · 2026-12-28](https://github.com/krisgale34/micro-langid/blob/306b9e4463ada92012d0cd8b4dd2c09d96bce7ad/benchmark.py)<br>— | [X1](https://x.com/heydengai/status/2137525329367589094) · [X2](https://x.com/heydengai/status/2137525430764945507) |
| [qianlihuang/hl-lm](https://github.com/qianlihuang/hl-lm) | 明确提及 HL | 以验证集每字节比特数为指标的语言建模挑战，明确规定提交条件。 | [工具 · 2026-12-30](https://github.com/qianlihuang/hl-lm/blob/53f6d7b1bac631ca52229d5e2040b833355cfba9/RULES.md)<br>MIT | — |
| [Zhuohao-Li/hl-agi](https://github.com/Zhuohao-Li/hl-agi) | 明确提及 HL | 根据失败记录改写策略，语音实验在推理时仍需拟合过的统计模型。 | [实现 · 2026-12-30](https://github.com/Zhuohao-Li/hl-agi/tree/0cd83d5bedccd590efe5bec782ed4df373aa9e64/experiments)<br>— | — |
| [swagshaw/kws-without-neural-nets](https://github.com/swagshaw/kws-without-neural-nets) | 关联实验 | 用手工声学特征和最小二乘做关键词检测，仓库含拟合参数。 | [实现 · 2026-12-30](https://github.com/swagshaw/kws-without-neural-nets/blob/a76b168a8a3f99d0f4fe4d79caaaf6ff1167b4f8/kws.py)<br>MIT | — |
| [nickfast2025/AlgoDig](https://github.com/nickfast2025/AlgoDig) | 关联实验 | 将经典图像表示迁移到孤立词识别，并记录实验过程。 | [实现 · 2026-12-29](https://github.com/nickfast2025/AlgoDig/tree/3e9464a9bf4a72b1f8e731c4498b12c153655472/digs)<br>MIT | — |
| [LIHUA919/tiny-vad-hl](https://github.com/LIHUA919/tiny-vad-hl) | 相邻方向 | 调整信号处理规则与常数，构建两种流式语音活动检测器。 | [实现 · 2026-12-30](https://github.com/LIHUA919/tiny-vad-hl/blob/bc5ec828f6ab7007d8f200bf07b2b5e9beeeaf9a/METHODS.md)<br>MIT | — |
| [huggingface/pybot](https://github.com/huggingface/pybot) | 相邻方向 | X 讨论中的公开聊天程序基线，翁家翌所称的改进版本需另查。 | [基线 · 2026-11-16](https://github.com/huggingface/pybot/blob/7d63c7fbebb44c7e466e5c8b5c1f341ab767929e/pybot.py)<br>Apache-2.0 | [X1](https://x.com/Trinkle23897/status/2136948086408921100) · [X2](https://x.com/gamccarthy/status/2136954864144105604) |
| [Mahdikalantari555/Blooduck](https://github.com/Mahdikalantari555/Blooduck) | 相邻方向 | 作者已宣布结束该项目，其中的字节预测实验比较了上下文混合与神经模型。 | [报告 · 2026-12-28](https://github.com/Mahdikalantari555/Blooduck/blob/10ab734691ef1582dcb088f7dacba97155c59645/RESULTS.md)<br>— | — |
| [shanec7825/project-shijing](https://github.com/shanec7825/project-shijing) | 相邻方向 | 手工构造诗歌 Transformer，可追踪统计投影的来源，表示中仍含权重。 | [实现 · 2026-12-29](https://github.com/shanec7825/project-shijing/tree/f8e9359a25c65f74d3593e1a358dae96133bd3b9/B)<br>MIT | — |

<a id="games"></a>

## 游戏、谜题与推理

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [zpjbtdjm/pong-heuristic-learning](https://github.com/zpjbtdjm/pong-heuristic-learning) | 明确提及 HL | 保留多轮智能体改写的 Pong 策略，用评估种子核对适用范围。 | [实现 · 2026-06-07](https://github.com/zpjbtdjm/pong-heuristic-learning/blob/c81573d573b183f02d9437dadf9b63d886655d2d/eval_policy_archive.py)<br>— | — |
| [Hchnr/XiangqiHL](https://github.com/Hchnr/XiangqiHL) | 明确提及 HL | 象棋引擎，包含开发对局、独立裁判和版本筛选。 | [实现 · 2026-12-30](https://github.com/Hchnr/XiangqiHL/tree/b572003c62d15a84c337da3cbaf96a1e041cb152/arena)<br>— | — |
| [carpenter-h/ARC-HL](https://github.com/carpenter-h/ARC-HL) | 明确提及 HL | 为 ARC 搜索能解释样例的程序，ARC-AGI-1 的主要数字针对训练题。 | [实现 · 2026-12-30](https://github.com/carpenter-h/ARC-HL/tree/8c55b6d9893664e87e9f2d6275b53bc49cfa2b36/arc_heuristic)<br>— | — |
| [Mininglamp-AI/polyphony-arc-3](https://github.com/Mininglamp-AI/polyphony-arc-3) | 明确提及 HL | 用语言模型、工具和检查器构建 ARC-AGI-3 启发式系统，运行中仍调用模型。 | [实现 · 2026-07-06](https://github.com/Mininglamp-AI/polyphony-arc-3/tree/9bb384c25d1bc95501cb08a124af7871c9ea24eb/arc_hs)<br>— | — |
| [hushicai/heuristic-learning-snake](https://github.com/hushicai/heuristic-learning-snake) | 明确提及 HL | 贪吃蛇策略与裁判分离，便于逐轮检查。 | [实现 · 2026-05-09](https://github.com/hushicai/heuristic-learning-snake/blob/23e36b0eb0d155f35f15486c2519143643c166c2/policy.py)<br>— | — |
| [Mrchen116/snake-arena-hl-trainer](https://github.com/Mrchen116/snake-arena-hl-trainer) | 明确提及 HL | 另一套贪吃蛇试验环境，含评估协议和实验目录。 | [工具 · 2026-05-26](https://github.com/Mrchen116/snake-arena-hl-trainer/blob/64a18c44f0fbdbdcaf80fddff18f40d17bf64817/EVAL_PROTOCOL.md)<br>— | — |
| [ChesterHsieh/Always_try_to_learn](https://github.com/ChesterHsieh/Always_try_to_learn) | 明确提及 HL | 综合学习仓库里的一项 LunarLander-v3 实验，对照规则策略和学习策略。 | [实现 · 2026-09-30](https://github.com/ChesterHsieh/Always_try_to_learn/blob/d527f13db2c3cbea65f97edf6921d4a570808cbf/README.md)<br>— | — |
| [Luoject/software_as_llm](https://github.com/Luoject/software_as_llm) | 明确提及 HL | 智能体迭代月球着陆程序，附 PPO 对照和开发笔记。 | [实现 · 2026-05-17](https://github.com/Luoject/software_as_llm/blob/91053c6c12282e1c8610f4120afd04ab37bc4a03/HL_and_HS.md)<br>— | — |
| [devfun-org/poker-arena-starter-kit](https://github.com/devfun-org/poker-arena-starter-kit) | 明确提及 HL | 通过对局反馈指导智能体修改博弈程序的入门工具。 | [工具 · 2026-05-29](https://github.com/devfun-org/poker-arena-starter-kit/blob/fc19bb25e9c6e8fabc26099d6a767241fc99fc2f/SKILL.md)<br>MIT | — |
| [chchiuleroy/doudizhu-hl](https://github.com/chchiuleroy/doudizhu-hl) | 明确提及 HL | 使用相同发牌种子评估斗地主策略，按角色分别统计。 | [实现 · 2026-11-27](https://github.com/chchiuleroy/doudizhu-hl/blob/e7f18fd9e3129e80e2833547af52d2faafbadbe5/compare.py)<br>MIT | — |
| [chchiuleroy/thirteen-poker](https://github.com/chchiuleroy/thirteen-poker) | 明确提及 HL | 通过模拟牌局评估十三张的牌型排列策略。 | [实现 · 2026-12-17](https://github.com/chchiuleroy/thirteen-poker/tree/bde4a3bac025def45df1f2e2e008bf29020e8135/sim)<br>MIT | — |
| [chchiuleroy/darkchess_npc-with-hl](https://github.com/chchiuleroy/darkchess_npc-with-hl) | 明确提及 HL | 记录暗棋决策规则演进，含 Python 与浏览器实现。 | [实现 · 2026-08-06](https://github.com/chchiuleroy/darkchess_npc-with-hl/blob/7d3208feb7dde46a8f88b7f1a16055207d709874/VERSION_LOG.md)<br>MIT | — |
| [chchiuleroy/pachislot_mali_by_hl_design](https://github.com/chchiuleroy/pachislot_mali_by_hl_design) | 相邻方向 | 用仿真检查游戏规则改变后结果分布如何变化。 | [实现 · 2026-12-11](https://github.com/chchiuleroy/pachislot_mali_by_hl_design/blob/88a923b8c2fd978f82ac5689dda342b455c49b2f/VERSION_LOG.md)<br>MIT | — |
| [evancbarnett/orbit-wars](https://github.com/evancbarnett/orbit-wars) | 相邻方向 | 结合对局回放与固定种子比赛改进确定性游戏智能体。 | [实现 · 2026-06-13](https://github.com/evancbarnett/orbit-wars/tree/6b1edb42826f3c28512764fd5c3775a9a6394012/research)<br>MIT | — |
| [neelTheCoder/tiny-2048](https://github.com/neelTheCoder/tiny-2048) | 关联实验 | 在源码体积限制下做期望极大搜索。首帖成绩需结合第二批测试阅读。 | [实现 · 2026-12-30](https://github.com/neelTheCoder/tiny-2048/blob/5777d6a9ea489d36350f9353a21442c61d4ba4bc/ITERATIONS.md)<br>MIT | [X1](https://x.com/neelahuja123/status/2137975408578482280) · [X2](https://x.com/neelahuja123/status/2137975411904807367) |
| [muto404/1-byte-rock-paper-scissors](https://github.com/muto404/1-byte-rock-paper-scissors) | 关联实验 | 预测石头剪刀布下一步，一字节指模型文件大小。 | [实现 · 2026-12-29](https://github.com/muto404/1-byte-rock-paper-scissors/tree/8c147a564befdd72fac26aa94c41db32c96ee10b/bench)<br>MIT | — |
| [chinaflowdev/blind-cube-robot](https://github.com/chinaflowdev/blind-cube-robot) | 相邻方向 | 由贴纸状态求解魔方，单文件求解器没有覆盖完整实机操作。 | [实现 · 2026-12-29](https://github.com/chinaflowdev/blind-cube-robot/blob/d349d9fbe073aa81d0fecfbaa30b1e8aebf2b14f/heuristic.py)<br>— | — |
| [SakanaAI/drq](https://github.com/SakanaAI/drq) | 相邻方向 | Digital Red Queen 在对抗环境中根据其他程序的表现演化程序。 | [实现 · 2026-01-13](https://github.com/SakanaAI/drq/blob/6b2f4459f9dc53f3e533ed5f1263129df71067d7/README.md)<br>Apache-2.0 | [arXiv](https://arxiv.org/abs/2601.03335) |
| [Lawnsonic/lawnsonic-poker-agent](https://github.com/Lawnsonic/lawnsonic-poker-agent) | 相邻方向 | 对局程序工具包的衍生版本，增加策略笔记与评分检查。 | [实现 · 2026-10-08](https://github.com/Lawnsonic/lawnsonic-poker-agent/blob/19086214e907e1ceaac1d5119e57bf87d5eaec30/STRATEGY.md)<br>MIT | — |
| [LolExile/arenadev_poker](https://github.com/LolExile/arenadev_poker) | 相邻方向 | 基于同一博弈工具包，增加决策分析和开发记录。 | [实现 · 2026-06-03](https://github.com/LolExile/arenadev_poker/blob/b73b2f9630cc509b96b83f816273040b885095b9/PROGRESS.md)<br>MIT | — |
| [travelfromfuture/poker-bot](https://github.com/travelfromfuture/poker-bot) | 相邻方向 | 基于同一入门工具包的策略示例。 | [实现 · 2026-05-30](https://github.com/travelfromfuture/poker-bot/blob/8332dd42a001df56f8457ec6d468bce07b0e1662/poker_strategy.py)<br>MIT | — |

<a id="science"></a>

## 科学计算、表格预测与优化

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) | 明确提及 HL | FluidGym 与 BEACON 控制任务。仓库主要提供提示词和目标，结果见研究原文。 | [协议 · 2026-05-27](https://github.com/DonsetPG/fluid-heuristic-learning/tree/3a947219d30c27f0de5067fe54561a401cfd1d12/all_prompt_markdowns)<br>— | [arXiv](https://arxiv.org/abs/2607.11565) · [X1](https://x.com/pg_dons/status/2056411691026354654) · [X2](https://x.com/pg_dons/status/2056411926016528394) · [X3](https://x.com/pg_dons/status/2056412100180750641) · [X4](https://x.com/pg_dons/status/2056412223329669168) · [X5](https://x.com/pg_dons/status/2056412307614290146) · [X6](https://x.com/pg_dons/status/2064623617783066697) |
| [LZF1111/hl-rsi-bubble-column](https://github.com/LZF1111/hl-rsi-bubble-column) | 明确提及 HL | 通过计算流体力学仿真评估鼓泡塔控制程序的改动，并与 SAC 比较。 | [实现 · 2026-10-16](https://github.com/LZF1111/hl-rsi-bubble-column/tree/85d4f509ed1d269fbc7d3a4776b8217adbea834f/src)<br>— | — |
| [JGong-CatenaryGong/beating-schnet-without-neural-nets](https://github.com/JGong-CatenaryGong/beating-schnet-without-neural-nets) | 明确提及 HL | 智能体在 QM9 能量预测上搜索程序，最终回归仍依赖拟合系数。 | [实现 · 2026-12-30](https://github.com/JGong-CatenaryGong/beating-schnet-without-neural-nets/blob/ac3d38422b17661625d6a886a153f0ec47b34fbc/evaluate_snapshot.py)<br>— | — |
| [NJUAgent/Heuristic-Learning-Tabular](https://github.com/NJUAgent/Heuristic-Learning-Tabular) | 明确提及 HL | 表格欺诈预测采用符号表达式，其中一条蒸馏路线使用神经教师模型。 | [实现 · 2026-12-28](https://github.com/NJUAgent/Heuristic-Learning-Tabular/blob/15103b96bc80495245ba436435323a14a2595aaa/symbolic_full.py)<br>MIT | — |
| [linnnnCTCT/biology-heuristic-learning](https://github.com/linnnnCTCT/biology-heuristic-learning) | 明确提及 HL | 序列预测实验记录了相对常规学习基线未能建立优势的结果。 | [分析 · 2026-12-28](https://github.com/linnnnCTCT/biology-heuristic-learning/blob/29072141902464a2109daa930ab849e5d4ace10b/METHOD.md)<br>— | — |
| [MPU-Li-OmicsLab/medical-heuristic-learning](https://github.com/MPU-Li-OmicsLab/medical-heuristic-learning) | 明确提及 HL | 研究类别不平衡下的可解释分类规则，未由此推断临床可用性。 | [实现 · 2026-12-24](https://github.com/MPU-Li-OmicsLab/medical-heuristic-learning/blob/ab7f2913fe3f54d292afa7c16b1f808dc4936ec2/example_inference.py)<br>Apache-2.0 | [arXiv](https://arxiv.org/abs/2606.16337) |
| [ZeroDevi1/HL-ECG](https://github.com/ZeroDevi1/HL-ECG) | 明确提及 HL | 以心搏模板和岭回归研究心电标签预测，发布物包含拟合参数。 | [实现 · 2026-12-29](https://github.com/ZeroDevi1/HL-ECG/tree/688f9e9ab75b9aec89d4e4be58913091971911d2/scripts)<br>MIT | — |
| [Open-SSI/life.zip](https://github.com/Open-SSI/life.zip) | 关联实验 | 多种生物尺度的紧凑预测器，仓库与 X 帖展示的具体示例有别。 | [实现 · 2026-12-28](https://github.com/Open-SSI/life.zip/tree/42eefb8a0093ca97e94ba02d44d1f433da062ace/rules)<br>— | [X1](https://x.com/yibo_02/status/2137397696864342398) |
| [chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-wit…](https://github.com/chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-with-Heuristic-Learning-Sequential-Bayesian-Inference) | 明确提及 HL | 为统计风电预测流程添加可编辑的策略层。 | [实现 · 2026-06-12](https://github.com/chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-with-Heuristic-Learning-Sequential-Bayesian-Inference/blob/f2a533ec62fa645901a73dc4f1018dce916ba60c/README.md)<br>MIT | — |
| [chchiuleroy/Random_fatigue_limit-full_baysian_infer…](https://github.com/chchiuleroy/Random_fatigue_limit-full_baysian_inference-data_augmentation-heuristic_learning) | 关联实验 | 将基于反馈的策略搜索用于疲劳极限数据拟合。 | [实现 · 2026-10-30](https://github.com/chchiuleroy/Random_fatigue_limit-full_baysian_inference-data_augmentation-heuristic_learning/blob/d4795e17af049b43e902b9677287a3ecbc326c19/README.md)<br>MIT | — |
| [LucianoXu/AI4SMT](https://github.com/LucianoXu/AI4SMT) | 明确提及 HL | 编码智能体调整求解器启发式规则，同时跟踪正确性与基准得分。 | [实现 · 2026-06-12](https://github.com/LucianoXu/AI4SMT/tree/f776e73ff722d2f92a56d98307724b4b95a5cb7b/docs)<br>— | — |
| [nico-koltermann/LitCEoH](https://github.com/nico-koltermann/LitCEoH) | 相邻方向 | 在启发式优化算法演化中比较不同的上下文来源。 | [实现 · 2025-06-05](https://github.com/nico-koltermann/LitCEoH/blob/7498ab841c25f75567359a382ffdb36a1f36f9eb/README.md)<br>MIT | — |

<a id="tools"></a>

## 智能体迭代与开发工具

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [zzzeal2026/heuristic-learning-loop](https://github.com/zzzeal2026/heuristic-learning-loop) | 明确提及 HL | 多次独立会话从同一程序出发，按固定开发指标选择下一版。 | [工具 · 2026-12-28](https://github.com/zzzeal2026/heuristic-learning-loop/blob/78ea3e56b0edb33d1c3f1218cf98f65b350f08d5/SKILL.md)<br>— | — |
| [nittygritty-zzy/heuristic-learning-kit](https://github.com/nittygritty-zzy/heuristic-learning-kit) | 明确提及 HL | 面向 Claude Code 的模板，分开记录策略、实验与验证。 | [工具 · 2026-08-27](https://github.com/nittygritty-zzy/heuristic-learning-kit/tree/be2e0f17e0efeb848f42ab3afa136624f1aa1b2b/templates)<br>MIT | — |
| [zgdllt/heuristic-learning-plugin](https://github.com/zgdllt/heuristic-learning-plugin) | 明确提及 HL | 面向 Codex 的插件，在迭代优化时记录证据。 | [工具 · 2026-07-12](https://github.com/zgdllt/heuristic-learning-plugin/tree/1d869e3a70d1a7fc09587d03f1b40e1050f62d14/plugins)<br>MIT | — |
| [sragnarsson/hl-template](https://github.com/sragnarsson/hl-template) | 明确提及 HL | 可复用的策略和裁判结构，分别记录采纳与拒绝的修改。 | [工具 · 2026-12-30](https://github.com/sragnarsson/hl-template/tree/928476a98215b4e35dbcd5f004ef100b95fb7f69/referee)<br>— | — |
| [wonderful-0803/hl-framework](https://github.com/wonderful-0803/hl-framework) | 明确提及 HL | 在本地管理验收条件、冻结版本和对照样本。 | [工具 · 2026-12-30](https://github.com/wonderful-0803/hl-framework/tree/b27266d89f21748b94a522a276b0db8fb4844d83/hl)<br>MIT | — |
| [Beckettsapere824/program-space](https://github.com/Beckettsapere824/program-space) | 明确提及 HL | 本地验证器按复杂度预算筛选改动，附预先写明的协议。 | [工具 · 2026-12-29](https://github.com/Beckettsapere824/program-space/blob/18757d02f207ef30ab1aeec4d597e598f6c47599/PROTOCOL.md)<br>MIT | — |
| [StefanRohringer/loopback-hl](https://github.com/StefanRohringer/loopback-hl) | 明确提及 HL | 将残余错误转化为候选规则改动，并区分不同智能体的职责。 | [工具 · 2026-12-29](https://github.com/StefanRohringer/loopback-hl/tree/e61c144dabfe36b26b4c840a96a801c1f357a0b1/loopback_hl)<br>MIT | — |
| [yzhu319/outer_loop](https://github.com/yzhu319/outer_loop) | 关联实验 | 研究冻结模型编辑程序时，提议、含噪反馈和筛选方式对结果的影响。 | [工具 · 2026-09-08](https://github.com/yzhu319/outer_loop/tree/5522839c2553c7ac667d6d092ed285dff4f88798/experiments)<br>— | — |
| [SMU-DIGA/drsi-anything-programme](https://github.com/SMU-DIGA/drsi-anything-programme) | 关联实验 | 研究游戏和谜题中可执行程序的代际改进，可先看实验设计。 | [报告 · 2026-12-27](https://github.com/SMU-DIGA/drsi-anything-programme/blob/fcb53ff728c9b985bb07a87233c05ee6cd2c3692/design.md)<br>MIT | — |
| [scaling-group/escher-loop](https://github.com/scaling-group/escher-loop) | 相邻方向 | 研究任务智能体和优化器相互改进的闭环。 | [工具 · 2026-05-12](https://github.com/scaling-group/escher-loop/blob/acc8241e10058bf8ea1b1ea5299efc4eaf054e1f/README.md)<br>MIT | [arXiv](https://arxiv.org/abs/2604.23472) |
| [vastaq/heuristic-eval](https://github.com/vastaq/heuristic-eval) | 关联实验 | 保存评测样例、证据与取舍，供后续迭代使用。 | [工具 · 2026-06-05](https://github.com/vastaq/heuristic-eval/tree/b6ad46969879677218edde9d97859b28aa8e8b07/skills)<br>MIT | — |
| [rrrKK318/mini_hl_lab](https://github.com/rrrKK318/mini_hl_lab) | 明确提及 HL | 通过小型虚拟环境说明回放、记忆与回归测试的作用。 | [工具 · 2026-05-18](https://github.com/rrrKK318/mini_hl_lab/blob/42b97cbeedd8bd41946eb85634233b80af61ae55/main.py)<br>— | — |
| [felixlark/heuristic-learning](https://github.com/felixlark/heuristic-learning) | 明确提及 HL | 中文启发式学习课程与动手笔记。 | [报告 · 2026-12-30](https://github.com/felixlark/heuristic-learning/blob/a1699a278c957fd6f37b9e6472be5051342a9676/README.md)<br>— | — |
| [wangleye/skillmentor](https://github.com/wangleye/skillmentor) | 明确提及 HL | 研究强模型反馈如何在验证重试后转化为可复用技能。 | [工具 · 2026-05-11](https://github.com/wangleye/skillmentor/tree/3102a6060b4486af42f5cf066bd8ed0a613df09f/feedback)<br>— | — |
| [timwhitez/harness-evolver](https://github.com/timwhitez/harness-evolver) | 明确提及 HL | 基于任务验证结果修改编程智能体的运行框架。 | [工具 · 2026-12-15](https://github.com/timwhitez/harness-evolver/tree/01034ce0b8400f98ec3c49709dd26e8b574d2808/bench)<br>MIT | — |
| [LiuChaoXD/LBG](https://github.com/LiuChaoXD/LBG) | 明确提及 HL | 智能体围绕固定评估器改写技能，并记录每轮结果。 | [工具 · 2026-08-05](https://github.com/LiuChaoXD/LBG/tree/ed511107d695cd4bfab168a81f25f2ba0ef3f2bd/hl)<br>— | — |
| [yellowstonely/weight-free-adapt](https://github.com/yellowstonely/weight-free-adapt) | 明确提及 HL | 固定模型权重，对比程序改写、提示词演化与上下文路由。 | [分析 · 2026-05-19](https://github.com/yellowstonely/weight-free-adapt/tree/a23c2e557e4f04d6322ded74c9e97ada22c35983/experiments)<br>— | — |
| [Ki-Seki/jev-heuristic-adapter](https://github.com/Ki-Seki/jev-heuristic-adapter) | 关联实验 | 将固定决策样例编译为 Jev 接口可复用的规则。 | [工具 · 2026-11-25](https://github.com/Ki-Seki/jev-heuristic-adapter/tree/5c340a4eed550b192601a0afcb1e92112650f338/src)<br>— | — |
| [MessyLab/Workflow-Learning-Agent-Runtime](https://github.com/MessyLab/Workflow-Learning-Agent-Runtime) | 关联实验 | 从运行轨迹与反馈中提炼可复用的工作流程修改。 | [工具 · 2026-06-09](https://github.com/MessyLab/Workflow-Learning-Agent-Runtime/tree/b1c14d5d950386a66bb507f179fb033293479321/wla)<br>— | — |
| [nightwhite/noesis](https://github.com/nightwhite/noesis) | 相邻方向 | 提供紧凑方言以描述显式规则与参数的编程语言。 | [工具 · 2026-12-30](https://github.com/nightwhite/noesis/tree/7aca9204522c17fec4ca32841a48cf821a88696b/docs)<br>— | — |
| [KE7/helix](https://github.com/KE7/helix) | 相邻方向 | 按评估反馈演化整仓程序，关联的 RHO 研究将搜索用于机器人策略。 | [工具 · 2026-11-23](https://github.com/KE7/helix/tree/417ef2eacbe84acfe40545ad93bd5a7036ff096c/examples)<br>BSD-3-Clause | [arXiv](https://arxiv.org/abs/2606.16458) · [X1](https://x.com/matei_zaharia/status/2137367710942273663) |

<a id="applications"></a>

## 研究工具与其他应用

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [JerryLi1218/paper-heuristic-system](https://github.com/JerryLi1218/paper-heuristic-system) | 关联实验 | 在改稿时跟踪论断变更、支撑证据和回归检查。 | [工具 · 2026-05-10](https://github.com/JerryLi1218/paper-heuristic-system/tree/5b171ece85151acbe335dbbd59deb5e3b7f5dad8/docs)<br>MIT | — |
| [AMAPVOICE/GrowLoop](https://github.com/AMAPVOICE/GrowLoop) | 明确提及 HL | 从人工标注迭代对话评价规则，仓库提供论文。 | [报告 · 2026-06-23](https://github.com/AMAPVOICE/GrowLoop/blob/62e170d2f70bcae7442c83f392de7965ea9c6510/README.md)<br>— | [arXiv](https://arxiv.org/abs/2605.28882) |
| [jamessfbay/PERFIT-Bench](https://github.com/jamessfbay/PERFIT-Bench) | 明确提及 HL | 在检索实验中分开统计新找回的证据和规则改动造成的退步。 | [分析 · 2026-12-30](https://github.com/jamessfbay/PERFIT-Bench/blob/d2b908f6b4226a6aa1ddeea865a2b4a931ac28e3/HEURISTIC_LOOP.md)<br>— | — |
| [EpsilonHQ/hl-log-compiler](https://github.com/EpsilonHQ/hl-log-compiler) | 相邻方向 | 将修改范围限制在一份带低置信回退的 C++ 日志分类策略上。 | [实现 · 2026-12-27](https://github.com/EpsilonHQ/hl-log-compiler/blob/d3440f481c9e5719924dd707f21c76d588be63c2/policy.cpp)<br>— | — |
| [misdolicc/archive-classifier](https://github.com/misdolicc/archive-classifier) | 明确提及 HL | 按现有目录结构改写可复用的文档归类规则。 | [工具 · 2026-12-30](https://github.com/misdolicc/archive-classifier/tree/c910f4cee6effd8bbb803a6416f0cafb3a2eccde/templates)<br>— | — |
| [s010mn/AtmaPlot](https://github.com/s010mn/AtmaPlot) | 明确提及 HL | 研究如何按规则生成可编辑科研图表，并记录实验取舍。 | [工具 · 2026-12-30](https://github.com/s010mn/AtmaPlot/blob/a38db8e5baf6c655ac568f2516c7e1c47a58cb09/docs/wayfinder.md)<br>— | — |
| [Br0kenSmi1e/gristmill-heuristics](https://github.com/Br0kenSmi1e/gristmill-heuristics) | 关联实验 | 编译器项目保留了较早的启发式学习实验和失败记录。 | [实现 · 2026-11-04](https://github.com/Br0kenSmi1e/gristmill-heuristics/tree/473e094fd9f1cd432edcb5ba5d37fafc7a91ff87/archive)<br>— | — |
| [Jnnndjjsnxbhhunheng/PlaybookMate](https://github.com/Jnnndjjsnxbhhunheng/PlaybookMate) | 相邻方向 | 以文件记录运行策略，配合反馈追踪和修改规则。 | [工具 · 2026-06-21](https://github.com/Jnnndjjsnxbhhunheng/PlaybookMate/tree/9a53427f8f659aa87cc1e83608d897bc1129f3a2/praxis)<br>— | — |
| [timmyyuan/heuris](https://github.com/timmyyuan/heuris) | 关联实验 | 从可复用的源码事实和可回放样例中迭代静态分析规则。 | [工具 · 2026-05-18](https://github.com/timmyyuan/heuris/tree/369f7dcbe6cc5af0f70332eb0c77026f5e4f7364/rules)<br>— | — |
| [zcs366/ita](https://github.com/zcs366/ita) | 关联实验 | 在程序表示研究中采用原文的回归测试思路。 | [工具 · 2026-05-22](https://github.com/zcs366/ita/tree/8bd6280fc67f2a2c3d09b12d90db82f7a82e6240/experiments)<br>— | — |
| [ZiAngGu1/product-to-patent-heuristic-learning](https://github.com/ZiAngGu1/product-to-patent-heuristic-learning) | 明确提及 HL | 研究智能体在文档初筛任务中如何记录证据。 | [工具 · 2026-06-05](https://github.com/ZiAngGu1/product-to-patent-heuristic-learning/tree/51a7638a61a9738de9e39e35f3c4de02e095350d/heuristics)<br>— | — |
| [geneweng/heuristic](https://github.com/geneweng/heuristic) | 明确提及 HL | 欺诈检测原型，利用漏判日志及审核反馈改写规则。 | [实现 · 2026-05-12](https://github.com/geneweng/heuristic/blob/de07419b83e73786f057e36c91196fd96226ba32/README.md)<br>— | — |
| [toddwyl/hl-quant](https://github.com/toddwyl/hl-quant) | 明确提及 HL | 把可修改策略和固定历史评估器分开，未验证实际交易表现。 | [工具 · 2026-06-22](https://github.com/toddwyl/hl-quant/tree/0b9835dcb1d00335dab2f38ced922c06e0c0370d/example)<br>MIT | — |
| [Ivis4ml/LBG-Agent](https://github.com/Ivis4ml/LBG-Agent) | 明确提及 HL | 由模型修改策略，另设历史评估阶段。 | [工具 · 2026-05-24](https://github.com/Ivis4ml/LBG-Agent/blob/d77e5a2fa35c8de50708e6342c53ae54757967db/backtest.py)<br>MIT | — |
| [API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL](https://github.com/API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL) | 明确提及 HL | 记录模型提出的策略改动与独立的仿真评估。 | [工具 · 2026-07-26](https://github.com/API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL/blob/ea7c1ddce5e9602cd01c9d0385042ed522de2b06/EXPERIMENT_LOGBOOK.md)<br>— | — |
| [Sqaard/HSA-Heuristic-System-Analyst](https://github.com/Sqaard/HSA-Heuristic-System-Analyst) | 明确提及 HL | 用分阶段证据检查可解释决策策略的修改。 | [分析 · 2026-06-22](https://github.com/Sqaard/HSA-Heuristic-System-Analyst/tree/b0656b7fae9e7456f42b17eeb6e93c16c4d9217b/data)<br>— | — |
| [memovai/mimiclaw](https://github.com/memovai/mimiclaw) | 相邻方向 | 小型设备的机组组合启发式技能，单靠公开技能无法确认完整的智能体改写过程。 | [工具 · 2026-12-30](https://github.com/memovai/mimiclaw/blob/9d2ff9b2e3a8c8238783862770dcc1c3aba8f3d0/spiffs_data/skills/uc-heuristic/SKILL.md)<br>MIT | — |

<a id="compact"></a>

## 附录 · 短程序及其衍生实现

这里追踪短数字识别程序及衍生项目。移植、压缩或体积小本身不能证明存在 HL 闭环。

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [jphilleo/mnist-golf-1000](https://github.com/jphilleo/mnist-golf-1000) | 相邻方向 | 挑战回复中引用的早期小体积数字分类器。 | [实现 · 2026-11-15](https://github.com/jphilleo/mnist-golf-1000/blob/b0f1844cb754f9d545d58212ddb498da7beac420/EVALUATION.md)<br>MIT | [X1](https://x.com/joe_philleo/status/2137287719919190290) |
| [joedzado/smallest-mnist](https://github.com/joedzado/smallest-mnist) | 相邻方向 | 短数字分类器的 C++ 移植与运行时间测试。 | [实现 · 2026-12-28](https://github.com/joedzado/smallest-mnist/tree/31d64e7906ff2b7ede4aa0fa3b52b3f02ca7c37e/include)<br>— | [X1](https://x.com/joedzado/status/2137631575751925765) |
| [ynishi2014/tiny-mnist-exe](https://github.com/ynishi2014/tiny-mnist-exe) | 相邻方向 | Windows 与 Linux 数字识别实验，可执行文件的计量边界和脚本不同。 | [实现 · 2026-12-28](https://github.com/ynishi2014/tiny-mnist-exe/blob/eb7a7a601b98c446c0a5424e38ca71e80b2a7cf6/README.md)<br>MIT | [X1](https://x.com/ynishi2015/status/2137522356298109066) |
| [paperpaper886/CellGolf](https://github.com/paperpaper886/CellGolf) | 相邻方向 | 将短程序挑战扩展到四类细胞图像。 | [实现 · 2026-12-29](https://github.com/paperpaper886/CellGolf/blob/ffcc4b17ed8f2e246cce049f3c2f99ae991a48ef/cellgolf.py)<br>— | — |
| [Kane1440/ByteDigits](https://github.com/Kane1440/ByteDigits) | 相邻方向 | 记录 Python 和 Jelly 分类器的演化过程和来源。 | [实现 · 2026-12-28](https://github.com/Kane1440/ByteDigits/blob/30dea3e727f9159e062832f3b0a45afedcc7dc4e/SOURCES.md)<br>— | — |
| [KantoYamamoto/mnist-lab](https://github.com/KantoYamamoto/mnist-lab) | 相邻方向 | 分别计算模型与完整程序体积，并用额外 QMNIST 样本验证。 | [分析 · 2026-12-30](https://github.com/KantoYamamoto/mnist-lab/blob/4b62c929876f2ee03c8f1c4b1b9d57fcdd171f9d/README.md)<br>— | — |
| [KantoYamamoto/swift-neo-mnist](https://github.com/KantoYamamoto/swift-neo-mnist) | 相邻方向 | NumPy 数字分类器的 Swift 移植。 | [实现 · 2026-12-28](https://github.com/KantoYamamoto/swift-neo-mnist/tree/4047cf8733aadba47958c9f630b42ef1eab632c6/Sources)<br>— | — |
| [KantoYamamoto/DigitPad](https://github.com/KantoYamamoto/DigitPad) | 相邻方向 | 基于数字分类器的 SwiftUI 手写输入组件，属于下游应用。 | [实现 · 2026-12-29](https://github.com/KantoYamamoto/DigitPad/tree/1161d8ac5201e8807e7e01edfdd4d67c5963656c/Sources)<br>MIT | — |
| [mattn/go-neo-mnist](https://github.com/mattn/go-neo-mnist) | 相邻方向 | 通过 Go 移植检查跨运行时行为。 | [实现 · 2026-12-28](https://github.com/mattn/go-neo-mnist/blob/154eb1c916245a8e0a318bb55915dea3e3f0e8dd/README.md)<br>— | — |
| [CodeWithBehnam/mnist-154-mlx](https://github.com/CodeWithBehnam/mnist-154-mlx) | 相邻方向 | 用 MLX 在 Apple 芯片上复现手写数字实验。 | [实现 · 2026-12-27](https://github.com/CodeWithBehnam/mnist-154-mlx/blob/1bf08939779c8bd85ef9fe6c69d5567a016544c5/README.md)<br>— | — |
| [mikepapadim/tiny-digits](https://github.com/mikepapadim/tiny-digits) | 相邻方向 | 带内嵌拟合数据的 Java 数字识别程序。 | [实现 · 2026-12-29](https://github.com/mikepapadim/tiny-digits/blob/de5905215405c2b3aadbd049e22294c1403b757e/README.md)<br>Apache-2.0 | — |
| [vukvukovich/mnist-binary](https://github.com/vukvukovich/mnist-binary) | 相邻方向 | 将挑战实现为小型 x86 Linux 可执行文件。 | [实现 · 2026-12-29](https://github.com/vukvukovich/mnist-binary/blob/94b209244c2fa108d71f9975c7a5054d4fbf3e1d/README.md)<br>MIT | — |
| [Paulander/mnist-146](https://github.com/Paulander/mnist-146) | 相邻方向 | 按汇编指令、偏移量和学习得到的比特分别计量。 | [实现 · 2026-12-28](https://github.com/Paulander/mnist-146/blob/1e8fe7554bbb76f03fba18609aa31ea2ae576cd1/classifier.s)<br>— | — |
| [SanderGi/MNIST-Golf](https://github.com/SanderGi/MNIST-Golf) | 相邻方向 | 围绕原始数字分类挑战进一步压缩程序。 | [实现 · 2026-12-29](https://github.com/SanderGi/MNIST-Golf/blob/2cd76bbc60e8b1cca57079bb9d8aa89fc53ad8ae/README.md)<br>— | — |
| [dh50110/mnist-byte-golf](https://github.com/dh50110/mnist-byte-golf) | 相邻方向 | 面向社区体积比较的 Python 和 Jelly 版本。 | [实现 · 2026-12-30](https://github.com/dh50110/mnist-byte-golf/blob/3127ffc7ddee4577031f055de3b9817573c6cc41/README.md)<br>— | — |
| [S0ME2/MNIST_142](https://github.com/S0ME2/MNIST_142) | 相邻方向 | 附验证脚本和上游来源的 Python 变体。 | [实现 · 2026-12-30](https://github.com/S0ME2/MNIST_142/blob/b910308a8db96f9db5b1ff042b7a815b80b724b9/verify.py)<br>— | — |
| [S0ME2/MNIST_146](https://github.com/S0ME2/MNIST_146) | 相邻方向 | 同一作者的另一体积版本，不构成独立验证。 | [实现 · 2026-12-30](https://github.com/S0ME2/MNIST_146/blob/f904dbe6310ebcc0edbb6105a481f6833b8e04d4/README.md)<br>— | — |
| [ajanraj/mnist](https://github.com/ajanraj/mnist) | 相邻方向 | 比较可打印字符版本，附参数拟合流程。 | [实现 · 2026-12-28](https://github.com/ajanraj/mnist/tree/4ff0f25e05d4c2d169a9d69134235d017bfe0a93/training)<br>MIT | — |
| [jolle-ag/ink-mnist](https://github.com/jolle-ag/ink-mnist) | 相邻方向 | 记录短编码及解释这些编码所需的额外机制。 | [分析 · 2026-12-29](https://github.com/jolle-ag/ink-mnist/blob/eb6fcba61cdc40d6c7033447aa15d2763e60205f/COMPACT.md)<br>— | — |
| [paul-tian/mnist-154](https://github.com/paul-tian/mnist-154) | 相邻方向 | 研究如何重新拟合可打印的参数字符串。 | [实现 · 2026-12-28](https://github.com/paul-tian/mnist-154/blob/b915b1af269b2d21a078763866fa603d7c5f8489/README.md)<br>MIT | — |
| [joe10897/Crumbforge](https://github.com/joe10897/Crumbforge) | 相邻方向 | 搜索短分类程序及生成其权重的表示。 | [工具 · 2026-12-29](https://github.com/joe10897/Crumbforge/blob/494137bf8b809e2876652a551d96d0b1215c5545/README.md)<br>MIT | — |
| [AfonsoZhang/tiny-shift-mnist](https://github.com/AfonsoZhang/tiny-shift-mnist) | 相邻方向 | 检查字符位置改变后的识别表现。 | [分析 · 2026-12-28](https://github.com/AfonsoZhang/tiny-shift-mnist/blob/3f66dd0da03ea89e794d63ccc451dd8254df0601/README.md)<br>MIT | — |
| [catethos/ftlc-mnist](https://github.com/catethos/ftlc-mnist) | 相邻方向 | 通过编译器插件演化紧凑数字识别程序。 | [实现 · 2026-12-30](https://github.com/catethos/ftlc-mnist/tree/c6a3ec94f44e7300cf6e84458b38134c23f9b195/outputs)<br>— | — |
| [andreasparaskeva/peak398](https://github.com/andreasparaskeva/peak398) | 相邻方向 | 按序选择少量像素后判断数字。 | [实现 · 2026-12-29](https://github.com/andreasparaskeva/peak398/blob/a82c6e0237ce9e4d4f3291434c0c4f3b8576c365/README.md)<br>— | — |
| [ubiubi18/thales-digits](https://github.com/ubiubi18/thales-digits) | 相邻方向 | 分析整数投影与中间图像表示。 | [实现 · 2026-12-27](https://github.com/ubiubi18/thales-digits/blob/855696937f2aae4a93be58732954c904d2723753/README.md)<br>— | — |
| [Bozu1206/mnist-golf](https://github.com/Bozu1206/mnist-golf) | 相邻方向 | 原始 NumPy 表达式的复现。 | [实现 · 2026-12-29](https://github.com/Bozu1206/mnist-golf/blob/259114835e69e40fe0558a742260febc000e6559/README.md)<br>— | — |
| [Bruce-391/tiny-mnist-lab](https://github.com/Bruce-391/tiny-mnist-lab) | 相邻方向 | 在浏览器中演示预处理和数字识别步骤。 | [实现 · 2026-12-29](https://github.com/Bruce-391/tiny-mnist-lab/blob/84d757539daca8ebde6cea8aa8ea99d191dd6739/README.md)<br>Apache-2.0 | — |
| [Vincentqyw/small-mnist](https://github.com/Vincentqyw/small-mnist) | 相邻方向 | 围绕原始公式制作的紧凑数字分类演示。 | [实现 · 2026-12-29](https://github.com/Vincentqyw/small-mnist/blob/3c6cb170f0f5ce0ef9b5241986c1f14750d663d2/README.md)<br>— | — |
| [0xAm1r/digit-lab](https://github.com/0xAm1r/digit-lab) | 相邻方向 | 交互式查看分类器如何读取一个数字。 | [实现 · 2026-12-29](https://github.com/0xAm1r/digit-lab/blob/1ef6116f53edaa9308d8e0e692cce8208547f64c/README.md)<br>— | — |
| [fjqz177/mnist-golf-lab](https://github.com/fjqz177/mnist-golf-lab) | 相邻方向 | 对照原始预测器与更小的实现。 | [分析 · 2026-12-29](https://github.com/fjqz177/mnist-golf-lab/blob/c9cae6adf5afdc90043cd7ed2073d6ae9d0d8383/README.md)<br>MIT | — |
| [imprasukjain/Tiny-ML](https://github.com/imprasukjain/Tiny-ML) | 相邻方向 | 短参数字符串的原理说明与程序实现。 | [实现 · 2026-12-30](https://github.com/imprasukjain/Tiny-ML/blob/2dc3921965071e2f68ecafd4ab7dd79cdd71a07e/README.md)<br>— | — |
| [ishii4290-gif/MNIST_test](https://github.com/ishii4290-gif/MNIST_test) | 相邻方向 | 将数字识别公式拆开逐步检查。 | [实现 · 2026-12-29](https://github.com/ishii4290-gif/MNIST_test/blob/f0f4d838fc7dd91804dbc225cfdda0b8b2606cc4/README.md)<br>— | — |
| [paznip/mnist-golf-web-tweet](https://github.com/paznip/mnist-golf-web-tweet) | 相邻方向 | 小型 NumPy 模型的网页交互演示。 | [实现 · 2026-12-29](https://github.com/paznip/mnist-golf-web-tweet/blob/1ad1317ec0f81b898bfdaf41a7eadd38d630b98b/README.md)<br>MIT | — |
| [ntuaha/shortest_minst_research](https://github.com/ntuaha/shortest_minst_research) | 相邻方向 | 紧凑 MNIST 预测器的后续实验。 | [实现 · 2026-12-28](https://github.com/ntuaha/shortest_minst_research/blob/97f69092e732c22a8c819b2d18c722fd99bb05ac04f92cc691c5d72da87148a1/README.md)<br>— | — |
| [elcronos/byte-sized-classifiers](https://github.com/elcronos/byte-sized-classifiers) | 相邻方向 | 研究将参数编码为文本的紧凑分类器。 | [实现 · 2026-12-29](https://github.com/elcronos/byte-sized-classifiers/blob/f36ebe5c583844ab28ced0aef15f0af506252c68/README.md)<br>MIT | — |
| [elcronos/numpy-minis](https://github.com/elcronos/numpy-minis) | 相邻方向 | 用 NumPy 比较多个程序与参数预算。 | [实现 · 2026-12-29](https://github.com/elcronos/numpy-minis/blob/ffa39e1f390db9f96a8ca2d422cd0859c9bf705d/README.md)<br>— | — |
| [DavidGarson/fashion-mnist-bytes](https://github.com/DavidGarson/fashion-mnist-bytes) | 相邻方向 | 将挑战迁移到服饰分类，计入导入语句和拟合数据。 | [实现 · 2026-12-30](https://github.com/DavidGarson/fashion-mnist-bytes/blob/30a62c22be5511636eb32fd1e423d16af1da7f92/README.md)<br>MIT | — |
| [Biolyene/StrokeOCR](https://github.com/Biolyene/StrokeOCR) | 相邻方向 | 在更广泛的 OCR 实验中复用短数字分类器。 | [实现 · 2026-12-29](https://github.com/Biolyene/StrokeOCR/blob/29c8c076a10d029fb42e82e5ff85aa6a511d8bd51c14ad06b86ebbaeeb016369/README.md)<br>MIT | — |
| [stantheman0128/chinese-digit-golf](https://github.com/stantheman0128/chinese-digit-golf) | 相邻方向 | 将数字实验扩展到手写中文数字。 | [实现 · 2026-12-29](https://github.com/stantheman0128/chinese-digit-golf/tree/a51061a041cf019d94b340c99a3b9f116968ea43/src)<br>MIT | — |
| [tsuyoshi-otake/kana-power-context](https://github.com/tsuyoshi-otake/kana-power-context) | 相邻方向 | 把数字分类器中的思路用于日语假名。 | [实现 · 2026-12-29](https://github.com/tsuyoshi-otake/kana-power-context/blob/a64cd6f7246be5d4c6d2c242238d6229c4802dfc/README.md)<br>Apache-2.0 | — |
| [xvhuan/TinyAZ](https://github.com/xvhuan/TinyAZ) | 相邻方向 | 观察手写输入改变时的紧凑字母识别行为。 | [实现 · 2026-12-28](https://github.com/xvhuan/TinyAZ/blob/f6c4fa1e3f7bbe2ddf1df294106d831a4dccc08e/README.md)<br>MIT | — |
| [01554/overflow618byte_shougi_ev](https://github.com/01554/overflow618byte_shougi_ev) | 相邻方向 | 将数值编码思路用于将棋引擎的局面评估。 | [实现 · 2026-12-29](https://github.com/01554/overflow618byte_shougi_ev/blob/56cbf55278c87685d663953535facd83d054e9cb/README.md)<br>— | — |
| [samheutmaker/micro-ml](https://github.com/samheutmaker/micro-ml) | 相邻方向 | 比较采用不同推理格式的紧凑分类器和游戏控制器。 | [实现 · 2026-12-28](https://github.com/samheutmaker/micro-ml/blob/a9173dbf90b6916be12d4862ec08a21d9850909e/README.md)<br>— | — |
| [anxkhn/tiny-ml](https://github.com/anxkhn/tiny-ml) | 相邻方向 | 跨任务小模型集，提供核查工具。 | [实现 · 2026-12-29](https://github.com/anxkhn/tiny-ml/blob/7f6059b33f54d9f5585792522e85d0921903f705/verify_all.py)<br>MIT | — |
| [Galaxy-ghost/tiny-afib](https://github.com/Galaxy-ghost/tiny-afib) | 相邻方向 | 受数字分类实验启发的紧凑心电研究程序，未据此推断临床有效性。 | [实现 · 2026-12-29](https://github.com/Galaxy-ghost/tiny-afib/blob/3dc82a17cb3596da45c61b1701f64b98b2fb9e30/evaluate.py)<br>MIT | — |
| [byin-cwi/pico-tts-687](https://github.com/byin-cwi/pico-tts-687) | 相邻方向 | 受字节限制的语音合成器，含神经网络成分，作为边界案例。 | [实现 · 2026-12-30](https://github.com/byin-cwi/pico-tts-687/blob/6ae04aa3c80071ff9d475224eba3aeb18e3466c1/README.md)<br>MIT | — |
| [problemindustries/lossy-memory](https://github.com/problemindustries/lossy-memory) | 相邻方向 | 由压缩分类器启发的生成式字体实验。 | [实现 · 2026-12-28](https://github.com/problemindustries/lossy-memory/blob/038e55f20d5e36adb09ff687dad3d2d1379e6e8a/README.md)<br>MIT | — |
| [superabe/micro-emg2pose](https://github.com/superabe/micro-emg2pose) | 相邻方向 | 将肌电记录映射为手部姿态的紧凑解码器，任务是姿态估计。 | [实现 · 2026-12-29](https://github.com/superabe/micro-emg2pose/blob/8e36b2884203e15520ab8549aadb91e2d4afad08/eval_emg2pose.py)<br>— | — |

<a id="indexes"></a>

## 其他专题清单

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [LV-Robotics-Lab/awesome-heuristic-learning](https://github.com/LV-Robotics-Lab/awesome-heuristic-learning) | 资料清单 | 带实验背景和复现笔记的交互式程序合集。 | [清单 · 2026-12-30](https://github.com/LV-Robotics-Lab/awesome-heuristic-learning/blob/65d50ee2fe7f28537980faa69ecb206fb1a0a7d2/data/entries.json)<br>— | — |
| [Ryanhu2001/awesome-heuristic-learning](https://github.com/Ryanhu2001/awesome-heuristic-learning) | 资料清单 | 程序策略、评估基准和权重编程的阅读路径。 | [清单 · 2026-12-26](https://github.com/Ryanhu2001/awesome-heuristic-learning/blob/465c756f12f54fef49f36ea101945561e7c85990/benchmarks.csv)<br>— | — |
| [guozihang/awesome-heuristic-learning](https://github.com/guozihang/awesome-heuristic-learning) | 资料清单 | 串联 HL 演示、论文与权重编辑方向。 | [清单 · 2026-12-29](https://github.com/guozihang/awesome-heuristic-learning/blob/c8ceac1db1450faac18f1436d38598e12479d019/README.md)<br>— | — |
| [lyra-one/awesome-heuristic-learning](https://github.com/lyra-one/awesome-heuristic-learning) | 资料清单 | 跨领域收集不同体积预算的程序搜索实例。 | [清单 · 2026-12-29](https://github.com/lyra-one/awesome-heuristic-learning/blob/bbceeccd94fd83569b32bf26e3cb6341651d7837/README.md)<br>MIT | — |
| [qianjinhao/awesome-hl-experiments](https://github.com/qianjinhao/awesome-hl-experiments) | 资料清单 | 将 X 短演示与实验协议、实现关联。 | [清单 · 2026-12-30](https://github.com/qianjinhao/awesome-hl-experiments/blob/d90a834bd69be62fc77233d55aece159820ee332/README.md)<br>— | — |
| [Tesla-SHT/awesome-solved-jepa](https://github.com/Tesla-SHT/awesome-solved-jepa) | 资料清单 | 同时收录程序挑战和学习型世界模型，其中一部分与 HL 有关。 | [清单 · 2026-12-30](https://github.com/Tesla-SHT/awesome-solved-jepa/blob/42314ccd39d41d4e38589be3b194e6d0ef98680e/README.md)<br>— | — |
| [paperpaper886/mnist-byte-golf-bench](https://github.com/paperpaper886/mnist-byte-golf-bench) | 资料清单 | 收录不同计量规则下的短 MNIST 程序。 | [清单 · 2026-12-29](https://github.com/paperpaper886/mnist-byte-golf-bench/blob/c3ba9f390b811a86a77c479929c320d5ca96d34e/README.md)<br>— | — |
| [liuxjerry/awesome-frontier-models-as-robot-policies](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies) | 资料清单 | 综览前沿模型与机器人控制、学习策略的结合。 | [清单 · 2026-12-30](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies/blob/de25c256199403cf9268df8322a32614b17187a5/README.md)<br>CC0-1.0 | — |
| [OpenDCAI/Coding2Anything](https://github.com/OpenDCAI/Coding2Anything) | 资料清单 | 附来源的综述清单，涵盖生成程序、模型与环境的智能体。 | [清单 · 2026-12-22](https://github.com/OpenDCAI/Coding2Anything/blob/591eab0780135fa56950988512ee41a6b1b173dd/catalog-evidence.md)<br>— | [arXiv](https://arxiv.org/abs/2612.11844) |

<a id="limited"></a>

## 发布预告与边界案例

| 仓库 | 关系 | 看什么 | 核对版本 · 许可 | 来源 |
| --- | --- | --- | --- | --- |
| [CaiZongyuan/speech-runtime](https://github.com/CaiZongyuan/speech-runtime) | 相邻方向 | 计划对语音算法进行候选搜索，路线图本身没有给出该实验结果。 | [待发布 · 2026-12-30](https://github.com/CaiZongyuan/speech-runtime/blob/7e5a5a0a9c91573349088c24c956029508fe37d6/README.md)<br>MIT | — |
| [pochenai/jepa](https://github.com/pochenai/jepa) | 明确提及 HL | 该版本声明了 JEPA 实验，核对时只有说明和元数据。 | [待发布 · 2026-12-30](https://github.com/pochenai/jepa/blob/7a84c86fcd2b6b203a4adfb814d5efdd51a35b6c/README.md)<br>MIT | — |
| [wxqdoit/Cognia](https://github.com/wxqdoit/Cognia) | 明确提及 HL | 描述通用启发式学习智能体，核对时没有看到实现。 | [待发布 · 2026-12-30](https://github.com/wxqdoit/Cognia/blob/94cfc97ce5fe83e387e989675f201a1f1231e574/README.md)<br>— | — |
| [wendinggao/proofs-without-neural-nets](https://github.com/wendinggao/proofs-without-neural-nets) | 明确提及 HL | 仓库简介提及 miniF2F 实验，核对时仍无默认分支提交。 | 待发布 | — |
| [UM-ARM-Lab/wisp](https://github.com/UM-ARM-Lab/wisp) | 相邻方向 | X 讨论中的权重编程对照，修改对象是神经策略。 | [报告 · 2026-12-22](https://github.com/UM-ARM-Lab/wisp/blob/38f41a41ceb64e39065d046a84656897971acccd/index.html)<br>— | [X1](https://x.com/ZiqianWang55/status/2137930812150743469) |
