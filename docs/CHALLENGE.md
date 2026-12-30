# The five-task challenge · 五任务挑战

[Home](../README.md) · [中文首页](../README.zh-CN.md) · [All related repositories](projects.md#manipulation) · [全部相关帖子](posts.zh-CN.md#manipulation)

[Challenge](https://x.com/Trinkle23897/status/2137792253796175998) · [Evaluation advice](https://x.com/Trinkle23897/status/2137818220208046514) · [First six responses](https://x.com/Trinkle23897/status/2138156935421755597) · [Three more](https://x.com/Trinkle23897/status/2138187184964256041)

Weng asked whether roughly 5 KB of program code could reproduce four manipulation demonstrations plus disturbance recovery. The table follows the nine attempts named in his two roundups. Seven have identifiable public GitHub material. The code links pin specific snapshots, which may postdate the original demonstrations.

翁家翌提出能否用约 5 KB 程序完成四项操作和一项受扰恢复。下表逐条追踪两次汇总中提到的 9 份提交，其中 7 份找到对应的 GitHub 材料。链接固定到本次核对的版本，和首帖中展示的版本可能不同。

| Original post · 原帖 | Reviewed material · 已核材料 | Important difference · 注意事项 |
| --- | --- | --- |
| [@brianmuen](https://x.com/brianmuen/status/2137909978983747622) | [2265](https://github.com/brian-muen/2265/blob/b1e4271737ced929d0bee74a064f362596ab4372/main.py) · [Source post](https://x.com/brianmuen/status/2137909981793927238) | RGB without a task ID. [Rotation follow-up](https://x.com/brianmuen/status/2138197753528254863) · 无任务编号，扩大初始转角后成绩下降。 |
| [@zhao_vector](https://x.com/zhao_vector/status/2137904726234841173) | [myjepa](https://github.com/HaochenZhao/myjepa/blob/e95d4ab2b841a7b1eec80c48d42be0c1657407fc/rgb/policy.py) | Color cues, known lighting ranges and shared IK · 依赖可见颜色标记，字节数未含共享逆运动学。 |
| [@lonietzzz](https://x.com/lonietzzz/status/2137836300619370619) | [5kb-robot](https://github.com/ziangit/5kb-robot/tree/399c40902f9535fe8506730e3f0efdbcb32bf3bb/targets) · [Source post](https://x.com/lonietzzz/status/2137836419649585368) | Includes camera logic in the budget · 移动相机逻辑计入源码大小。 |
| [@jiufeng0924](https://x.com/jiufeng0924/status/2137948968050975193) | [Code to JEPA](https://github.com/CoreSheep/code-to-jepa-without-nn/blob/e6274b329c6c2e7073f85ddfd0fd0b80de98ec02/REPRODUCE.md) · [Source post](https://x.com/jiufeng0924/status/2137950356445556751) | Seven tasks in the full repository. Check the subset used · 完整仓库还包括转笔和 Atari，注意选取相同子集。 |
| [@GaoYipeng](https://x.com/GaoYipeng/status/2137851072702255502) | [Five on CPU](https://github.com/gaoypeng/gaoypeng.github.io/tree/4ee6d1f71594b4ecb7c70d24855195ea0638d203/code-solve-jepa) · [Project post](https://x.com/GaoYipeng/status/2137851074891616600) | Task name, overhead RGB and Cartesian grippers · 首帖约 4.3 KB，当前记录写明 4,918 字节，输入任务名和俯视 RGB。 |
| [@JiarenCai](https://x.com/JiarenCai/status/2137975218140479567) | [INTACT-Zero HL](https://github.com/copula-lab/intact-zero-hl/blob/220c9d79ebeed0d71e7586128f36a83a58465a45/sim/policy.py) | The main controller has simulator state. Separate RGB variants exist · 主控制器读取物体位姿和目标，另有 RGB 变体。 |
| [@cheng_zhenglin](https://x.com/cheng_zhenglin/status/2137841881212150237) | Code in post · 帖内代码 | A 999-byte program is shown. No matched public GitHub environment found · 看到程序片段，未匹配配套 GitHub 环境。 |
| [@Evan_THU](https://x.com/Evan_THU/status/2137812814526099468) | [code2jepa.py](https://github.com/LinghaoChan/code2jepa/blob/fafabb14dea6f3e115ccf520ff78235f52577b4a/code2jepa.py) | Single file · 仓库仅含单文件，未附完整运行环境。 |
| [@ZenghaoTang](https://x.com/ZenghaoTang/status/2137949095679443322) | Results post · 结果帖 | Author reports 998/1,000. No matching repository or trial log confirmed · 作者报告数值，未找到可核对的仓库或逐次日志。 |

### Two cases without a confirmed author repository · 两项待核对的作者仓库

[Cheng’s follow-up](https://x.com/cheng_zhenglin/status/2137875146916655169) says the program was shared. The [independent JEPA RGB comparison](https://github.com/jiayaoqijia/jepa-rgb/blob/4133fbb22bf748aa8a85bb4fb6faa271e5bf0c44/docs/comparison.md) reports recovering Cheng’s program and probing Tang’s decoded program. It checks whether an approach shifts with the target by 10 mm within a 2.5 mm tolerance. The probe does not score a completed grasp or full rollout. Neither entry is counted as a separate matched author repository.

Cheng 在回复中说明已分享程序。第三方 JEPA RGB 项目报告恢复了 Cheng 的程序，还对 Tang 的程序做了局部测试。该测试只检查物体平移 10 毫米时接近位置是否跟随，容差 2.5 毫米。它无法验证抓取或整段任务的成功率。两项均未找到可确认的作者配套仓库。

## A fair comparison · 如何公平对照

- **Inputs** — Identify task hints, RGB, depth, camera calibration, encoders, physics state and access to goals. · 明确能否读取任务提示、深度、相机标定、关节、物体状态与目标。
- **Program boundary** — Account for the controller, decoder, fitted parameters, shared inverse kinematics and perception utilities separately. · 分开计量控制器、解码器、拟合参数、共享逆运动学和感知工具。
- **Test design** — Freeze the program before drawing starts. Compare paired changes in camera pose, gain, object yaw, friction and disturbances. · 冻结后再抽初态，配对改变相机位姿、增益、物体转角、摩擦与外部扰动。
- **Interpretation** — Completing a replica task demonstrates behavior under that setup. It gives no direct evidence of general world-model learning or hardware transfer. · 重建场景上的成功只支持当前设置内的行为，无法单独证明通用世界模型学习或真机迁移。

[Published result files and recounts · 原始记录复算](EVIDENCE.md)
