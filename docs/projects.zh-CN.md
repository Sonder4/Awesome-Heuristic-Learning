# 按研究问题查项目证据

[首页](../README.zh-CN.md) · [English](projects.md) · [GitHub 目录](projects.zh-CN.md) · [X](posts.zh-CN.md) · [论文](papers.zh-CN.md) · [分类判据](TAXONOMY.md#zh) · [筛选方法](METHOD.md#zh)

**共 271 条。** 第二列从上到下依次为作者用词、修改对象和智能体改写证据。第三列依次列出版本记录、测试划分与执行时的神经网络依赖。复算链接见最后一列。“未确认”代表材料不足。

项目名直达仓库，日期链接固定到所查材料，出处指向辅助文件或作者帖子。“简介称 HL”依据可变的 GitHub 简介，证据较弱。许可标识仅供参考。作者分集不保证独立验证。

[作者用词](hl.zh-CN.md) · [智能体改写](loops.zh-CN.md) · [领域视图](#topics) · [待匹配演示](leads.zh-CN.md)

[01 原始文章、定义与讨论 (9)](#foundations) · [02 历史技术与前置研究 (7)](#history) · [03 明确采用 HL 的工作 (50)](#explicit) · [04 相近方法与对照 (15)](#related) · [05 HL × 机器人 (69)](#robotics) · [06 HL × 神经网络 (8)](#neural) · [07 社区实验与演示 (74)](#community) · [08 基准、复现与评测 (23)](#evaluation) · [09 局限、反例与负结果 (16)](#limits)

<a id="foundations"></a>

## 01 · 原始文章、定义与讨论

[翁家翌的原文与实验 (2)](#essays) · [教程与讨论 (1)](#discussion) · [专题清单 (6)](#collections)

<a id="essays"></a>

### 翁家翌的原文与实验

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [Trinkle23897/learning-beyond-gradients](https://github.com/Trinkle23897/learning-beyond-gradients) | <a id="repo-trinkle23897-learning-beyond-gradients"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 路径有别 | 通过 Atari、MuJoCo 和 ViZDoom 示例解释 HL 的迭代过程，以及每轮保留什么。 | [实现 · 2026-12-28](https://github.com/Trinkle23897/learning-beyond-gradients/blob/7cff1ca13f6e41c63ac283e3c4ba5c10cb850b15/learning-beyond-gradient.en.md)<br>—<br>[出处](https://github.com/Trinkle23897/learning-beyond-gradients/blob/7cff1ca13f6e41c63ac283e3c4ba5c10cb850b15/learning-beyond-gradient.en.md#L38-L47) · [X1](https://x.com/Trinkle23897/status/2052596837547495549) · [X2](https://x.com/Trinkle23897/status/2053284496116703620) · [X3](https://x.com/Trinkle23897/status/2053287536852910260) |
| [Trinkle23897/beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) | <a id="repo-trinkle23897-beating-neural-nets"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 路径有别 | 将实验扩展到图像分类、围棋和手内操作。搜索成本与最终程序大小要分开看。 | [实现 · 2026-12-29](https://github.com/Trinkle23897/beating-neural-nets/blob/bbf62bc062c414a93d293769867ca0a9adfae2ae/REPRODUCE.md)<br>—<br>[出处](https://github.com/Trinkle23897/beating-neural-nets/blob/bbf62bc062c414a93d293769867ca0a9adfae2ae/beating-neural-nets.en.md#L17) · [X1](https://x.com/Trinkle23897/status/2136741783677829219) · [X2](https://x.com/Trinkle23897/status/2137789994047852852) · [X3](https://x.com/Trinkle23897/status/2137075352849789240) · [X4](https://x.com/Trinkle23897/status/2137076470451495129) · [X5](https://x.com/Trinkle23897/status/2137249854938403273) · [X6](https://x.com/Trinkle23897/status/2137790806480290032) · [X7](https://x.com/Trinkle23897/status/2137797626754109469) · [X8](https://x.com/Trinkle23897/status/2137798350317752382) · [X9](https://x.com/LambdaDeltaAlph/status/2137801826598842534) |

<a id="discussion"></a>

### 教程与讨论

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [felixlark/heuristic-learning](https://github.com/felixlark/heuristic-learning) | <a id="repo-felixlark-heuristic-learning"></a>以 HL 命名<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 中文启发式学习课程与动手笔记。 | [报告 · 2026-12-30](https://github.com/felixlark/heuristic-learning/blob/a1699a278c957fd6f37b9e6472be5051342a9676/README.md)<br>—<br>[出处](https://github.com/felixlark/heuristic-learning/blob/a1699a278c957fd6f37b9e6472be5051342a9676/README.md#L1) |

<a id="collections"></a>

### 专题清单

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [LV-Robotics-Lab/awesome-heuristic-learning](https://github.com/LV-Robotics-Lab/awesome-heuristic-learning) | <a id="repo-lv-robotics-lab-awesome-heuristic-learning"></a>专题清单<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 带实验背景和复现笔记的交互式程序合集。 | [清单 · 2026-12-30](https://github.com/LV-Robotics-Lab/awesome-heuristic-learning/blob/65d50ee2fe7f28537980faa69ecb206fb1a0a7d2/data/entries.json)<br>—<br>[出处](https://github.com/LV-Robotics-Lab/awesome-heuristic-learning/blob/65d50ee2fe7f28537980faa69ecb206fb1a0a7d2/README.md) |
| [Ryanhu2001/awesome-heuristic-learning](https://github.com/Ryanhu2001/awesome-heuristic-learning) | <a id="repo-ryanhu2001-awesome-heuristic-learning"></a>专题清单<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 程序策略、评估基准和权重编程的阅读路径。 | [清单 · 2026-12-26](https://github.com/Ryanhu2001/awesome-heuristic-learning/blob/465c756f12f54fef49f36ea101945561e7c85990/benchmarks.csv)<br>—<br>[出处](https://github.com/Ryanhu2001/awesome-heuristic-learning/blob/465c756f12f54fef49f36ea101945561e7c85990/README.md) |
| [guozihang/awesome-heuristic-learning](https://github.com/guozihang/awesome-heuristic-learning) | <a id="repo-guozihang-awesome-heuristic-learning"></a>专题清单<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 串联 HL 演示、论文与权重编辑方向。 | [清单 · 2026-12-29](https://github.com/guozihang/awesome-heuristic-learning/blob/c8ceac1db1450faac18f1436d38598e12479d019/README.md)<br>— |
| [lyra-one/awesome-heuristic-learning](https://github.com/lyra-one/awesome-heuristic-learning) | <a id="repo-lyra-one-awesome-heuristic-learning"></a>专题清单<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 跨领域收集不同体积预算的程序搜索实例。 | [清单 · 2026-12-29](https://github.com/lyra-one/awesome-heuristic-learning/blob/bbceeccd94fd83569b32bf26e3cb6341651d7837/README.md)<br>MIT |
| [qianjinhao/awesome-hl-experiments](https://github.com/qianjinhao/awesome-hl-experiments) | <a id="repo-qianjinhao-awesome-hl-experiments"></a>专题清单<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 将 X 短演示与实验协议、实现关联。 | [清单 · 2026-12-30](https://github.com/qianjinhao/awesome-hl-experiments/blob/d90a834bd69be62fc77233d55aece159820ee332/README.md)<br>— |
| [OpenDCAI/Coding2Anything](https://github.com/OpenDCAI/Coding2Anything) | <a id="repo-opendcai-coding2anything"></a>专题清单<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 附来源的综述清单，涵盖生成程序、模型与环境的智能体。 | [清单 · 2026-12-22](https://github.com/OpenDCAI/Coding2Anything/blob/591eab0780135fa56950988512ee41a6b1b173dd/catalog-evidence.md)<br>—<br>[出处](https://github.com/OpenDCAI/Coding2Anything/blob/591eab0780135fa56950988512ee41a6b1b173dd/README.md) · [arXiv](https://arxiv.org/abs/2612.11844) |

[↑ 返回首页目录](../README.zh-CN.md#projects)

<a id="history"></a>

## 02 · 历史技术与前置研究

[程序策略与技能库 (2)](#early-policies) · [程序搜索与启发式算法演化 (5)](#early-search)

<a id="early-policies"></a>

### 程序策略与技能库

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [google-research/google-research](https://github.com/google-research/google-research) | <a id="repo-google-research-google-research"></a>前置工作<br>未确认<br>其他更新 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 路径有别 | Code as Policies 根据指令组合机器人程序。控制器可以根据观测调整动作，下一版程序未必发生改动。 | [实现 · 2026-12-21](https://github.com/google-research/google-research/blob/b58316bfe718ba898b4a6f332624186b17140061/code_as_policies/README.md)<br>Apache-2.0<br>[arXiv](https://arxiv.org/abs/2209.07753) |
| [MineDojo/Voyager](https://github.com/MineDojo/Voyager) | <a id="repo-minedojo-voyager"></a>前置工作<br>技能或流程<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 使用神经网络 | Voyager 在 Minecraft 中积累可复用的技能程序，依据执行错误与自检结果提出下一版代码。 | [实现 · 2023-07-27](https://github.com/MineDojo/Voyager/blob/55e45a880755d0c8c66ca7fb5fe7962ac8974f89/voyager/voyager.py)<br>MIT<br>[出处](https://github.com/MineDojo/Voyager/blob/55e45a880755d0c8c66ca7fb5fe7962ac8974f89/README.md#L21-L28) · [arXiv](https://arxiv.org/abs/2305.16291) |

<a id="early-search"></a>

### 程序搜索与启发式算法演化

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [google-deepmind/funsearch](https://github.com/google-deepmind/funsearch) | <a id="repo-google-deepmind-funsearch"></a>前置工作<br>程序搜索<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | FunSearch 用评估器筛选生成的程序，公开示例涵盖帽集问题与在线装箱。 | [实现 · 2024-02-05](https://github.com/google-deepmind/funsearch/blob/cc53f274237d7ab05c19df939edbc1f9616a7c19/implementation/funsearch.py)<br>Apache-2.0<br>[出处](https://github.com/google-deepmind/funsearch/blob/cc53f274237d7ab05c19df939edbc1f9616a7c19/README.md) |
| [FeiLiu36/EoH](https://github.com/FeiLiu36/EoH) | <a id="repo-feiliu36-eoh"></a>前置工作<br>程序搜索<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | EoH 同时演化文字思路与启发式程序。可核对候选生成算子与适应度评价。 | [实现 · 2026-08-06](https://github.com/FeiLiu36/EoH/blob/472545785c936dcfc863d2bc0d6109cf23c7ce62/eoh/src/eoh/eoh/evolution.py)<br>MIT<br>[出处](https://github.com/FeiLiu36/EoH/blob/472545785c936dcfc863d2bc0d6109cf23c7ce62/README.md) · [arXiv](https://arxiv.org/abs/2401.02051) |
| [nico-koltermann/LitCEoH](https://github.com/nico-koltermann/LitCEoH) | <a id="repo-nico-koltermann-litceoh"></a>前置工作<br>程序搜索<br>其他更新 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 在启发式优化算法演化中比较不同的上下文来源。 | [实现 · 2025-06-05](https://github.com/nico-koltermann/LitCEoH/blob/7498ab841c25f75567359a382ffdb36a1f36f9eb/README.md)<br>MIT |
| [SakanaAI/drq](https://github.com/SakanaAI/drq) | <a id="repo-sakanaai-drq"></a>前置工作<br>程序搜索<br>证据不全 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 未确认 | Digital Red Queen 在对抗环境中根据其他程序的表现演化程序。 | [实现 · 2026-01-13](https://github.com/SakanaAI/drq/blob/6b2f4459f9dc53f3e533ed5f1263129df71067d7/README.md)<br>Apache-2.0<br>[arXiv](https://arxiv.org/abs/2601.03335) |
| [scaling-group/escher-loop](https://github.com/scaling-group/escher-loop) | <a id="repo-scaling-group-escher-loop"></a>前置工作<br>技能或流程<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 研究任务智能体和优化器相互改进的闭环。 | [工具 · 2026-05-12](https://github.com/scaling-group/escher-loop/blob/acc8241e10058bf8ea1b1ea5299efc4eaf054e1f/README.md)<br>MIT<br>[arXiv](https://arxiv.org/abs/2604.23472) |

[↑ 返回首页目录](../README.zh-CN.md#projects)

<a id="explicit"></a>

## 03 · 明确采用 HL 的工作

[编程智能体与改写工具 (12)](#frameworks) · [视觉、文档与语音 (7)](#documents) · [游戏与推理 (14)](#games-hl) · [科学计算与优化 (8)](#science-hl) · [应用与工作流 (9)](#applications-hl)

<a id="frameworks"></a>

### 编程智能体与改写工具

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [zzzeal2026/heuristic-learning-loop](https://github.com/zzzeal2026/heuristic-learning-loop) | <a id="repo-zzzeal2026-heuristic-learning-loop"></a>以 HL 命名<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 不适用<br>执行 · 不适用 | 多次独立会话从同一程序出发，按固定开发指标选择下一版。 | [工具 · 2026-12-28](https://github.com/zzzeal2026/heuristic-learning-loop/blob/78ea3e56b0edb33d1c3f1218cf98f65b350f08d5/SKILL.md)<br>—<br>[出处](https://github.com/zzzeal2026/heuristic-learning-loop/blob/78ea3e56b0edb33d1c3f1218cf98f65b350f08d5/README.md#L1) |
| [nittygritty-zzy/heuristic-learning-kit](https://github.com/nittygritty-zzy/heuristic-learning-kit) | <a id="repo-nittygritty-zzy-heuristic-learning-kit"></a>以 HL 命名<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 不适用<br>执行 · 不适用 | 面向 Claude Code 的模板，分开记录策略、实验与验证。 | [工具 · 2026-08-27](https://github.com/nittygritty-zzy/heuristic-learning-kit/tree/be2e0f17e0efeb848f42ab3afa136624f1aa1b2b/templates)<br>MIT<br>[出处](https://github.com/nittygritty-zzy/heuristic-learning-kit/blob/be2e0f17e0efeb848f42ab3afa136624f1aa1b2b/README.md#L1) |
| [zgdllt/heuristic-learning-plugin](https://github.com/zgdllt/heuristic-learning-plugin) | <a id="repo-zgdllt-heuristic-learning-plugin"></a>以 HL 命名<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 不适用<br>执行 · 不适用 | 面向 Codex 的插件，在迭代优化时记录证据。 | [工具 · 2026-07-12](https://github.com/zgdllt/heuristic-learning-plugin/tree/1d869e3a70d1a7fc09587d03f1b40e1050f62d14/plugins)<br>MIT<br>[出处](https://github.com/zgdllt/heuristic-learning-plugin/blob/1d869e3a70d1a7fc09587d03f1b40e1050f62d14/README.md#L1) |
| [sragnarsson/hl-template](https://github.com/sragnarsson/hl-template) | <a id="repo-sragnarsson-hl-template"></a>以 HL 命名<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 不适用<br>执行 · 不适用 | 可复用的策略和裁判结构，分别记录采纳与拒绝的修改。 | [工具 · 2026-12-30](https://github.com/sragnarsson/hl-template/tree/928476a98215b4e35dbcd5f004ef100b95fb7f69/referee)<br>—<br>[出处](https://github.com/sragnarsson/hl-template/blob/928476a98215b4e35dbcd5f004ef100b95fb7f69/README.md#L1) |
| [wonderful-0803/hl-framework](https://github.com/wonderful-0803/hl-framework) | <a id="repo-wonderful-0803-hl-framework"></a>以 HL 命名<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 不适用<br>执行 · 不适用 | 在本地管理验收条件、冻结版本和对照样本。 | [工具 · 2026-12-30](https://github.com/wonderful-0803/hl-framework/tree/b27266d89f21748b94a522a276b0db8fb4844d83/hl)<br>MIT<br>[出处](https://github.com/wonderful-0803/hl-framework/blob/b27266d89f21748b94a522a276b0db8fb4844d83/README.md#L3) |
| [Beckettsapere824/program-space](https://github.com/Beckettsapere824/program-space) | <a id="repo-beckettsapere824-program-space"></a>以 HL 命名<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 未确认<br>执行 · 未确认 | 本地验证器按复杂度预算筛选改动，附预先写明的协议。 | [工具 · 2026-12-29](https://github.com/Beckettsapere824/program-space/blob/18757d02f207ef30ab1aeec4d597e598f6c47599/PROTOCOL.md)<br>MIT<br>[出处](https://github.com/Beckettsapere824/program-space/blob/18757d02f207ef30ab1aeec4d597e598f6c47599/README.md#L3) |
| [StefanRohringer/loopback-hl](https://github.com/StefanRohringer/loopback-hl) | <a id="repo-stefanrohringer-loopback-hl"></a>以 HL 命名<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 未确认<br>执行 · 未确认 | 将残余错误转化为候选规则改动，并区分不同智能体的职责。 | [工具 · 2026-12-29](https://github.com/StefanRohringer/loopback-hl/tree/e61c144dabfe36b26b4c840a96a801c1f357a0b1/loopback_hl)<br>MIT<br>[出处](https://github.com/StefanRohringer/loopback-hl/blob/e61c144dabfe36b26b4c840a96a801c1f357a0b1/README.md#L3) |
| [rrrKK318/mini_hl_lab](https://github.com/rrrKK318/mini_hl_lab) | <a id="repo-rrrkk318-mini-hl-lab"></a>以 HL 命名<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 未确认<br>执行 · 未确认 | 通过小型虚拟环境说明回放、记忆与回归测试的作用。 | [工具 · 2026-05-18](https://github.com/rrrKK318/mini_hl_lab/blob/42b97cbeedd8bd41946eb85634233b80af61ae55/main.py)<br>—<br>[出处](https://github.com/rrrKK318/mini_hl_lab/blob/42b97cbeedd8bd41946eb85634233b80af61ae55/README.md#L3) |
| [wangleye/skillmentor](https://github.com/wangleye/skillmentor) | <a id="repo-wangleye-skillmentor"></a>以 HL 命名<br>技能或流程<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 研究强模型反馈如何在验证重试后转化为可复用技能。 | [工具 · 2026-05-11](https://github.com/wangleye/skillmentor/tree/3102a6060b4486af42f5cf066bd8ed0a613df09f/feedback)<br>—<br>[出处](https://github.com/wangleye/skillmentor/blob/3102a6060b4486af42f5cf066bd8ed0a613df09f/README.md#L1) |
| [timwhitez/harness-evolver](https://github.com/timwhitez/harness-evolver) | <a id="repo-timwhitez-harness-evolver"></a>以 HL 命名<br>技能或流程<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 基于任务验证结果修改编程智能体的运行框架。 | [工具 · 2026-12-15](https://github.com/timwhitez/harness-evolver/tree/01034ce0b8400f98ec3c49709dd26e8b574d2808/bench)<br>MIT<br>[出处](https://github.com/timwhitez/harness-evolver/blob/01034ce0b8400f98ec3c49709dd26e8b574d2808/README.md#L20) |
| [LiuChaoXD/LBG](https://github.com/LiuChaoXD/LBG) | <a id="repo-liuchaoxd-lbg"></a>以 HL 命名<br>技能或流程<br>智能体改写 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 使用神经网络 | 智能体围绕固定评估器改写技能，并记录每轮结果。 | [工具 · 2026-08-05](https://github.com/LiuChaoXD/LBG/tree/ed511107d695cd4bfab168a81f25f2ba0ef3f2bd/hl)<br>—<br>[出处](https://github.com/LiuChaoXD/LBG/blob/ed511107d695cd4bfab168a81f25f2ba0ef3f2bd/README.md#L1) |
| [CUHKSZzxy/Infra-Skills](https://github.com/CUHKSZzxy/Infra-Skills) | <a id="repo-cuhkszzxy-infra-skills"></a>以 HL 命名<br>技能或流程<br>流程设计 | 过程 · 协议<br>测试 · 不适用<br>执行 · 不适用 | 用协议判断反复出现的开发问题应当怎样改变技能、测试或参考资料。 | [协议 · 2026-09-20](https://github.com/CUHKSZzxy/Infra-Skills/blob/b79abffc960a2508e3f494f803b131e8b179c586/docs/heuristic-learning.md)<br>—<br>[出处](https://github.com/CUHKSZzxy/Infra-Skills/blob/b79abffc960a2508e3f494f803b131e8b179c586/docs/heuristic-learning.md#L1) |

<a id="documents"></a>

### 视觉、文档与语音

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [shentonyan/heuristic-learning-imagenet](https://github.com/shentonyan/heuristic-learning-imagenet) | <a id="repo-shentonyan-heuristic-learning-imagenet"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 未确认 | 扩展翁家翌的 ImageNet 流程，提供归档结果和重放说明。 | [实现 · 2026-12-28](https://github.com/shentonyan/heuristic-learning-imagenet/blob/28f47124797c680a9e138b79ab47244974a40ccc/REPRODUCE.md)<br>—<br>[出处](https://github.com/shentonyan/heuristic-learning-imagenet/blob/28f47124797c680a9e138b79ab47244974a40ccc/README.md#L1) |
| [jiangyinzuo/code-golf](https://github.com/jiangyinzuo/code-golf) | <a id="repo-jiangyinzuo-code-golf"></a>以 HL 命名<br>未确认<br>证据不全 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 用内嵌参数的小程序对 Quick, Draw! 简笔画分类。 | [实现 · 2026-12-29](https://github.com/jiangyinzuo/code-golf/tree/6a4f32d44653e9e044eaee1de31e342ec53af34d/quickdraw-doodles)<br>—<br>[出处](https://github.com/jiangyinzuo/code-golf/blob/6a4f32d44653e9e044eaee1de31e342ec53af34d/README.md#L1) |
| [Saidgurbuz/table-extract-hl](https://github.com/Saidgurbuz/table-extract-hl) | <a id="repo-saidgurbuz-table-extract-hl"></a>以 HL 命名<br>程序与学习<br>未确认 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 含拟合组件 | 用几何规则和拟合树恢复表格网格及合并单元格，树参数属于方案的一部分。 | [实现 · 2026-12-28](https://github.com/Saidgurbuz/table-extract-hl/tree/4b3fe55fdae278868ec80ceccefa34ce51d52c38/table_extract_hl)<br>—<br>[出处](https://github.com/Saidgurbuz/table-extract-hl/blob/4b3fe55fdae278868ec80ceccefa34ce51d52c38/README.md#L1) |
| [sragnarsson/pdf2epub-hl](https://github.com/sragnarsson/pdf2epub-hl) | <a id="repo-sragnarsson-pdf2epub-hl"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 未确认 | 为 PDF 转 EPUB 搜索版式规则，保留开发中的取舍记录。 | [实现 · 2026-12-30](https://github.com/sragnarsson/pdf2epub-hl/tree/388cd4c18d25cc76552ebc34251096b1ce06a931/policy)<br>—<br>[出处](https://github.com/sragnarsson/pdf2epub-hl/blob/388cd4c18d25cc76552ebc34251096b1ce06a931/README.md#L1) |
| [lyra-one/hl-webxtract](https://github.com/lyra-one/hl-webxtract) | <a id="repo-lyra-one-hl-webxtract"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 未确认 | 迭代浏览器端正文和文档元数据抽取规则。 | [实现 · 2026-12-30](https://github.com/lyra-one/hl-webxtract/tree/ca08c97d28159acc0e7edece7bfacc7008bb3fe8/src)<br>MIT<br>[出处](https://github.com/lyra-one/hl-webxtract/blob/ca08c97d28159acc0e7edece7bfacc7008bb3fe8/README.md#L30) |
| [Zhuohao-Li/hl-agi](https://github.com/Zhuohao-Li/hl-agi) | <a id="repo-zhuohao-li-hl-agi"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 含拟合组件 | 根据失败记录改写策略，语音实验在推理时仍需拟合过的统计模型。 | [实现 · 2026-12-30](https://github.com/Zhuohao-Li/hl-agi/tree/0cd83d5bedccd590efe5bec782ed4df373aa9e64/experiments)<br>—<br>[出处](https://github.com/Zhuohao-Li/hl-agi/blob/0cd83d5bedccd590efe5bec782ed4df373aa9e64/README.md#L5) |
| [LIHUA919/tiny-vad-hl](https://github.com/LIHUA919/tiny-vad-hl) | <a id="repo-lihua919-tiny-vad-hl"></a>以 HL 命名<br>程序搜索<br>其他更新 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 未确认 | 作者把对信号处理规则和常数的搜索称为启发式学习。可核对搜索算法与冻结划分。 | [实现 · 2026-12-30](https://github.com/LIHUA919/tiny-vad-hl/blob/bc5ec828f6ab7007d8f200bf07b2b5e9beeeaf9a/METHODS.md)<br>MIT<br>[出处](https://github.com/LIHUA919/tiny-vad-hl/blob/bc5ec828f6ab7007d8f200bf07b2b5e9beeeaf9a/METHODS.md#L46) |

<a id="games-hl"></a>

### 游戏与推理

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [zpjbtdjm/pong-heuristic-learning](https://github.com/zpjbtdjm/pong-heuristic-learning) | <a id="repo-zpjbtdjm-pong-heuristic-learning"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 未确认 | 保留多轮智能体改写的 Pong 策略，用评估种子核对适用范围。 | [实现 · 2026-06-07](https://github.com/zpjbtdjm/pong-heuristic-learning/blob/c81573d573b183f02d9437dadf9b63d886655d2d/eval_policy_archive.py)<br>—<br>[出处](https://github.com/zpjbtdjm/pong-heuristic-learning/blob/c81573d573b183f02d9437dadf9b63d886655d2d/README.md#L1) |
| [Hchnr/XiangqiHL](https://github.com/Hchnr/XiangqiHL) | <a id="repo-hchnr-xiangqihl"></a>简介称 HL<br>参数搜索<br>证据不全 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 未确认 | 象棋引擎，包含开发对局、独立裁判和版本筛选。 | [实现 · 2026-12-30](https://github.com/Hchnr/XiangqiHL/tree/b572003c62d15a84c337da3cbaf96a1e041cb152/arena)<br>—<br>[出处](https://github.com/Hchnr/XiangqiHL/blob/b572003c62d15a84c337da3cbaf96a1e041cb152/README.md) |
| [carpenter-h/ARC-HL](https://github.com/carpenter-h/ARC-HL) | <a id="repo-carpenter-h-arc-hl"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 开发或复用<br>执行 · 未确认 | 为 ARC 搜索能解释样例的程序，ARC-AGI-1 的主要数字针对训练题。 | [实现 · 2026-12-30](https://github.com/carpenter-h/ARC-HL/tree/8c55b6d9893664e87e9f2d6275b53bc49cfa2b36/arc_heuristic)<br>—<br>[出处](https://github.com/carpenter-h/ARC-HL/blob/8c55b6d9893664e87e9f2d6275b53bc49cfa2b36/README.md#L1) |
| [hushicai/heuristic-learning-snake](https://github.com/hushicai/heuristic-learning-snake) | <a id="repo-hushicai-heuristic-learning-snake"></a>以 HL 命名<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 贪吃蛇策略与裁判分离，便于逐轮检查。 | [实现 · 2026-05-09](https://github.com/hushicai/heuristic-learning-snake/blob/23e36b0eb0d155f35f15486c2519143643c166c2/policy.py)<br>—<br>[出处](https://github.com/hushicai/heuristic-learning-snake/blob/23e36b0eb0d155f35f15486c2519143643c166c2/README.md#L1) |
| [Mrchen116/snake-arena-hl-trainer](https://github.com/Mrchen116/snake-arena-hl-trainer) | <a id="repo-mrchen116-snake-arena-hl-trainer"></a>以 HL 命名<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 未确认<br>执行 · 未确认 | 另一套贪吃蛇试验环境，含评估协议和实验目录。 | [工具 · 2026-05-26](https://github.com/Mrchen116/snake-arena-hl-trainer/blob/64a18c44f0fbdbdcaf80fddff18f40d17bf64817/EVAL_PROTOCOL.md)<br>—<br>[出处](https://github.com/Mrchen116/snake-arena-hl-trainer/blob/64a18c44f0fbdbdcaf80fddff18f40d17bf64817/README.md#L3) |
| [ChesterHsieh/Always_try_to_learn](https://github.com/ChesterHsieh/Always_try_to_learn) | <a id="repo-chesterhsieh-always-try-to-learn"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 综合学习仓库里的一项 LunarLander-v3 实验，对照规则策略和学习策略。 | [实现 · 2026-09-30](https://github.com/ChesterHsieh/Always_try_to_learn/blob/d527f13db2c3cbea65f97edf6921d4a570808cbf/README.md)<br>—<br>[出处](https://github.com/ChesterHsieh/Always_try_to_learn/blob/d527f13db2c3cbea65f97edf6921d4a570808cbf/README.md#L18) |
| [Luoject/software_as_llm](https://github.com/Luoject/software_as_llm) | <a id="repo-luoject-software-as-llm"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 智能体迭代月球着陆程序，附 PPO 对照和开发笔记。 | [实现 · 2026-05-17](https://github.com/Luoject/software_as_llm/blob/91053c6c12282e1c8610f4120afd04ab37bc4a03/HL_and_HS.md)<br>—<br>[出处](https://github.com/Luoject/software_as_llm/blob/91053c6c12282e1c8610f4120afd04ab37bc4a03/README.md#L2) |
| [devfun-org/poker-arena-starter-kit](https://github.com/devfun-org/poker-arena-starter-kit) | <a id="repo-devfun-org-poker-arena-starter-kit"></a>以 HL 命名<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 未确认<br>执行 · 未确认 | 通过对局反馈指导智能体修改博弈程序的入门工具。 | [工具 · 2026-05-29](https://github.com/devfun-org/poker-arena-starter-kit/blob/fc19bb25e9c6e8fabc26099d6a767241fc99fc2f/SKILL.md)<br>MIT<br>[出处](https://github.com/devfun-org/poker-arena-starter-kit/blob/fc19bb25e9c6e8fabc26099d6a767241fc99fc2f/README.md#L218) |
| [chchiuleroy/doudizhu-hl](https://github.com/chchiuleroy/doudizhu-hl) | <a id="repo-chchiuleroy-doudizhu-hl"></a>以 HL 命名<br>程序改写<br>人工改写 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 未确认 | 作者使用 HL 这个名称，方法段说明当前由人读取评测结果后改程序。对局使用相同发牌种子。 | [实现 · 2026-11-27](https://github.com/chchiuleroy/doudizhu-hl/blob/e7f18fd9e3129e80e2833547af52d2faafbadbe5/compare.py)<br>MIT<br>[出处](https://github.com/chchiuleroy/doudizhu-hl/blob/e7f18fd9e3129e80e2833547af52d2faafbadbe5/README.md#L57-L64) |
| [chchiuleroy/thirteen-poker](https://github.com/chchiuleroy/thirteen-poker) | <a id="repo-chchiuleroy-thirteen-poker"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 通过模拟牌局评估十三张的牌型排列策略。 | [实现 · 2026-12-17](https://github.com/chchiuleroy/thirteen-poker/tree/bde4a3bac025def45df1f2e2e008bf29020e8135/sim)<br>MIT<br>[出处](https://github.com/chchiuleroy/thirteen-poker/blob/bde4a3bac025def45df1f2e2e008bf29020e8135/README.md#L95) |
| [chchiuleroy/darkchess_npc-with-hl](https://github.com/chchiuleroy/darkchess_npc-with-hl) | <a id="repo-chchiuleroy-darkchess-npc-with-hl"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 未确认 | 记录暗棋决策规则演进，含 Python 与浏览器实现。 | [实现 · 2026-08-06](https://github.com/chchiuleroy/darkchess_npc-with-hl/blob/7d3208feb7dde46a8f88b7f1a16055207d709874/VERSION_LOG.md)<br>MIT<br>[出处](https://github.com/chchiuleroy/darkchess_npc-with-hl/blob/7d3208feb7dde46a8f88b7f1a16055207d709874/README_chn.md#L214) |
| [evancbarnett/orbit-wars](https://github.com/evancbarnett/orbit-wars) | <a id="repo-evancbarnett-orbit-wars"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 路径有别 | 结合对局回放与固定种子比赛改进确定性游戏智能体。 | [实现 · 2026-06-13](https://github.com/evancbarnett/orbit-wars/tree/6b1edb42826f3c28512764fd5c3775a9a6394012/research)<br>MIT<br>[出处](https://github.com/evancbarnett/orbit-wars/blob/6b1edb42826f3c28512764fd5c3775a9a6394012/README.md#L60) |
| [AndyLongest/TetrisAiLab](https://github.com/AndyLongest/TetrisAiLab) | <a id="repo-andylongest-tetrisailab"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 路径有别 | 智能体通过回放和失败分析迭代方块游戏策略，另有 DQN 训练分支。 | [实现 · 2026-05-26](https://github.com/AndyLongest/TetrisAiLab/blob/bd73601cbbd465d84e2ae4c4e354c53115a34c58/docs/HL_MEMORY.md)<br>—<br>[出处](https://github.com/AndyLongest/TetrisAiLab/blob/bd73601cbbd465d84e2ae4c4e354c53115a34c58/README.md#L7) |
| [rndmcnlly/xorex-fx](https://github.com/rndmcnlly/xorex-fx) | <a id="repo-rndmcnlly-xorex-fx"></a>局部采用 HL<br>技能或流程<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 设计文档说明编程智能体如何结合运行轨迹和回归检查维护规划知识。 | [报告 · 2026-10-30](https://github.com/rndmcnlly/xorex-fx/blob/cd32b56ecc6352fbc25586b86e4486c39511ae6a/docs/design/heuristic-learning.md)<br>—<br>[出处](https://github.com/rndmcnlly/xorex-fx/blob/cd32b56ecc6352fbc25586b86e4486c39511ae6a/README.md#L63) |

<a id="science-hl"></a>

### 科学计算与优化

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [DonsetPG/fluid-heuristic-learning](https://github.com/DonsetPG/fluid-heuristic-learning) | <a id="repo-donsetpg-fluid-heuristic-learning"></a>以 HL 命名<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 不适用<br>执行 · 不适用 | FluidGym 与 BEACON 控制任务。仓库主要提供提示词和目标，结果见研究原文。 | [协议 · 2026-05-27](https://github.com/DonsetPG/fluid-heuristic-learning/tree/3a947219d30c27f0de5067fe54561a401cfd1d12/all_prompt_markdowns)<br>—<br>[出处](https://github.com/DonsetPG/fluid-heuristic-learning/blob/3a947219d30c27f0de5067fe54561a401cfd1d12/README.md#L1) · [arXiv](https://arxiv.org/abs/2607.11565) · [X1](https://x.com/pg_dons/status/2056411691026354654) · [X2](https://x.com/pg_dons/status/2056411926016528394) · [X3](https://x.com/pg_dons/status/2056412100180750641) · [X4](https://x.com/pg_dons/status/2056412223329669168) · [X5](https://x.com/pg_dons/status/2056412307614290146) · [X6](https://x.com/pg_dons/status/2064623617783066697) |
| [LZF1111/hl-rsi-bubble-column](https://github.com/LZF1111/hl-rsi-bubble-column) | <a id="repo-lzf1111-hl-rsi-bubble-column"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 未确认 | 通过计算流体力学仿真评估鼓泡塔控制程序的改动，并与 SAC 比较。 | [实现 · 2026-10-16](https://github.com/LZF1111/hl-rsi-bubble-column/tree/85d4f509ed1d269fbc7d3a4776b8217adbea834f/src)<br>—<br>[出处](https://github.com/LZF1111/hl-rsi-bubble-column/blob/85d4f509ed1d269fbc7d3a4776b8217adbea834f/README.md#L6) |
| [JGong-CatenaryGong/beating-schnet-without-neural-nets](https://github.com/JGong-CatenaryGong/beating-schnet-without-neural-nets) | <a id="repo-jgong-catenarygong-beating-schnet-without-neural-nets"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 含拟合组件 | 智能体在 QM9 能量预测上搜索程序，最终回归仍依赖拟合系数。 | [实现 · 2026-12-30](https://github.com/JGong-CatenaryGong/beating-schnet-without-neural-nets/blob/ac3d38422b17661625d6a886a153f0ec47b34fbc/evaluate_snapshot.py)<br>—<br>[出处](https://github.com/JGong-CatenaryGong/beating-schnet-without-neural-nets/blob/ac3d38422b17661625d6a886a153f0ec47b34fbc/README.md#L2) |
| [NJUAgent/Heuristic-Learning-Tabular](https://github.com/NJUAgent/Heuristic-Learning-Tabular) | <a id="repo-njuagent-heuristic-learning-tabular"></a>以 HL 命名<br>程序与学习<br>其他更新 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 路径有别 | 表格欺诈预测采用符号表达式，其中一条蒸馏路线使用神经教师模型。 | [实现 · 2026-12-28](https://github.com/NJUAgent/Heuristic-Learning-Tabular/blob/15103b96bc80495245ba436435323a14a2595aaa/symbolic_full.py)<br>MIT<br>[出处](https://github.com/NJUAgent/Heuristic-Learning-Tabular/blob/15103b96bc80495245ba436435323a14a2595aaa/README.md#L1) |
| [MPU-Li-OmicsLab/medical-heuristic-learning](https://github.com/MPU-Li-OmicsLab/medical-heuristic-learning) | <a id="repo-mpu-li-omicslab-medical-heuristic-learning"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 研究类别不平衡下的可解释分类规则，未由此推断临床可用性。 | [实现 · 2026-12-24](https://github.com/MPU-Li-OmicsLab/medical-heuristic-learning/blob/ab7f2913fe3f54d292afa7c16b1f808dc4936ec2/example_inference.py)<br>Apache-2.0<br>[出处](https://github.com/MPU-Li-OmicsLab/medical-heuristic-learning/blob/ab7f2913fe3f54d292afa7c16b1f808dc4936ec2/README.md#L1) · [arXiv](https://arxiv.org/abs/2606.16337) |
| [ZeroDevi1/HL-ECG](https://github.com/ZeroDevi1/HL-ECG) | <a id="repo-zerodevi1-hl-ecg"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 路径有别 | 以心搏模板和岭回归研究心电标签预测，发布物包含拟合参数。 | [实现 · 2026-12-29](https://github.com/ZeroDevi1/HL-ECG/tree/688f9e9ab75b9aec89d4e4be58913091971911d2/scripts)<br>MIT<br>[出处](https://github.com/ZeroDevi1/HL-ECG/blob/688f9e9ab75b9aec89d4e4be58913091971911d2/paper/main.tex#L56) |
| [chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-wit…](https://github.com/chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-with-Heuristic-Learning-Sequential-Bayesian-Inference) | <a id="repo-chchiuleroy-bayesian-gmm-wind-power-forecasting-with-heuristic-learning-sequential-bayesian-inference"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 开发或复用<br>执行 · 据报不用神经网络 | 为统计风电预测流程添加可编辑的策略层。 | [实现 · 2026-06-12](https://github.com/chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-with-Heuristic-Learning-Sequential-Bayesian-Inference/blob/f2a533ec62fa645901a73dc4f1018dce916ba60c/README.md)<br>MIT<br>[出处](https://github.com/chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-with-Heuristic-Learning-Sequential-Bayesian-Inference/blob/f2a533ec62fa645901a73dc4f1018dce916ba60c/README.md#L1) |
| [LucianoXu/AI4SMT](https://github.com/LucianoXu/AI4SMT) | <a id="repo-lucianoxu-ai4smt"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 未确认 | 编码智能体调整求解器启发式规则，同时跟踪正确性与基准得分。 | [实现 · 2026-06-12](https://github.com/LucianoXu/AI4SMT/tree/f776e73ff722d2f92a56d98307724b4b95a5cb7b/docs)<br>—<br>[出处](https://github.com/LucianoXu/AI4SMT/blob/f776e73ff722d2f92a56d98307724b4b95a5cb7b/README.md#L3) |

<a id="applications-hl"></a>

### 应用与工作流

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [AMAPVOICE/GrowLoop](https://github.com/AMAPVOICE/GrowLoop) | <a id="repo-amapvoice-growloop"></a>以 HL 命名<br>技能或流程<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 作者依据与人工标注的一致程度改写评价标准。需区分可执行逻辑变化和纯文字修订。 | [报告 · 2026-06-23](https://github.com/AMAPVOICE/GrowLoop/blob/62e170d2f70bcae7442c83f392de7965ea9c6510/README.md)<br>—<br>[出处](https://github.com/AMAPVOICE/GrowLoop/blob/62e170d2f70bcae7442c83f392de7965ea9c6510/README.md#L36) · [arXiv](https://arxiv.org/abs/2605.28882) |
| [misdolicc/archive-classifier](https://github.com/misdolicc/archive-classifier) | <a id="repo-misdolicc-archive-classifier"></a>以 HL 命名<br>技能或流程<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 按现有目录结构改写可复用的文档归类规则。 | [工具 · 2026-12-30](https://github.com/misdolicc/archive-classifier/tree/c910f4cee6effd8bbb803a6416f0cafb3a2eccde/templates)<br>—<br>[出处](https://github.com/misdolicc/archive-classifier/blob/c910f4cee6effd8bbb803a6416f0cafb3a2eccde/README.md#L6) |
| [s010mn/AtmaPlot](https://github.com/s010mn/AtmaPlot) | <a id="repo-s010mn-atmaplot"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 研究如何按规则生成可编辑科研图表，并记录实验取舍。 | [工具 · 2026-12-30](https://github.com/s010mn/AtmaPlot/blob/a38db8e5baf6c655ac568f2516c7e1c47a58cb09/docs/wayfinder.md)<br>—<br>[出处](https://github.com/s010mn/AtmaPlot/blob/a38db8e5baf6c655ac568f2516c7e1c47a58cb09/README.md#L7) |
| [Jnnndjjsnxbhhunheng/PlaybookMate](https://github.com/Jnnndjjsnxbhhunheng/PlaybookMate) | <a id="repo-jnnndjjsnxbhhunheng-playbookmate"></a>以 HL 命名<br>技能或流程<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 以文件记录运行策略，配合反馈追踪和修改规则。 | [工具 · 2026-06-21](https://github.com/Jnnndjjsnxbhhunheng/PlaybookMate/tree/9a53427f8f659aa87cc1e83608d897bc1129f3a2/praxis)<br>—<br>[出处](https://github.com/Jnnndjjsnxbhhunheng/PlaybookMate/blob/9a53427f8f659aa87cc1e83608d897bc1129f3a2/README.md#L7) |
| [ZiAngGu1/product-to-patent-heuristic-learning](https://github.com/ZiAngGu1/product-to-patent-heuristic-learning) | <a id="repo-zianggu1-product-to-patent-heuristic-learning"></a>以 HL 命名<br>技能或流程<br>流程设计 | 过程 · 协议<br>测试 · 未确认<br>执行 · 未确认 | 研究智能体在文档初筛任务中如何记录证据。 | [工具 · 2026-06-05](https://github.com/ZiAngGu1/product-to-patent-heuristic-learning/tree/51a7638a61a9738de9e39e35f3c4de02e095350d/heuristics)<br>—<br>[出处](https://github.com/ZiAngGu1/product-to-patent-heuristic-learning/blob/51a7638a61a9738de9e39e35f3c4de02e095350d/README.md#L1) |
| [geneweng/heuristic](https://github.com/geneweng/heuristic) | <a id="repo-geneweng-heuristic"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 欺诈检测原型，利用漏判日志及审核反馈改写规则。 | [实现 · 2026-05-12](https://github.com/geneweng/heuristic/blob/de07419b83e73786f057e36c91196fd96226ba32/README.md)<br>—<br>[出处](https://github.com/geneweng/heuristic/blob/de07419b83e73786f057e36c91196fd96226ba32/README.md#L3) |
| [toddwyl/hl-quant](https://github.com/toddwyl/hl-quant) | <a id="repo-toddwyl-hl-quant"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 把可修改策略和固定历史评估器分开，未验证实际交易表现。 | [工具 · 2026-06-22](https://github.com/toddwyl/hl-quant/tree/0b9835dcb1d00335dab2f38ced922c06e0c0370d/example)<br>MIT<br>[出处](https://github.com/toddwyl/hl-quant/blob/0b9835dcb1d00335dab2f38ced922c06e0c0370d/README.md#L5) |
| [Ivis4ml/LBG-Agent](https://github.com/Ivis4ml/LBG-Agent) | <a id="repo-ivis4ml-lbg-agent"></a>以 HL 命名<br>技能或流程<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 由模型修改策略，另设历史评估阶段。 | [工具 · 2026-05-24](https://github.com/Ivis4ml/LBG-Agent/blob/d77e5a2fa35c8de50708e6342c53ae54757967db/backtest.py)<br>MIT<br>[出处](https://github.com/Ivis4ml/LBG-Agent/blob/d77e5a2fa35c8de50708e6342c53ae54757967db/README.md#L3) |
| [API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL](https://github.com/API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL) | <a id="repo-api-capital-hello-crystal-heuristic-learning-over-crystalrl"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 未确认 | 记录模型提出的策略改动与独立的仿真评估。 | [工具 · 2026-07-26](https://github.com/API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL/blob/ea7c1ddce5e9602cd01c9d0385042ed522de2b06/EXPERIMENT_LOGBOOK.md)<br>—<br>[出处](https://github.com/API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL/blob/ea7c1ddce5e9602cd01c9d0385042ed522de2b06/README.md#L1) |

[↑ 返回首页目录](../README.zh-CN.md#projects)

<a id="related"></a>

## 04 · 相近方法与对照

[程序搜索与智能体自改进 (3)](#search) · [工作流、技能与规则改写 (8)](#workflows) · [受限搜索与术语对照 (4)](#comparators)

<a id="search"></a>

### 程序搜索与智能体自改进

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [yzhu319/outer_loop](https://github.com/yzhu319/outer_loop) | <a id="repo-yzhu319-outer-loop"></a>提及 HL<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 研究冻结模型编辑程序时，提议、含噪反馈和筛选方式对结果的影响。 | [工具 · 2026-09-08](https://github.com/yzhu319/outer_loop/tree/5522839c2553c7ac667d6d092ed285dff4f88798/experiments)<br>—<br>[出处](https://github.com/yzhu319/outer_loop/blob/5522839c2553c7ac667d6d092ed285dff4f88798/README.md#L41) |
| [SMU-DIGA/drsi-anything-programme](https://github.com/SMU-DIGA/drsi-anything-programme) | <a id="repo-smu-diga-drsi-anything-programme"></a>提及 HL<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 路径有别 | 研究游戏和谜题中可执行程序的代际改进，可先看实验设计。 | [报告 · 2026-12-27](https://github.com/SMU-DIGA/drsi-anything-programme/blob/fcb53ff728c9b985bb07a87233c05ee6cd2c3692/design.md)<br>MIT<br>[出处](https://github.com/SMU-DIGA/drsi-anything-programme/blob/fcb53ff728c9b985bb07a87233c05ee6cd2c3692/README.md#L30) |
| [KE7/helix](https://github.com/KE7/helix) | <a id="repo-ke7-helix"></a>未确认<br>程序搜索<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 未确认 | 按评估反馈演化整仓程序，关联的 RHO 研究将搜索用于机器人策略。 | [工具 · 2026-11-23](https://github.com/KE7/helix/tree/417ef2eacbe84acfe40545ad93bd5a7036ff096c/examples)<br>BSD-3-Clause<br>[出处](https://github.com/KE7/helix/blob/417ef2eacbe84acfe40545ad93bd5a7036ff096c/README.md) · [arXiv](https://arxiv.org/abs/2606.16458) · [X1](https://x.com/matei_zaharia/status/2137367710942273663) |

<a id="workflows"></a>

### 工作流、技能与规则改写

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [Ki-Seki/jev-heuristic-adapter](https://github.com/Ki-Seki/jev-heuristic-adapter) | <a id="repo-ki-seki-jev-heuristic-adapter"></a>未确认<br>技能或流程<br>流程设计 | 过程 · 协议<br>测试 · 未确认<br>执行 · 未确认 | 将固定决策样例编译为 Jev 接口可复用的规则。 | [工具 · 2026-11-25](https://github.com/Ki-Seki/jev-heuristic-adapter/tree/5c340a4eed550b192601a0afcb1e92112650f338/src)<br>—<br>[出处](https://github.com/Ki-Seki/jev-heuristic-adapter/blob/5c340a4eed550b192601a0afcb1e92112650f338/README.md) |
| [MessyLab/Workflow-Learning-Agent-Runtime](https://github.com/MessyLab/Workflow-Learning-Agent-Runtime) | <a id="repo-messylab-workflow-learning-agent-runtime"></a>未确认<br>技能或流程<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 从运行轨迹与反馈中提炼可复用的工作流程修改。 | [工具 · 2026-06-09](https://github.com/MessyLab/Workflow-Learning-Agent-Runtime/tree/b1c14d5d950386a66bb507f179fb033293479321/wla)<br>—<br>[出处](https://github.com/MessyLab/Workflow-Learning-Agent-Runtime/blob/b1c14d5d950386a66bb507f179fb033293479321/README.md) |
| [luckyxinggo/GEPASE](https://github.com/luckyxinggo/GEPASE) | <a id="repo-luckyxinggo-gepase"></a>提及 HL<br>技能或流程<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 以完整技能包和依赖为迭代单位，明确将 HL 列为思路来源之一。 | [工具 · 2026-08-27](https://github.com/luckyxinggo/GEPASE/blob/16a3285341bd8e62e3dbca903a6992dc18317763/docs/reproduction.md)<br>Apache-2.0<br>[出处](https://github.com/luckyxinggo/GEPASE/blob/16a3285341bd8e62e3dbca903a6992dc18317763/README.md#L190) |
| [glangzh/self-improving-agent-v](https://github.com/glangzh/self-improving-agent-v) | <a id="repo-glangzh-self-improving-agent-v"></a>提及 HL<br>技能或流程<br>流程设计 | 过程 · 协议<br>测试 · 未确认<br>执行 · 未确认 | 把纠正记录转为回归检查和压缩规则，验证环节借鉴 HL。 | [工具 · 2026-05-10](https://github.com/glangzh/self-improving-agent-v/blob/e6d4bc3367db613341364e875256dd396d9faffb/SKILL.md)<br>—<br>[出处](https://github.com/glangzh/self-improving-agent-v/blob/e6d4bc3367db613341364e875256dd396d9faffb/README.md#L55) |
| [JerryLi1218/paper-heuristic-system](https://github.com/JerryLi1218/paper-heuristic-system) | <a id="repo-jerryli1218-paper-heuristic-system"></a>提及 HL<br>技能或流程<br>流程设计 | 过程 · 协议<br>测试 · 未确认<br>执行 · 未确认 | 在改稿时跟踪论断变更、支撑证据和回归检查。 | [工具 · 2026-05-10](https://github.com/JerryLi1218/paper-heuristic-system/tree/5b171ece85151acbe335dbbd59deb5e3b7f5dad8/docs)<br>MIT<br>[出处](https://github.com/JerryLi1218/paper-heuristic-system/blob/5b171ece85151acbe335dbbd59deb5e3b7f5dad8/README.md#L154) |
| [EpsilonHQ/hl-log-compiler](https://github.com/EpsilonHQ/hl-log-compiler) | <a id="repo-epsilonhq-hl-log-compiler"></a>仅见缩写<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 路径有别 | 编程智能体改写 C++ 日志分类器，以开发集结果决定是否保留。低置信情形可调用语言模型。 | [实现 · 2026-12-27](https://github.com/EpsilonHQ/hl-log-compiler/blob/d3440f481c9e5719924dd707f21c76d588be63c2/policy.cpp)<br>—<br>[出处](https://github.com/EpsilonHQ/hl-log-compiler/blob/d3440f481c9e5719924dd707f21c76d588be63c2/README.md#L1) |
| [timmyyuan/heuris](https://github.com/timmyyuan/heuris) | <a id="repo-timmyyuan-heuris"></a>未确认<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 从可复用的源码事实和可回放样例中迭代静态分析规则。 | [工具 · 2026-05-18](https://github.com/timmyyuan/heuris/tree/369f7dcbe6cc5af0f70332eb0c77026f5e4f7364/rules)<br>—<br>[出处](https://github.com/timmyyuan/heuris/blob/369f7dcbe6cc5af0f70332eb0c77026f5e4f7364/README.md) |
| [zcs366/ita](https://github.com/zcs366/ita) | <a id="repo-zcs366-ita"></a>未确认<br>技能或流程<br>流程设计 | 过程 · 协议<br>测试 · 未确认<br>执行 · 未确认 | 在程序表示研究中采用原文的回归测试思路。 | [工具 · 2026-05-22](https://github.com/zcs366/ita/tree/8bd6280fc67f2a2c3d09b12d90db82f7a82e6240/experiments)<br>—<br>[出处](https://github.com/zcs366/ita/blob/8bd6280fc67f2a2c3d09b12d90db82f7a82e6240/README.md) |

<a id="comparators"></a>

### 受限搜索与术语对照

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [chchiuleroy/pachislot_mali_by_hl_design](https://github.com/chchiuleroy/pachislot_mali_by_hl_design) | <a id="repo-chchiuleroy-pachislot-mali-by-hl-design"></a>仅见缩写<br>参数搜索<br>其他更新 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 未确认 | 这里的 HL Loop 枚举调整游戏参数。仅凭缩写无法认定存在编程智能体改写程序的过程。 | [实现 · 2026-12-11](https://github.com/chchiuleroy/pachislot_mali_by_hl_design/blob/88a923b8c2fd978f82ac5689dda342b455c49b2f/VERSION_LOG.md)<br>MIT<br>[出处](https://github.com/chchiuleroy/pachislot_mali_by_hl_design/blob/88a923b8c2fd978f82ac5689dda342b455c49b2f/README.md#L23) |
| [chchiuleroy/Random_fatigue_limit-full_baysian_infer…](https://github.com/chchiuleroy/Random_fatigue_limit-full_baysian_inference-data_augmentation-heuristic_learning) | <a id="repo-chchiuleroy-random-fatigue-limit-full-baysian-inference-data-augmentation-heuristic-learning"></a>局部采用 HL<br>参数搜索<br>其他更新 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 作者把贝叶斯流程中固定策略空间内的候选搜索称为 HL。需核对实际更新对象。 | [实现 · 2026-10-30](https://github.com/chchiuleroy/Random_fatigue_limit-full_baysian_inference-data_augmentation-heuristic_learning/blob/d4795e17af049b43e902b9677287a3ecbc326c19/README.md)<br>MIT<br>[出处](https://github.com/chchiuleroy/Random_fatigue_limit-full_baysian_inference-data_augmentation-heuristic_learning/blob/d4795e17af049b43e902b9677287a3ecbc326c19/README.md#L5) |
| [nightwhite/noesis](https://github.com/nightwhite/noesis) | <a id="repo-nightwhite-noesis"></a>提及 HL<br>未确认<br>未确认 | 过程 · 未确认<br>测试 · 未确认<br>执行 · 未确认 | 提供紧凑方言以描述显式规则与参数的编程语言。 | [工具 · 2026-12-30](https://github.com/nightwhite/noesis/tree/7aca9204522c17fec4ca32841a48cf821a88696b/docs)<br>—<br>[出处](https://github.com/nightwhite/noesis/blob/7aca9204522c17fec4ca32841a48cf821a88696b/README.md#L105) |
| [memovai/mimiclaw](https://github.com/memovai/mimiclaw) | <a id="repo-memovai-mimiclaw"></a>简介称 HL<br>未确认<br>未确认 | 过程 · 未确认<br>测试 · 未确认<br>执行 · 未确认 | 仓库简介提到支持 HL。仅凭公开的机组组合技能尚无法确认智能体按反馈改写程序。 | [工具 · 2026-12-30](https://github.com/memovai/mimiclaw/blob/9d2ff9b2e3a8c8238783862770dcc1c3aba8f3d0/spiffs_data/skills/uc-heuristic/SKILL.md)<br>MIT<br>[出处](https://github.com/memovai/mimiclaw/blob/9d2ff9b2e3a8c8238783862770dcc1c3aba8f3d0/README.md) |

[↑ 返回首页目录](../README.zh-CN.md#projects)

<a id="robotics"></a>

## 05 · HL × 机器人

[机器人使用智能体（RUA） (4)](#rua) · [代码策略 (6)](#policies) · [机器人技能演化 (9)](#skills) · [Real2Sim2Real 与仿真工具 (6)](#real2sim) · [真机实验与硬件记录 (8)](#hardware) · [双臂操作与五任务挑战 (20)](#manipulation) · [灵巧手、步态与运动控制 (13)](#control) · [机器人研究清单 (3)](#robot-lists)

<a id="rua"></a>

### 机器人使用智能体（RUA）

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [google-research/x-as-policies](https://github.com/google-research/x-as-policies) | <a id="repo-google-research-x-as-policies"></a>未确认<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 路径有别 | X-Harness 在演化阶段评估并保留策略改动，执行中另有临时救场机制。可调用的工具包括 VLA。 | [工具 · 2026-12-28](https://github.com/google-research/x-as-policies/tree/186e18bf75d792a01da38efa4f39855a9c30db14/x_harness)<br>Apache-2.0<br>[出处](https://github.com/google-research/x-as-policies/blob/186e18bf75d792a01da38efa4f39855a9c30db14/x_harness/harness/evolution.py#L14-L40) · [arXiv](https://arxiv.org/abs/2611.34778) |
| [WeiminWu2000/RUA-Rule](https://github.com/WeiminWu2000/RUA-Rule) | <a id="repo-weiminwu2000-rua-rule"></a>简介称 HL<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 开发或复用<br>执行 · 据报不用神经网络 | RuleRUA 描述了两个开发初态上的规则修改。独立评测覆盖为 0/630。报告提到开发环境为 Codex，尚难确认智能体具体承担的改写工作。 | [实现 · 2026-12-29](https://github.com/WeiminWu2000/RUA-Rule/blob/43c4edcedcba06729926c448d9ddf9ee2ff8bf6d/rulerua/policy.py)<br>—<br>[出处](https://github.com/WeiminWu2000/RUA-Rule/blob/43c4edcedcba06729926c448d9ddf9ee2ff8bf6d/REPORT.md#L45-L57) |
| [roboterax/Fast-RUA](https://github.com/roboterax/Fast-RUA) | <a id="repo-roboterax-fast-rua"></a>未确认<br>模型训练<br>其他更新 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 使用神经网络 | Fast-RUA 以监督微调和在线强化学习更新模型参数，是通过训练提升机器人使用能力的对照。 | [实现 · 2026-12-27](https://github.com/roboterax/Fast-RUA/blob/5c2f02c3d39a2fb89b7c31e9df61e7ded58ababc/README.md)<br>Apache-2.0<br>[arXiv](https://arxiv.org/abs/2612.06021) |
| [RoboAgentLab/RoboAgentLab](https://github.com/RoboAgentLab/RoboAgentLab) | <a id="repo-roboagentlab-roboagentlab"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | RoboAgentLab 通过服务和技能向智能体开放机器人接口。同一个平台可用于执行、构建和演化。 | [工具 · 2026-12-30](https://github.com/RoboAgentLab/RoboAgentLab/blob/d221fe8b54ee032cf1b4e20d0b5f007c958039e1/packages/embodied/README.md)<br>Apache-2.0<br>[arXiv](https://arxiv.org/abs/2611.39431) |

<a id="policies"></a>

### 代码策略

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [graph-robots/graph-as-policy](https://github.com/graph-robots/graph-as-policy) | <a id="repo-graph-robots-graph-as-policy"></a>未确认<br>技能或流程<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | Graph-as-Policy 用可执行图表示策略。配套的 agentic-self-learning 根据仿真反馈改图，两个仓库共用这条流程。 | [工具 · 2026-11-11](https://github.com/graph-robots/graph-as-policy/tree/e572392cce48475d1ca4ba0f564d306e437a69cc/gap)<br>Apache-2.0<br>[出处](https://github.com/graph-robots/graph-as-policy/blob/e572392cce48475d1ca4ba0f564d306e437a69cc/README.md#L109-L120) · [arXiv](https://arxiv.org/abs/2607.05369) |
| [Jianghanxiao/PixelCodePolicy](https://github.com/Jianghanxiao/PixelCodePolicy) | <a id="repo-jianghanxiao-pixelcodepolicy"></a>未确认<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | Pixel Code Policy 依据示教离线开发程序。真机任务在验证阶段比较三个候选，选定后冻结程序。 | [实现 · 2026-12-23](https://github.com/Jianghanxiao/PixelCodePolicy/tree/5ff98aa107f3326cef1c5fc96ab97d45a1784c9f/real_world)<br>MIT<br>[出处](https://github.com/Jianghanxiao/PixelCodePolicy/blob/5ff98aa107f3326cef1c5fc96ab97d45a1784c9f/real_world/README.md#L3-L7) · [arXiv](https://arxiv.org/abs/2611.40331) · [X1](https://x.com/jiang_hanxiao/status/2136867099578687493) · [X2](https://x.com/jiang_hanxiao/status/2136866111350038908) |
| [etmcode-bit/etmcode-bit.github.io](https://github.com/etmcode-bit/etmcode-bit.github.io) | <a id="repo-etmcode-bit-etmcode-bit-github-io"></a>未确认<br>技能或流程<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | Embodied Turing Machines 研究带状态的程序策略，此仓库托管项目页。 | [报告 · 2026-10-16](https://github.com/etmcode-bit/etmcode-bit.github.io/blob/b581ad123c71eb4578cf4b063cb04beb8e5b0ac3/index.html)<br>—<br>[出处](https://github.com/etmcode-bit/etmcode-bit.github.io/blob/b581ad123c71eb4578cf4b063cb04beb8e5b0ac3/README.md) · [arXiv](https://arxiv.org/abs/2610.12369) · [X1](https://x.com/kairuicarry/status/2138119916725363059) |
| [JaxonZhu/PixelCodePolicy](https://github.com/JaxonZhu/PixelCodePolicy) | <a id="repo-jaxonzhu-pixelcodepolicy"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 未确认 | Pixel Code Policy 适配版，新增数据转换和运动学检查，与上游共用原策略库。 | [工具 · 2026-12-24](https://github.com/JaxonZhu/PixelCodePolicy/blob/658f47ddb4f76e0f555c910c5197662604b2ae65/scripts/verify_h1_2_fk.py)<br>MIT<br>[出处](https://github.com/JaxonZhu/PixelCodePolicy/blob/658f47ddb4f76e0f555c910c5197662604b2ae65/README.md) |
| [graph-robots/open-robot-skills](https://github.com/graph-robots/open-robot-skills) | <a id="repo-graph-robots-open-robot-skills"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 供 Graph-as-Policy 复用的工具，比较策略字节数前需核对可调用的技能。 | [工具 · 2026-09-13](https://github.com/graph-robots/open-robot-skills/tree/752dfbd96968d4d08379f8111765efbf6457800b/skills)<br>Apache-2.0<br>[出处](https://github.com/graph-robots/open-robot-skills/blob/752dfbd96968d4d08379f8111765efbf6457800b/README.md) |
| [AlanLiangC/AL_Walker](https://github.com/AlanLiangC/AL_Walker) | <a id="repo-alanliangc-al-walker"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 以显式技能库进行城市导航，可对照不同评估中的规划器与传感器接口。 | [实现 · 2026-12-15](https://github.com/AlanLiangC/AL_Walker/blob/073870652047c32ec8c27db363a7b3b6baded8ea/README.md)<br>— |

<a id="skills"></a>

### 机器人技能演化

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [YolandaXZhu/ARISE-harness](https://github.com/YolandaXZhu/ARISE-harness) | <a id="repo-yolandaxzhu-arise-harness"></a>提及 HL<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | ARISE 根据仿真失败逐项修改任务程序。作者在发布帖中提到 HL，数据生成流程另见关联论文。 | [工具 · 2026-12-30](https://github.com/YolandaXZhu/ARISE-harness/tree/e339d7017951f79d4791a711f29cad19252d5ab1/programs)<br>MIT<br>[结果复算](EVIDENCE.md#zh) · [arXiv](https://arxiv.org/abs/2612.06252) · [X1](https://x.com/YolandaXZhu/status/2138079670637940921) · [X2](https://x.com/YolandaXZhu/status/2138079672307212475) |
| [graph-robots/agentic-self-learning](https://github.com/graph-robots/agentic-self-learning) | <a id="repo-graph-robots-agentic-self-learning"></a>未确认<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 未确认 | 在统一框架下改变策略编写智能体能获得的仿真反馈。 | [工具 · 2026-11-11](https://github.com/graph-robots/agentic-self-learning/tree/6987542273c3f2e6e360e5ff7e36ed67460860a2/examples)<br>Apache-2.0<br>[出处](https://github.com/graph-robots/agentic-self-learning/blob/6987542273c3f2e6e360e5ff7e36ed67460860a2/README.md) · [arXiv](https://arxiv.org/abs/2611.09030) |
| [ForthgoerGa/AgenDexGrasp](https://github.com/ForthgoerGa/AgenDexGrasp) | <a id="repo-forthgoerga-agendexgrasp"></a>未确认<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 智能体借助仿真改写灵巧抓取策略。需分别查看本体几何和实机试验。 | [实现 · 2026-12-29](https://github.com/ForthgoerGa/AgenDexGrasp/tree/d0ca3214d900e2d0169bf88c6ff218debdd81a1c/experiments)<br>MIT<br>[出处](https://github.com/ForthgoerGa/AgenDexGrasp/blob/d0ca3214d900e2d0169bf88c6ff218debdd81a1c/README.md) · [arXiv](https://arxiv.org/abs/2612.37328) |
| [smith-nathanh/fold-by-code](https://github.com/smith-nathanh/fold-by-code) | <a id="repo-smith-nathanh-fold-by-code"></a>未确认<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 未确认 | 两台仿真 SO-101 折叠衣物，练习和留出服装清单分开。 | [实现 · 2026-12-23](https://github.com/smith-nathanh/fold-by-code/tree/fac7c57c282522eb6af519c4c17ad545e0dc7f7a/experiments)<br>—<br>[出处](https://github.com/smith-nathanh/fold-by-code/blob/fac7c57c282522eb6af519c4c17ad545e0dc7f7a/README.md) |
| [FVL-Repo/TouchMem](https://github.com/FVL-Repo/TouchMem) | <a id="repo-fvl-repo-touchmem"></a>未确认<br>技能或流程<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 研究具身编程智能体如何使用触觉记忆。 | [工具 · 2026-12-08](https://github.com/FVL-Repo/TouchMem/tree/51b7f9407dabde0ca3384a9959b197b347e32c1d/TouchMem)<br>MIT<br>[出处](https://github.com/FVL-Repo/TouchMem/blob/51b7f9407dabde0ca3384a9959b197b347e32c1d/README.md) · [arXiv](https://arxiv.org/abs/2612.01109) |
| [ehehee/push-alphabet](https://github.com/ehehee/push-alphabet) | <a id="repo-ehehee-push-alphabet"></a>未确认<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 未确认 | 由编程智能体调整模型预测控制器，驱动两台仿真 UR5e 推动字母。 | [实现 · 2026-12-24](https://github.com/ehehee/push-alphabet/tree/1a807faed517dec58a3d09b6308d8002dcadc18e/agent)<br>Apache-2.0<br>[出处](https://github.com/ehehee/push-alphabet/blob/1a807faed517dec58a3d09b6308d8002dcadc18e/agent/iterations.md) |
| [amar3012005/g1-harness](https://github.com/amar3012005/g1-harness) | <a id="repo-amar3012005-g1-harness"></a>未确认<br>技能或流程<br>智能体改写 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 使用神经网络 | G1 技能改写依赖冻结的平衡控制器，作者说明全新环境的安装流程仍有缺项。 | [工具 · 2026-12-29](https://github.com/amar3012005/g1-harness/blob/9a35e4122ed735a7bf2bebd264e7b547cc65ae57/README.md)<br>— |
| [my-rice/acta-agentic-control](https://github.com/my-rice/acta-agentic-control) | <a id="repo-my-rice-acta-agentic-control"></a>未确认<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 路径有别 | 编程智能体按数值或自然语言反馈调整控制器，部分任务会调节学习组件。 | [工具 · 2026-12-11](https://github.com/my-rice/acta-agentic-control/blob/7ff1281db9d8d8044e7b10451973fb125361d368/README.md)<br>— |
| [ArtificialZeng/ReLink](https://github.com/ArtificialZeng/ReLink) | <a id="repo-artificialzeng-relink"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 通过人为共享的变换，测试已有技能在指令接口改变后能否恢复。 | [实现 · 2026-12-30](https://github.com/ArtificialZeng/ReLink/blob/d1bbbd1c8e7162c148730079d0ad6bd2b81f7b6a/relink.py)<br>MIT<br>[出处](https://github.com/ArtificialZeng/ReLink/blob/d1bbbd1c8e7162c148730079d0ad6bd2b81f7b6a/README.md) |

<a id="real2sim"></a>

### Real2Sim2Real 与仿真工具

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit) | <a id="repo-berkeleyautomation-berkeley-agentic-robotics-toolkit"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 串联真实场景转仿真、技能库、代码生成和自改进，各子项目独立维护。 | [工具 · 2026-12-18](https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit/blob/a8d434c8220ceebb30aa3f6b8a9f48f9b9105f31/README.md)<br>—<br>[X1](https://x.com/YolandaXZhu/status/2138079676275044521) |
| [DongzheZheng/world-models-as-unit-tests](https://github.com/DongzheZheng/world-models-as-unit-tests) | <a id="repo-dongzhezheng-world-models-as-unit-tests"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 作者报告留出<br>执行 · 未确认 | 从观测日志拟合小型可执行世界模型，先检查拟议的机器人程序。 | [工具 · 2026-11-21](https://github.com/DongzheZheng/world-models-as-unit-tests/tree/acb3f82fa0ef709ce12d1f6af0b00a30534b7443/harness)<br>MIT<br>[出处](https://github.com/DongzheZheng/world-models-as-unit-tests/blob/acb3f82fa0ef709ce12d1f6af0b00a30534b7443/README.md) |
| [robosimstudio/robosimstudio](https://github.com/robosimstudio/robosimstudio) | <a id="repo-robosimstudio-robosimstudio"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 为智能体自学习和推字母实验提供仿真与重建工具。 | [工具 · 2026-12-08](https://github.com/robosimstudio/robosimstudio/blob/c418751a39d524c67cb117af9ba20bb1f27c5efb/README.md)<br>Apache-2.0 |
| [ArtificialZeng/PenRehearsal](https://github.com/ArtificialZeng/PenRehearsal) | <a id="repo-artificialzeng-penrehearsal"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 在场景模型中预演接笔时机。规划器和场景文件的大小应单独计算。 | [实现 · 2026-12-30](https://github.com/ArtificialZeng/PenRehearsal/blob/6616530a650d6fbe1a734e5c7d988b2031fe4b55/rehearse.py)<br>MIT<br>[出处](https://github.com/ArtificialZeng/PenRehearsal/blob/6616530a650d6fbe1a734e5c7d988b2031fe4b55/README.md) |
| [mengchongxi/co-retargeting](https://github.com/mengchongxi/co-retargeting) | <a id="repo-mengchongxi-co-retargeting"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 跨形态本体和运动重定向项目页，部分场景使用仿真约束连接。 | [报告 · 2026-12-17](https://github.com/mengchongxi/co-retargeting/blob/f66ea98aa9f189ee3f8da3b7643fae931dc78284/index.html)<br>—<br>[出处](https://github.com/mengchongxi/co-retargeting/blob/f66ea98aa9f189ee3f8da3b7643fae931dc78284/README.md) · [arXiv](https://arxiv.org/abs/2612.08684) · [X1](https://x.com/chongximeng/status/2137793887901225202) |
| [RUA-RSI/RUA-RSI](https://github.com/RUA-RSI/RUA-RSI) | <a id="repo-rua-rsi-rua-rsi"></a>未确认<br>技能或流程<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 使用神经网络 | RUA-RSI 在重建场景中预演，保留技能和 Markdown 操作指南，交给另一智能体在真机上使用。需核对接触仿真偏差。 | [实现 · 2026-12-23](https://github.com/RUA-RSI/RUA-RSI/blob/07e5c33ca566e1078cfd23cf9a808532e1c3799f/rua_rsi/meta/evolve.py)<br>MIT<br>[出处](https://github.com/RUA-RSI/RUA-RSI/blob/07e5c33ca566e1078cfd23cf9a808532e1c3799f/rua_rsi/meta/evolve.py#L1-L8) · [arXiv](https://arxiv.org/abs/2612.43061) |

<a id="hardware"></a>

### 真机实验与硬件记录

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [NVlabs/ENPIRE](https://github.com/NVlabs/ENPIRE) | <a id="repo-nvlabs-enpire"></a>局部采用 HL<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 路径有别 | ENPIRE 论文第 3.1 节明确采用 HL 改写 Python 技能，第 3.2 节训练神经策略。需分支核对结果与执行依赖。 | [工具 · 2026-09-09](https://github.com/NVlabs/ENPIRE/tree/99ee90acf65b5b18957c8382ad580db999528be3/enpire)<br>Apache-2.0<br>[出处](https://github.com/NVlabs/ENPIRE/blob/99ee90acf65b5b18957c8382ad580db999528be3/README.md#L11-L20) · [arXiv](https://arxiv.org/abs/2606.19980) |
| [yusenthebot/GraspByCode](https://github.com/yusenthebot/GraspByCode) | <a id="repo-yusenthebot-graspbycode"></a>局部采用 HL<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 含拟合组件 | AgileX NERO 腕部 RGB-D 抓取。开发阶段的规则修改与执行时的 LinUCB 更新对象不同，缺少试验到补丁的完整记录。 | [实现 · 2026-12-30](https://github.com/yusenthebot/GraspByCode/blob/ebdc0f6c91a42e4d35952a57df42e5c37912d294/docs/heuristic-learning.md)<br>—<br>[出处](https://github.com/yusenthebot/GraspByCode/blob/ebdc0f6c91a42e4d35952a57df42e5c37912d294/docs/heuristic-learning.md#L3) · [X1](https://x.com/YusenTheBot/status/2125513194894750028) |
| [ZhongYeah1/aloha-fold-and-box](https://github.com/ZhongYeah1/aloha-fold-and-box) | <a id="repo-zhongyeah1-aloha-fold-and-box"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 真实 ALOHA 折衣装盒，复用人类动作并做调整，部分尺寸和偏置针对固定工作台。 | [实现 · 2026-12-30](https://github.com/ZhongYeah1/aloha-fold-and-box/blob/23acdc1c4120ae7efa89e793f930191218867ad8/policy.py)<br>—<br>[出处](https://github.com/ZhongYeah1/aloha-fold-and-box/blob/23acdc1c4120ae7efa89e793f930191218867ad8/README.md) |
| [hzyjerry/robotics-at-home-2x2](https://github.com/hzyjerry/robotics-at-home-2x2) | <a id="repo-hzyjerry-robotics-at-home-2x2"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 真机讨论中提及的家庭机器人文章讨论区，该仓库没有控制器。 | [报告 · 2026-12-28](https://github.com/hzyjerry/robotics-at-home-2x2/blob/991c68b00a32a82e5504d57025962514a7d5115c/README.md)<br>—<br>[X1](https://x.com/_herobotics_/status/2138000799385137497) |
| [XuyangZz/xuyangZz.github.io](https://github.com/XuyangZz/xuyangZz.github.io) | <a id="repo-xuyangzz-xuyangzz-github-io"></a>以 HL 命名<br>程序与学习<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 含拟合组件 | SO-101 报告明确讨论 HL 从仿真到真机的迁移。作者也披露了手腕图像分类器的拟合和真机调参。 | [报告 · 2026-12-30](https://github.com/XuyangZz/xuyangZz.github.io/blob/10e0d7823ec680666616a00d71391c1ff4ccc266/essays/so101-sim-to-real.md)<br>—<br>[出处](https://github.com/XuyangZz/xuyangZz.github.io/blob/10e0d7823ec680666616a00d71391c1ff4ccc266/essays/so101-sim-to-real.md#L2) · [X1](https://x.com/sharpricha65871/status/2137955092813005272) · [X2](https://x.com/sharpricha65871/status/2137955659266261056) · [X3](https://x.com/sharpricha65871/status/2137955909754331355) · [X4](https://x.com/sharpricha65871/status/2138000745651904853) · [X5](https://x.com/sharpricha65871/status/2138002080921161980) · [X6](https://x.com/sharpricha65871/status/2138196092932284611) · [X7](https://x.com/sharpricha65871/status/2138196527969607954) · [X8](https://x.com/sharpricha65871/status/2138202965991473604) |
| [shimamooo/ENPIRE-so101](https://github.com/shimamooo/ENPIRE-so101) | <a id="repo-shimamooo-enpire-so101"></a>提及 HL<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | ENPIRE 的 SO-101 适配版。上游说明提到 HL，仅凭硬件配置文档无法确认该适配版独立运行过优化。 | [工具 · 2026-09-30](https://github.com/shimamooo/ENPIRE-so101/blob/c6983d0a037abca1354cc8ec0bf6ea75e7dd7886/enpire/env/docs/SO101_SETUP.md)<br>Apache-2.0<br>[出处](https://github.com/shimamooo/ENPIRE-so101/blob/c6983d0a037abca1354cc8ec0bf6ea75e7dd7886/README.md#L19) |
| [MineSunshineone/elf3-heuristic-learning](https://github.com/MineSunshineone/elf3-heuristic-learning) | <a id="repo-minesunshineone-elf3-heuristic-learning"></a>以 HL 命名<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 根据 IMU 和关节读数控制 ELF3 行走，实机视频中有人扶持。 | [实现 · 2026-12-30](https://github.com/MineSunshineone/elf3-heuristic-learning/tree/faccdd84fc9f02d219c40d15a6d1533c262bc2fa/policy)<br>—<br>[出处](https://github.com/MineSunshineone/elf3-heuristic-learning/blob/faccdd84fc9f02d219c40d15a6d1533c262bc2fa/README.md#L1) |
| [Huy-Quang-Dao/codeTrack](https://github.com/Huy-Quang-Dao/codeTrack) | <a id="repo-huy-quang-dao-codetrack"></a>提及 HL<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 路径有别 | 在仿真中迭代 G1 动作跟踪反馈律，实机演示的起止站立由另一套学习策略处理。 | [实现 · 2026-12-30](https://github.com/Huy-Quang-Dao/codeTrack/blob/d8d49ca71bb942029c98166ef3deeb31d15816c5/docs/balance_readable.cpp)<br>—<br>[出处](https://github.com/Huy-Quang-Dao/codeTrack/blob/d8d49ca71bb942029c98166ef3deeb31d15816c5/README.md#L92) |

<a id="manipulation"></a>

### 双臂操作与五任务挑战

这里的 JEPA 常指桌面上的四个字母。[对照观测权限与计分方式](CHALLENGE.md)。

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [brian-muen/2265](https://github.com/brian-muen/2265) | <a id="repo-brian-muen-2265"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 作者报告留出<br>执行 · 未确认 | MuJoCo 双 PiPER 从 RGB 判断任务。作者补测发现扩大初始物体转角后表现下降。 | [实现 · 2026-12-30](https://github.com/brian-muen/2265/blob/b1e4271737ced929d0bee74a064f362596ab4372/main.py)<br>—<br>[结果复算](EVIDENCE.md#zh) · [出处](https://github.com/brian-muen/2265/blob/b1e4271737ced929d0bee74a064f362596ab4372/benchmark/README.md#L33-L45) · [X1](https://x.com/brianmuen/status/2137909978983747622) · [X2](https://x.com/brianmuen/status/2137909981793927238) · [X3](https://x.com/brianmuen/status/2137909983962341675) · [X4](https://x.com/brianmuen/status/2138197753528254863) |
| [HaochenZhao/myjepa](https://github.com/HaochenZhao/myjepa) | <a id="repo-haochenzhao-myjepa"></a>未确认<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 五个带颜色标记的 RGB 任务。字节统计不含共享逆运动学与渲染。 | [实现 · 2026-12-29](https://github.com/HaochenZhao/myjepa/blob/e95d4ab2b841a7b1eec80c48d42be0c1657407fc/rgb/policy.py)<br>—<br>[出处](https://github.com/HaochenZhao/myjepa/blob/e95d4ab2b841a7b1eec80c48d42be0c1657407fc/README.md) · [X1](https://x.com/zhao_vector/status/2137904726234841173) |
| [ziangit/5kb-robot](https://github.com/ziangit/5kb-robot) | <a id="repo-ziangit-5kb-robot"></a>提及 HL<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 五个任务共用一台移动相机，代码大小同时计入观测与动作逻辑。 | [实现 · 2026-12-29](https://github.com/ziangit/5kb-robot/blob/399c40902f9535fe8506730e3f0efdbcb32bf3bb/targets/brain.py)<br>—<br>[出处](https://github.com/ziangit/5kb-robot/blob/399c40902f9535fe8506730e3f0efdbcb32bf3bb/README.md#L103) · [X1](https://x.com/lonietzzz/status/2137836300619370619) · [X2](https://x.com/lonietzzz/status/2137836419649585368) |
| [CoreSheep/trinkle](https://github.com/CoreSheep/trinkle) | <a id="repo-coresheep-trinkle"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | Trinkle 曾用名 Lenat、code-to-jepa-without-nn。核对版本含六项机器人仿真和一项 Atari，字母纠偏会再次检测移动。 | [实现 · 2026-12-30](https://github.com/CoreSheep/trinkle/blob/e6274b329c6c2e7073f85ddfd0fd0b80de98ec02/REPRODUCE.md)<br>MIT<br>[出处](https://github.com/CoreSheep/trinkle/blob/e6274b329c6c2e7073f85ddfd0fd0b80de98ec02/README.md#L1-L5) · [X1](https://x.com/jiufeng0924/status/2137948968050975193) · [X2](https://x.com/jiufeng0924/status/2137950119354134598) · [X3](https://x.com/jiufeng0924/status/2137950245132615684) · [X4](https://x.com/jiufeng0924/status/2137950356445556751) |
| [gaoypeng/gaoypeng.github.io](https://github.com/gaoypeng/gaoypeng.github.io) | <a id="repo-gaoypeng-gaoypeng-github-io"></a>提及 HL<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 作者个人站点的子目录提供策略、评估脚本及同色物体测试。 | [实现 · 2026-12-29](https://github.com/gaoypeng/gaoypeng.github.io/blob/4ee6d1f71594b4ecb7c70d24855195ea0638d203/code-solve-jepa/policy.py)<br>—<br>[出处](https://github.com/gaoypeng/gaoypeng.github.io/blob/4ee6d1f71594b4ecb7c70d24855195ea0638d203/code-solve-jepa/README.md#L88) · [X1](https://x.com/GaoYipeng/status/2137851072702255502) · [X2](https://x.com/GaoYipeng/status/2137851074891616600) |
| [copula-lab/intact-zero-hl](https://github.com/copula-lab/intact-zero-hl) | <a id="repo-copula-lab-intact-zero-hl"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 五项接触式 MuJoCo 任务。主策略读取物体位姿和关节状态，另有 RGB 实验。 | [实现 · 2026-12-30](https://github.com/copula-lab/intact-zero-hl/blob/220c9d79ebeed0d71e7586128f36a83a58465a45/sim/policy.py)<br>—<br>[出处](https://github.com/copula-lab/intact-zero-hl/blob/220c9d79ebeed0d71e7586128f36a83a58465a45/README.md#L7) · [X1](https://x.com/JiarenCai/status/2137975218140479567) |
| [LinghaoChan/code2jepa](https://github.com/LinghaoChan/code2jepa) | <a id="repo-linghaochan-code2jepa"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 挑战帖关联的单文件 Python 提交。该版本没有配套场景或评估器。 | [实现 · 2026-12-29](https://github.com/LinghaoChan/code2jepa/blob/fafabb14dea6f3e115ccf520ff78235f52577b4a/code2jepa.py)<br>—<br>[X1](https://x.com/Evan_THU/status/2137812814526099468) |
| [HHFBM/jepa-hl](https://github.com/HHFBM/jepa-hl) | <a id="repo-hhfbm-jepa-hl"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 用相同初始条件比较两版策略，通过颜色归一化和重试逻辑应对相机增益变化。 | [实现 · 2026-12-29](https://github.com/HHFBM/jepa-hl/blob/090defc19af493f9e28f71e0b68d6b7ea2cd863d/policy_readable.py)<br>—<br>[配对复算](EVIDENCE.md#zh) · [出处](https://github.com/HHFBM/jepa-hl/blob/090defc19af493f9e28f71e0b68d6b7ea2cd863d/README.md#L18-L31) |
| [ZhiyaoWen999/intact-zero-5kb](https://github.com/ZhiyaoWen999/intact-zero-5kb) | <a id="repo-zhiyaowen999-intact-zero-5kb"></a>未确认<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 分析双臂分工和撤回动作。前四项各用一次观测，扰动恢复按预定时刻再拍照。 | [实现 · 2026-12-29](https://github.com/ZhiyaoWen999/intact-zero-5kb/blob/0df5431e7e44b763e40d9a66d12c296a73e6da48/ARMS.md)<br>—<br>[出处](https://github.com/ZhiyaoWen999/intact-zero-5kb/blob/0df5431e7e44b763e40d9a66d12c296a73e6da48/README.md) · [X1](https://x.com/WWWWzy3/status/2137816504498590143) · [X2](https://x.com/WWWWzy3/status/2137923732312338530) · [X3](https://x.com/WWWWzy3/status/2138188138774458509) |
| [LIHUA919/piper-heuristics](https://github.com/LIHUA919/piper-heuristics) | <a id="repo-lihua919-piper-heuristics"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 双 PiPER 直接读仿真状态。物体被推走后，评估器撤销之前的抓取得分。 | [实现 · 2026-12-30](https://github.com/LIHUA919/piper-heuristics/blob/ef6c4ae88a89514ee3686ba79dee8634691d3392/sim/policy.py)<br>MIT<br>[结果复算](EVIDENCE.md#zh) · [出处](https://github.com/LIHUA919/piper-heuristics/blob/ef6c4ae88a89514ee3686ba79dee8634691d3392/README.md#L58) |
| [hrm-666/heuristic-piper](https://github.com/hrm-666/heuristic-piper) | <a id="repo-hrm-666-heuristic-piper"></a>以 HL 命名<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 双 PiPER 在 Isaac Sim 中使用 RGB-D 和关节反馈，仿真器与代码预算均有别于多数实现。 | [实现 · 2026-12-29](https://github.com/hrm-666/heuristic-piper/blob/caa3709d4880ed2083079cb6f7c870692df674a1/policy.py)<br>—<br>[出处](https://github.com/hrm-666/heuristic-piper/blob/caa3709d4880ed2083079cb6f7c870692df674a1/README.md#L1) |
| [PzMNo1/solved-jepa-4plus1-hl](https://github.com/PzMNo1/solved-jepa-4plus1-hl) | <a id="repo-pzmno1-solved-jepa-4plus1-hl"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 沿用 Copula 的任务重建与接触判定，策略可读取物体状态和目标。 | [实现 · 2026-12-30](https://github.com/PzMNo1/solved-jepa-4plus1-hl/blob/5a00756bd0161f524bd21f2a29b2ae99c5649360/RESULTS.md)<br>—<br>[出处](https://github.com/PzMNo1/solved-jepa-4plus1-hl/blob/5a00756bd0161f524bd21f2a29b2ae99c5649360/README.md#L1) |
| [jiayaoqijia/jepa-rgb](https://github.com/jiayaoqijia/jepa-rgb) | <a id="repo-jiayaoqijia-jepa-rgb"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 用 RGB 复查被碰走的字母。协议解释了相机标定和两种源码计量方式。 | [实现 · 2026-12-30](https://github.com/jiayaoqijia/jepa-rgb/blob/4133fbb22bf748aa8a85bb4fb6faa271e5bf0c44/controller.py)<br>MIT<br>[出处](https://github.com/jiayaoqijia/jepa-rgb/blob/4133fbb22bf748aa8a85bb4fb6faa271e5bf0c44/README.md) |
| [KenWuqianghao/jepa-letters](https://github.com/KenWuqianghao/jepa-letters) | <a id="repo-kenwuqianghao-jepa-letters"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 在漏抓、掉落下排列字母。使用头部相机和上一条指令，与对照模型的输入不同。 | [实现 · 2026-12-30](https://github.com/KenWuqianghao/jepa-letters/blob/6cfcd3618db84fabcf90656a986b2e806506cc4f/readable.py)<br>MIT<br>[出处](https://github.com/KenWuqianghao/jepa-letters/blob/6cfcd3618db84fabcf90656a986b2e806506cc4f/README.md) |
| [DrErwin/heuristic-jepa-3d](https://github.com/DrErwin/heuristic-jepa-3d) | <a id="repo-drerwin-heuristic-jepa-3d"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 对比彩色字母策略与更大的视觉原型方案，另测未见单词和字体。 | [实现 · 2026-12-30](https://github.com/DrErwin/heuristic-jepa-3d/tree/853ad169aab6ade81a75749ee9ff09e9aecff7a8/mj_demo)<br>MIT<br>[出处](https://github.com/DrErwin/heuristic-jepa-3d/blob/853ad169aab6ade81a75749ee9ff09e9aecff7a8/README.md#L3) |
| [YasinOlin/five-demos-mujoco](https://github.com/YasinOlin/five-demos-mujoco) | <a id="repo-yasinolin-five-demos-mujoco"></a>未确认<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 未确认 | 自建场景用笛卡尔夹具，对比带噪位姿、RGB-D 标记与更强传感器偏差。 | [实现 · 2026-12-29](https://github.com/YasinOlin/five-demos-mujoco/blob/443f7e3352bf3539ed4e2a0c7ee99a70fee92655/policy.py)<br>MIT<br>[出处](https://github.com/YasinOlin/five-demos-mujoco/blob/443f7e3352bf3539ed4e2a0c7ee99a70fee92655/README.md) |
| [yokipan77-gif/heuristic-learning-practice](https://github.com/yokipan77-gif/heuristic-learning-practice) | <a id="repo-yokipan77-gif-heuristic-learning-practice"></a>以 HL 命名<br>未确认<br>证据不全 | 过程 · 仅核到实现<br>测试 · 作者报告留出<br>执行 · 未确认 | 分开提供五段策略，涵盖魔方求解和视觉引导操作。主要材料是控制器源码。 | [实现 · 2026-12-29](https://github.com/yokipan77-gif/heuristic-learning-practice/tree/3be9daad88860f23cbe2cc01988bafdc5882e1ae/slices)<br>MIT<br>[出处](https://github.com/yokipan77-gif/heuristic-learning-practice/blob/3be9daad88860f23cbe2cc01988bafdc5882e1ae/README.md#L1) |
| [allen-yi-95/code-solve-jepa](https://github.com/allen-yi-95/code-solve-jepa) | <a id="repo-allen-yi-95-code-solve-jepa"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 开发或复用<br>执行 · 未确认 | RGB 加编码器。五个挑选的开发案例展示轨迹，不能据此估计未见场景成功率。 | [实现 · 2026-12-30](https://github.com/allen-yi-95/code-solve-jepa/tree/7dd10adba8be65619b4b8ea1572ec8b7e526697e/policies)<br>—<br>[出处](https://github.com/allen-yi-95/code-solve-jepa/blob/7dd10adba8be65619b4b8ea1572ec8b7e526697e/README.md) |
| [zirui/evocode](https://github.com/zirui/evocode) | <a id="repo-zirui-evocode"></a>简介称 HL<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 按开发集反馈修改程序，包含双帧字母摆放及独立的数字生成任务。 | [实现 · 2026-12-30](https://github.com/zirui/evocode/tree/40d7a94ca043237208373d194be26032eb807c36/solve_jepa)<br>MIT<br>[出处](https://github.com/zirui/evocode/blob/40d7a94ca043237208373d194be26032eb807c36/solve_jepa/README.md) |
| [yuefengw/airpods-499b](https://github.com/yuefengw/airpods-499b) | <a id="repo-yuefengw-airpods-499b"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | MuJoCo 双耳机入盒，初始位姿带噪，后续用位置反馈判断插入是否受阻。 | [实现 · 2026-12-30](https://github.com/yuefengw/airpods-499b/blob/525fd4095e6bbc0e6113a6e412b72bb547ff8050/docklab/characters/policy499.py)<br>—<br>[出处](https://github.com/yuefengw/airpods-499b/blob/525fd4095e6bbc0e6113a6e412b72bb547ff8050/README.md) |

<a id="control"></a>

### 灵巧手、步态与运动控制

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [study-overflow/Robotics-Final-HeuristicAirhockey](https://github.com/study-overflow/Robotics-Final-HeuristicAirhockey) | <a id="repo-study-overflow-robotics-final-heuristicairhockey"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 编码智能体迭代三自由度平面机械臂的气垫球进攻策略。 | [实现 · 2026-07-02](https://github.com/study-overflow/Robotics-Final-HeuristicAirhockey/tree/2bd51cd08927dbf120f606d974861609e8b5ed28/hl_benchmark)<br>—<br>[出处](https://github.com/study-overflow/Robotics-Final-HeuristicAirhockey/blob/2bd51cd08927dbf120f606d974861609e8b5ed28/README.md#L1) |
| [meiotoufa/tiny-return](https://github.com/meiotoufa/tiny-return) | <a id="repo-meiotoufa-tiny-return"></a>未确认<br>未确认<br>证据不全 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 用真实比赛记录拟合小型预测器，回球结果来自仿真和独立规划器。 | [实现 · 2026-12-29](https://github.com/meiotoufa/tiny-return/blob/bdf2c6ae5a9c967c038fdf976fdf765585b37f12/project/active.cpp)<br>—<br>[出处](https://github.com/meiotoufa/tiny-return/blob/bdf2c6ae5a9c967c038fdf976fdf765585b37f12/README.md) · [X1](https://x.com/meiotoufa/status/2137896805451100438) · [X2](https://x.com/meiotoufa/status/2137896810425532590) · [X3](https://x.com/meiotoufa/status/2137907390301503522) |
| [ImDipsy/heuristic-hands](https://github.com/ImDipsy/heuristic-hands) | <a id="repo-imdipsy-heuristic-hands"></a>未确认<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 未确认 | Wuji Hand 盘球与翻骰子，在相同初始条件下比较定时动作与小指双关节反馈。 | [实现 · 2026-12-29](https://github.com/ImDipsy/heuristic-hands/blob/45ec5ddd429d387a174d81a9b6acdc2f13886058/baoding/pinky.py)<br>MIT<br>[配对复算](EVIDENCE.md#zh) · [出处](https://github.com/ImDipsy/heuristic-hands/blob/45ec5ddd429d387a174d81a9b6acdc2f13886058/README.md) · [X1](https://x.com/DipsyXavier/status/2137858501645148417) · [X2](https://x.com/DipsyXavier/status/2137859232645157054) · [X3](https://x.com/DipsyXavier/status/2137865892407246914) |
| [DavidLXu/revo3-heuristic-learning](https://github.com/DavidLXu/revo3-heuristic-learning) | <a id="repo-davidlxu-revo3-heuristic-learning"></a>以 HL 命名<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 仿真 Revo3 灵巧手按时间驱动球体转动，短表达式内含逐关节参数。 | [实现 · 2026-12-27](https://github.com/DavidLXu/revo3-heuristic-learning/blob/02a6f6889383f280f6ab8ff1b3fbbaef496f2983/minimal.py)<br>—<br>[出处](https://github.com/DavidLXu/revo3-heuristic-learning/blob/02a6f6889383f280f6ab8ff1b3fbbaef496f2983/README.md#L1) · [X1](https://x.com/davidxulixin/status/2137312305897746728) · [X2](https://x.com/davidxulixin/status/2137320362614620582) · [X3](https://x.com/CmlCodes/status/2137641353094082644) |
| [DavidLXu/g1-heuristic-learning](https://github.com/DavidLXu/g1-heuristic-learning) | <a id="repo-davidlxu-g1-heuristic-learning"></a>以 HL 命名<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | MuJoCo 中的 G1 行走控制，用状态反馈改变速度和方向。 | [实现 · 2026-12-29](https://github.com/DavidLXu/g1-heuristic-learning/blob/5f46cce8d5ef7f24faa5c3469204b6073acebc75/minimal.py)<br>—<br>[出处](https://github.com/DavidLXu/g1-heuristic-learning/blob/5f46cce8d5ef7f24faa5c3469204b6073acebc75/README.md#L1) · [X1](https://x.com/davidxulixin/status/2138002034632856012) · [X2](https://x.com/davidxulixin/status/2138003846274392297) |
| [abenoharukas/dex-piano](https://github.com/abenoharukas/dex-piano) | <a id="repo-abenoharukas-dex-piano"></a>以 HL 命名<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 为仿真 Dex5-S 双手规划按键，用钢琴模型核对触键事件。 | [实现 · 2026-12-30](https://github.com/abenoharukas/dex-piano/blob/5370515f0420ea0436735ca8cb0e9087dcc5b2c7/src/pianist_policy.py)<br>—<br>[出处](https://github.com/abenoharukas/dex-piano/blob/5370515f0420ea0436735ca8cb0e9087dcc5b2c7/README.md#L1) |
| [skywalkertzh/agent-humanoid-retargeter](https://github.com/skywalkertzh/agent-humanoid-retargeter) | <a id="repo-skywalkertzh-agent-humanoid-retargeter"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 未确认 | 记录将 LAFAN1 动作映射到 G1 的求解器迭代，分开评估开发片段和未见步态。 | [实现 · 2026-12-28](https://github.com/skywalkertzh/agent-humanoid-retargeter/blob/44f03d466a5478e0723f292db66b74b86e46e9c8/history.jsonl)<br>MIT<br>[出处](https://github.com/skywalkertzh/agent-humanoid-retargeter/blob/44f03d466a5478e0723f292db66b74b86e46e9c8/README.md#L3) |
| [fxxie2/cbwbt_blog](https://github.com/fxxie2/cbwbt_blog) | <a id="repo-fxxie2-cbwbt-blog"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 结合接触规划与平衡规则完成智元 X2 仿真跟踪，同时提供部署接口。 | [实现 · 2026-12-30](https://github.com/fxxie2/cbwbt_blog/tree/c29d0765c2f0b531aa83bc6556a1b44fc08a675e/code)<br>MIT<br>[出处](https://github.com/fxxie2/cbwbt_blog/blob/c29d0765c2f0b531aa83bc6556a1b44fc08a675e/README.md#L7) |
| [ottoctrl/zero-nn-humanoid](https://github.com/ottoctrl/zero-nn-humanoid) | <a id="repo-ottoctrl-zero-nn-humanoid"></a>提及 HL<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | 作者注明受 HL 启发。可查看解析式 G1 行走与跌倒恢复控制器的执行依赖。 | [实现 · 2026-12-29](https://github.com/ottoctrl/zero-nn-humanoid/tree/86726ac1c7bb0800e167e36335677295d4e6c6f1/g1_hl)<br>MIT<br>[出处](https://github.com/ottoctrl/zero-nn-humanoid/blob/86726ac1c7bb0800e167e36335677295d4e6c6f1/README.md#L24) |
| [ljding94/backflip-hl](https://github.com/ljding94/backflip-hl) | <a id="repo-ljding94-backflip-hl"></a>仅见缩写<br>参数搜索<br>其他更新 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 未确认 | Hopper 后空翻修改了回合终止条件，对比时需固定该条件。 | [实现 · 2026-12-30](https://github.com/ljding94/backflip-hl/blob/246784b86fe5e134da53671ef436b5a848d010c1/policy.py)<br>MIT<br>[出处](https://github.com/ljding94/backflip-hl/blob/246784b86fe5e134da53671ef436b5a848d010c1/README.md#L11) |
| [fangchenantek/mujoco-highwire](https://github.com/fangchenantek/mujoco-highwire) | <a id="repo-fangchenantek-mujoco-highwire"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 受转笔策略启发的 MuJoCo 走钢丝平衡实验，支持外部扰动。 | [实现 · 2026-12-29](https://github.com/fangchenantek/mujoco-highwire/blob/6ac0ca4a13d5d1d24245ae3aa216207489a21fb7/README.md)<br>— |
| [ziangit/beating-driving-nns-with-1kb](https://github.com/ziangit/beating-driving-nns-with-1kb) | <a id="repo-ziangit-beating-driving-nns-with-1kb"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 未确认 | 在配对仿真场景中评估小型驾驶策略，控制器体积与仿真成本分开计算。 | [实现 · 2026-12-29](https://github.com/ziangit/beating-driving-nns-with-1kb/tree/10c87b66fed2b8c02708f4b889f26abbb7154330/policies)<br>—<br>[出处](https://github.com/ziangit/beating-driving-nns-with-1kb/blob/10c87b66fed2b8c02708f4b889f26abbb7154330/README.md#L21) |
| [Mozilla2004/Genesis-Robot-HL-Repro](https://github.com/Mozilla2004/Genesis-Robot-HL-Repro) | <a id="repo-mozilla2004-genesis-robot-hl-repro"></a>仅见缩写<br>程序搜索<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 在 MuJoCo HalfCheetah 中组合步态搜索、回归测试和残差模型预测控制。 | [实现 · 2026-05-10](https://github.com/Mozilla2004/Genesis-Robot-HL-Repro/tree/37f983993499dea08d8b6d458683351f28725151/policies)<br>—<br>[出处](https://github.com/Mozilla2004/Genesis-Robot-HL-Repro/blob/37f983993499dea08d8b6d458683351f28725151/README.md#L1) |

<a id="robot-lists"></a>

### 机器人研究清单

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [Tesla-SHT/awesome-solved-jepa](https://github.com/Tesla-SHT/awesome-solved-jepa) | <a id="repo-tesla-sht-awesome-solved-jepa"></a>专题清单<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 同时收录程序挑战和学习型世界模型，其中一部分与 HL 有关。 | [清单 · 2026-12-30](https://github.com/Tesla-SHT/awesome-solved-jepa/blob/42314ccd39d41d4e38589be3b194e6d0ef98680e/README.md)<br>— |
| [liuxjerry/awesome-frontier-models-as-robot-policies](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies) | <a id="repo-liuxjerry-awesome-frontier-models-as-robot-policies"></a>专题清单<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 综览前沿模型与机器人控制、学习策略的结合。 | [清单 · 2026-12-30](https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies/blob/de25c256199403cf9268df8322a32614b17187a5/README.md)<br>CC0-1.0 |
| [acensia/awesome-physical-harness](https://github.com/acensia/awesome-physical-harness) | <a id="repo-acensia-awesome-physical-harness"></a>专题清单<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 汇集机器人策略接口与智能体反馈机制，涵盖程序控制。 | [清单 · 2026-12-29](https://github.com/acensia/awesome-physical-harness/blob/b03de59129d9816fef54c7ef3acb2fca137018d5/README.md)<br>— |

[↑ 返回首页目录](../README.zh-CN.md#projects)

<a id="neural"></a>

## 06 · HL × 神经网络

[混合学习与学习型组件 (4)](#hybrid) · [奖励函数优化 (1)](#reward) · [权重空间编程 (3)](#weights)

<a id="hybrid"></a>

### 混合学习与学习型组件

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [YolandaXZhu/agentic-data-curation](https://github.com/YolandaXZhu/agentic-data-curation) | <a id="repo-yolandaxzhu-agentic-data-curation"></a>未确认<br>模型训练<br>其他更新 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 使用神经网络 | 特权程序生成示教，再用于训练神经策略。教师和学生需要分别评价。 | [实现 · 2026-12-30](https://github.com/YolandaXZhu/agentic-data-curation/tree/b913f50d7d274fef0d346772365e92791777933e/privileged_code)<br>MIT<br>[出处](https://github.com/YolandaXZhu/agentic-data-curation/blob/b913f50d7d274fef0d346772365e92791777933e/README.md) · [arXiv](https://arxiv.org/abs/2612.06252) · [X1](https://x.com/YolandaXZhu/status/2138079673976508763) |
| [gcgarychen25/can-you-kick-like-ronaldo](https://github.com/gcgarychen25/can-you-kick-like-ronaldo) | <a id="repo-gcgarychen25-can-you-kick-like-ronaldo"></a>未确认<br>程序与学习<br>未确认 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 使用神经网络 | 视觉编程智能体结合预训练动作跟踪器完成人形机器人踢球。 | [实现 · 2026-12-10](https://github.com/gcgarychen25/can-you-kick-like-ronaldo/tree/6ae5139169c292500522c6811bf0f1d020ce2a6a/controller_suite)<br>MIT<br>[出处](https://github.com/gcgarychen25/can-you-kick-like-ronaldo/blob/6ae5139169c292500522c6811bf0f1d020ce2a6a/README.md) |
| [Mininglamp-AI/polyphony-arc-3](https://github.com/Mininglamp-AI/polyphony-arc-3) | <a id="repo-mininglamp-ai-polyphony-arc-3"></a>局部采用 HL<br>技能或流程<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 使用神经网络 | 用语言模型、工具和检查器构建 ARC-AGI-3 启发式系统，运行中仍调用模型。 | [实现 · 2026-07-06](https://github.com/Mininglamp-AI/polyphony-arc-3/tree/9bb384c25d1bc95501cb08a124af7871c9ea24eb/arc_hs)<br>—<br>[出处](https://github.com/Mininglamp-AI/polyphony-arc-3/blob/9bb384c25d1bc95501cb08a124af7871c9ea24eb/README.md#L13) |
| [byin-cwi/pico-tts-687](https://github.com/byin-cwi/pico-tts-687) | <a id="repo-byin-cwi-pico-tts-687"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 使用神经网络 | 受字节限制的语音合成器，含神经网络成分，作为边界案例。 | [实现 · 2026-12-30](https://github.com/byin-cwi/pico-tts-687/blob/6ae04aa3c80071ff9d475224eba3aeb18e3466c1/README.md)<br>MIT |

<a id="reward"></a>

### 奖励函数优化

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [eureka-research/Eureka](https://github.com/eureka-research/Eureka) | <a id="repo-eureka-research-eureka"></a>前置工作<br>奖励代码<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 使用神经网络 | Eureka 用强化学习训练反馈修改奖励代码，由训练出的策略执行。2023 年的论文早于 HL 原文。 | [实现 · 2024-05-03](https://github.com/eureka-research/Eureka/blob/9eee42808b52d8abc14845d1547bfde886403ccc/eureka/eureka.py)<br>MIT<br>[出处](https://github.com/eureka-research/Eureka/blob/9eee42808b52d8abc14845d1547bfde886403ccc/eureka/eureka.py#L202-L232) · [arXiv](https://arxiv.org/abs/2310.12931) |

<a id="weights"></a>

### 权重空间编程

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [shanec7825/project-shijing](https://github.com/shanec7825/project-shijing) | <a id="repo-shanec7825-project-shijing"></a>局部采用 HL<br>程序与学习<br>其他更新 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 使用神经网络 | B6 用语料统计与量化投影构造诗歌 Transformer。需要区分手工构造权重和智能体改写权重。 | [实现 · 2026-12-29](https://github.com/shanec7825/project-shijing/tree/f8e9359a25c65f74d3593e1a358dae96133bd3b9/B)<br>MIT<br>[出处](https://github.com/shanec7825/project-shijing/blob/f8e9359a25c65f74d3593e1a358dae96133bd3b9/README.md#L47) |
| [UM-ARM-Lab/wisp](https://github.com/UM-ARM-Lab/wisp) | <a id="repo-um-arm-lab-wisp"></a>未确认<br>直接写权重<br>其他更新 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 使用神经网络 | WISP 根据试验反馈修改神经操作策略的权重。该仓库托管论文与项目页。 | [报告 · 2026-12-22](https://github.com/UM-ARM-Lab/wisp/blob/38f41a41ceb64e39065d046a84656897971acccd/index.html)<br>—<br>[arXiv](https://arxiv.org/abs/2612.29333) · [X1](https://x.com/ZiqianWang55/status/2137930812150743469) |
| [RikiyaT/lm_understand-logs](https://github.com/RikiyaT/lm_understand-logs) | <a id="repo-rikiyat-lm-understand-logs"></a>未确认<br>直接写权重<br>其他更新 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 使用神经网络 | Sparks of Weight Space Programming 公开读取、构建和修改神经网络的实验记录。可对照实验 4 的单次改写与实验 8 的多轮设置。 | [报告 · 2026-10-29](https://github.com/RikiyaT/lm_understand-logs/blob/4d09ba6d6a7e891dd8063974dfe81b3d78e3494f/README.md)<br>— |

[↑ 返回首页目录](../README.zh-CN.md#projects)

<a id="community"></a>

## 07 · 社区实验与演示

[视觉与图形学 (10)](#vision) · [语言、音频与文档 (5)](#language) · [游戏与挑战 (5)](#games) · [科学与工程 (1)](#other) · [短程序与移植 (36)](#compact) · [数字分类的跨任务衍生 (12)](#extensions) · [预告或待发布工作 (5)](#plans)

<a id="vision"></a>

### 视觉与图形学

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [dangxingyu/few-shot-imagenet](https://github.com/dangxingyu/few-shot-imagenet) | <a id="repo-dangxingyu-few-shot-imagenet"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 考察小样本条件，重新拟合早期图像特征并与学习基线对照。 | [实现 · 2026-12-27](https://github.com/dangxingyu/few-shot-imagenet/blob/9c879525f0146afd19c1cf263f4acdb5583cca40/handwritten.py)<br>MIT<br>[出处](https://github.com/dangxingyu/few-shot-imagenet/blob/9c879525f0146afd19c1cf263f4acdb5583cca40/README.md) |
| [ChannelMinusOne/cat-or-elephant](https://github.com/ChannelMinusOne/cat-or-elephant) | <a id="repo-channelminusone-cat-or-elephant"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 通过交互分类示例观察影响决策的视觉线索。 | [实现 · 2026-12-26](https://github.com/ChannelMinusOne/cat-or-elephant/blob/37ca8a4dde55249c9981d7dbb22888268814576a/look.py)<br>MIT<br>[出处](https://github.com/ChannelMinusOne/cat-or-elephant/blob/37ca8a4dde55249c9981d7dbb22888268814576a/README.md) |
| [XiaobenLi00/tiny-face-landmarks](https://github.com/XiaobenLi00/tiny-face-landmarks) | <a id="repo-xiaobenli00-tiny-face-landmarks"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 比较不同源码预算下的人脸关键点定位，计入内嵌参数。 | [实现 · 2026-12-29](https://github.com/XiaobenLi00/tiny-face-landmarks/blob/65646595bcce54d801532fe98918b4a1448197a8/face4k_readable.py)<br>—<br>[出处](https://github.com/XiaobenLi00/tiny-face-landmarks/blob/65646595bcce54d801532fe98918b4a1448197a8/README.md) |
| [SnowingFox/flashface-numpy](https://github.com/SnowingFox/flashface-numpy) | <a id="repo-snowingfox-flashface-numpy"></a>提及 HL<br>参数搜索<br>其他更新 | 过程 · 有流程说明<br>测试 · 作者报告留出<br>执行 · 含拟合组件 | NumPy 人脸识别，公开评估协议，需关注参考图像的使用方式。 | [实现 · 2026-12-30](https://github.com/SnowingFox/flashface-numpy/blob/7e59c8af3df0c6a878aa13664cce20ab08b3b1e4/PROTOCOL.md)<br>—<br>[出处](https://github.com/SnowingFox/flashface-numpy/blob/7e59c8af3df0c6a878aa13664cce20ab08b3b1e4/README.md#L199) |
| [YesianRohn/ocr-without-neural-nets](https://github.com/YesianRohn/ocr-without-neural-nets) | <a id="repo-yesianrohn-ocr-without-neural-nets"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 比较手工 OCR 特征、拟合预测器与常规文字识别引擎。 | [实现 · 2026-12-30](https://github.com/YesianRohn/ocr-without-neural-nets/blob/587aabab02e1996a672d336d1a97a3369655be3e/benchmark.py)<br>—<br>[出处](https://github.com/YesianRohn/ocr-without-neural-nets/blob/587aabab02e1996a672d336d1a97a3369655be3e/README.md) |
| [ArtificialZeng/InkMatch](https://github.com/ArtificialZeng/InkMatch) | <a id="repo-artificialzeng-inkmatch"></a>未确认<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 用笔画变形匹配单样本字符，在新划分上与归档基线比较。 | [实现 · 2026-12-30](https://github.com/ArtificialZeng/InkMatch/blob/48df330dd15231bd13db6aa68def0452f4336627/README.md)<br>MIT |
| [a-little-hoof/beating-neural-nets-in-generation](https://github.com/a-little-hoof/beating-neural-nets-in-generation) | <a id="repo-a-little-hoof-beating-neural-nets-in-generation"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 用程序生成 CIFAR-10 和 ImageNet64 图像，质量得分需结合覆盖率看。 | [实现 · 2026-12-29](https://github.com/a-little-hoof/beating-neural-nets-in-generation/blob/46ab4d92d75df611eee744e859361332ad8def49/initial_prompt.md)<br>—<br>[出处](https://github.com/a-little-hoof/beating-neural-nets-in-generation/blob/46ab4d92d75df611eee744e859361332ad8def49/README.md) · [X1](https://x.com/XiaoyuW9401147/status/2137818236578406508) · [X2](https://x.com/XiaoyuW9401147/status/2137818238243467651) · [X3](https://x.com/XiaoyuW9401147/status/2137827919502442714) |
| [henry123-boy/heuristic-code-field](https://github.com/henry123-boy/heuristic-code-field) | <a id="repo-henry123-boy-heuristic-code-field"></a>未确认<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 在字节预算下用程序表示单个三维场景，评估这些场景的新视角合成。 | [实现 · 2026-12-30](https://github.com/henry123-boy/heuristic-code-field/tree/8a318a1c8836d28eb4e4a90b79b0fe0476afcfa6/fields)<br>MIT<br>[出处](https://github.com/henry123-boy/heuristic-code-field/blob/8a318a1c8836d28eb4e4a90b79b0fe0476afcfa6/README.md) · [X1](https://x.com/YuxiXiaohenry/status/2138040038772662619) · [X2](https://x.com/YuxiXiaohenry/status/2138040042321023103) · [X3](https://x.com/YuxiXiaohenry/status/2138083000248397902) · [X4](https://x.com/YuxiXiaohenry/status/2138094156035588446) |
| [Trinkle23897/Computational-Graphics-THU-2018](https://github.com/Trinkle23897/Computational-Graphics-THU-2018) | <a id="repo-trinkle23897-computational-graphics-thu-2018"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 翁家翌在 X 上引用此图形学仓库。课程名含 2018，所核对的渲染改动发生在 2026 年。 | [实现 · 2026-08-14](https://github.com/Trinkle23897/Computational-Graphics-THU-2018/blob/725af8f5ddea05f597231f1f1416567934a2f973/README.md)<br>MIT<br>[X1](https://x.com/Trinkle23897/status/2137579905693135005) |
| [CoreSheep/MNIST-Under-1KB-Without-Neural-Nets](https://github.com/CoreSheep/MNIST-Under-1KB-Without-Neural-Nets) | <a id="repo-coresheep-mnist-under-1kb-without-neural-nets"></a>提及 HL<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 按体积约束做手写数字识别，核对预测程序的计量范围。 | [实现 · 2026-12-28](https://github.com/CoreSheep/MNIST-Under-1KB-Without-Neural-Nets/blob/e09413711f227d591508bc6e7f9ba263451959e7/predict.py)<br>—<br>[出处](https://github.com/CoreSheep/MNIST-Under-1KB-Without-Neural-Nets/blob/e09413711f227d591508bc6e7f9ba263451959e7/README.md#L286) |

<a id="language"></a>

### 语言、音频与文档

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [SaladDay/heuristic-nlp](https://github.com/SaladDay/heuristic-nlp) | <a id="repo-saladday-heuristic-nlp"></a>未确认<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 英译中规则实验，新增规则需通过单独的验收流程。 | [实现 · 2026-12-28](https://github.com/SaladDay/heuristic-nlp/blob/ce4ed4a58464660b6f69a0a493d23137207ed401/BENCHMARK.md)<br>—<br>[出处](https://github.com/SaladDay/heuristic-nlp/blob/ce4ed4a58464660b6f69a0a493d23137207ed401/README.md) |
| [krisgale34/micro-langid](https://github.com/krisgale34/micro-langid) | <a id="repo-krisgale34-micro-langid"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 作者报告留出<br>执行 · 含拟合组件 | 小型语种识别器，提供可查看的特征计数、网页演示及基准。 | [实现 · 2026-12-28](https://github.com/krisgale34/micro-langid/blob/306b9e4463ada92012d0cd8b4dd2c09d96bce7ad/benchmark.py)<br>—<br>[出处](https://github.com/krisgale34/micro-langid/blob/306b9e4463ada92012d0cd8b4dd2c09d96bce7ad/README.md) · [X1](https://x.com/heydengai/status/2137525329367589094) · [X2](https://x.com/heydengai/status/2137525430764945507) |
| [swagshaw/kws-without-neural-nets](https://github.com/swagshaw/kws-without-neural-nets) | <a id="repo-swagshaw-kws-without-neural-nets"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 含拟合组件 | 用手工声学特征和最小二乘做关键词检测，仓库含拟合参数。 | [实现 · 2026-12-30](https://github.com/swagshaw/kws-without-neural-nets/blob/a76b168a8a3f99d0f4fe4d79caaaf6ff1167b4f8/kws.py)<br>MIT<br>[出处](https://github.com/swagshaw/kws-without-neural-nets/blob/a76b168a8a3f99d0f4fe4d79caaaf6ff1167b4f8/README.md) |
| [nickfast2025/AlgoDig](https://github.com/nickfast2025/AlgoDig) | <a id="repo-nickfast2025-algodig"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 作者报告留出<br>执行 · 未确认 | 将经典图像表示迁移到孤立词识别，并记录实验过程。 | [实现 · 2026-12-29](https://github.com/nickfast2025/AlgoDig/tree/3e9464a9bf4a72b1f8e731c4498b12c153655472/digs)<br>MIT<br>[出处](https://github.com/nickfast2025/AlgoDig/blob/3e9464a9bf4a72b1f8e731c4498b12c153655472/README.md) |
| [Mahdikalantari555/Blooduck](https://github.com/Mahdikalantari555/Blooduck) | <a id="repo-mahdikalantari555-blooduck"></a>局部采用 HL<br>未确认<br>未确认 | 过程 · 未确认<br>测试 · 作者报告留出<br>执行 · 路径有别 | 作者已宣布结束该项目，其中的字节预测实验比较了上下文混合与神经模型。 | [报告 · 2026-12-28](https://github.com/Mahdikalantari555/Blooduck/blob/10ab734691ef1582dcb088f7dacba97155c59645/RESULTS.md)<br>—<br>[出处](https://github.com/Mahdikalantari555/Blooduck/blob/10ab734691ef1582dcb088f7dacba97155c59645/README.md#L261) |

<a id="games"></a>

### 游戏与挑战

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [muto404/1-byte-rock-paper-scissors](https://github.com/muto404/1-byte-rock-paper-scissors) | <a id="repo-muto404-1-byte-rock-paper-scissors"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 作者报告留出<br>执行 · 含拟合组件 | 预测石头剪刀布下一步，一字节指模型文件大小。 | [实现 · 2026-12-29](https://github.com/muto404/1-byte-rock-paper-scissors/tree/8c147a564befdd72fac26aa94c41db32c96ee10b/bench)<br>MIT<br>[出处](https://github.com/muto404/1-byte-rock-paper-scissors/blob/8c147a564befdd72fac26aa94c41db32c96ee10b/README.md) |
| [chinaflowdev/blind-cube-robot](https://github.com/chinaflowdev/blind-cube-robot) | <a id="repo-chinaflowdev-blind-cube-robot"></a>简介称 HL<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 据报不用神经网络 | 由贴纸状态求解魔方，单文件求解器没有覆盖完整实机操作。 | [实现 · 2026-12-29](https://github.com/chinaflowdev/blind-cube-robot/blob/d349d9fbe073aa81d0fecfbaa30b1e8aebf2b14f/heuristic.py)<br>—<br>[出处](https://github.com/chinaflowdev/blind-cube-robot/blob/d349d9fbe073aa81d0fecfbaa30b1e8aebf2b14f/README.md) |
| [Lawnsonic/lawnsonic-poker-agent](https://github.com/Lawnsonic/lawnsonic-poker-agent) | <a id="repo-lawnsonic-lawnsonic-poker-agent"></a>提及 HL<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 对局程序工具包的衍生版本，增加策略笔记与评分检查。 | [实现 · 2026-10-08](https://github.com/Lawnsonic/lawnsonic-poker-agent/blob/19086214e907e1ceaac1d5119e57bf87d5eaec30/STRATEGY.md)<br>MIT<br>[出处](https://github.com/Lawnsonic/lawnsonic-poker-agent/blob/19086214e907e1ceaac1d5119e57bf87d5eaec30/README.md#L218) |
| [LolExile/arenadev_poker](https://github.com/LolExile/arenadev_poker) | <a id="repo-lolexile-arenadev-poker"></a>提及 HL<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 基于同一博弈工具包，增加决策分析和开发记录。 | [实现 · 2026-06-03](https://github.com/LolExile/arenadev_poker/blob/b73b2f9630cc509b96b83f816273040b885095b9/PROGRESS.md)<br>MIT<br>[出处](https://github.com/LolExile/arenadev_poker/blob/b73b2f9630cc509b96b83f816273040b885095b9/README.md#L218) |
| [travelfromfuture/poker-bot](https://github.com/travelfromfuture/poker-bot) | <a id="repo-travelfromfuture-poker-bot"></a>提及 HL<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 基于同一入门工具包的策略示例。 | [实现 · 2026-05-30](https://github.com/travelfromfuture/poker-bot/blob/8332dd42a001df56f8457ec6d468bce07b0e1662/poker_strategy.py)<br>MIT<br>[出处](https://github.com/travelfromfuture/poker-bot/blob/8332dd42a001df56f8457ec6d468bce07b0e1662/README.md#L218) |

<a id="other"></a>

### 科学与工程

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [Open-SSI/life.zip](https://github.com/Open-SSI/life.zip) | <a id="repo-open-ssi-life-zip"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 多种生物尺度的紧凑预测器，仓库与 X 帖展示的具体示例有别。 | [实现 · 2026-12-28](https://github.com/Open-SSI/life.zip/tree/42eefb8a0093ca97e94ba02d44d1f433da062ace/rules)<br>—<br>[出处](https://github.com/Open-SSI/life.zip/blob/42eefb8a0093ca97e94ba02d44d1f433da062ace/README.md) · [X1](https://x.com/yibo_02/status/2137397696864342398) |

<a id="compact"></a>

### 短程序与移植

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [jphilleo/mnist-golf-1000](https://github.com/jphilleo/mnist-golf-1000) | <a id="repo-jphilleo-mnist-golf-1000"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 挑战回复中引用的早期小体积数字分类器。 | [实现 · 2026-11-15](https://github.com/jphilleo/mnist-golf-1000/blob/b0f1844cb754f9d545d58212ddb498da7beac420/EVALUATION.md)<br>MIT<br>[出处](https://github.com/jphilleo/mnist-golf-1000/blob/b0f1844cb754f9d545d58212ddb498da7beac420/README.md) · [X1](https://x.com/joe_philleo/status/2137287719919190290) |
| [joedzado/smallest-mnist](https://github.com/joedzado/smallest-mnist) | <a id="repo-joedzado-smallest-mnist"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 短数字分类器的 C++ 移植与运行时间测试。 | [实现 · 2026-12-28](https://github.com/joedzado/smallest-mnist/tree/31d64e7906ff2b7ede4aa0fa3b52b3f02ca7c37e/include)<br>—<br>[出处](https://github.com/joedzado/smallest-mnist/blob/31d64e7906ff2b7ede4aa0fa3b52b3f02ca7c37e/README.md) · [X1](https://x.com/joedzado/status/2137631575751925765) |
| [ynishi2014/tiny-mnist-exe](https://github.com/ynishi2014/tiny-mnist-exe) | <a id="repo-ynishi2014-tiny-mnist-exe"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | Windows 与 Linux 数字识别实验，可执行文件的计量边界和脚本不同。 | [实现 · 2026-12-28](https://github.com/ynishi2014/tiny-mnist-exe/blob/eb7a7a601b98c446c0a5424e38ca71e80b2a7cf6/README.md)<br>MIT<br>[X1](https://x.com/ynishi2015/status/2137522356298109066) |
| [Kane1440/ByteDigits](https://github.com/Kane1440/ByteDigits) | <a id="repo-kane1440-bytedigits"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 记录 Python 和 Jelly 分类器的演化过程和来源。 | [实现 · 2026-12-28](https://github.com/Kane1440/ByteDigits/blob/30dea3e727f9159e062832f3b0a45afedcc7dc4e/SOURCES.md)<br>—<br>[出处](https://github.com/Kane1440/ByteDigits/blob/30dea3e727f9159e062832f3b0a45afedcc7dc4e/README.md) |
| [KantoYamamoto/swift-neo-mnist](https://github.com/KantoYamamoto/swift-neo-mnist) | <a id="repo-kantoyamamoto-swift-neo-mnist"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | NumPy 数字分类器的 Swift 移植。 | [实现 · 2026-12-28](https://github.com/KantoYamamoto/swift-neo-mnist/tree/4047cf8733aadba47958c9f630b42ef1eab632c6/Sources)<br>—<br>[出处](https://github.com/KantoYamamoto/swift-neo-mnist/blob/4047cf8733aadba47958c9f630b42ef1eab632c6/README.md) |
| [KantoYamamoto/DigitPad](https://github.com/KantoYamamoto/DigitPad) | <a id="repo-kantoyamamoto-digitpad"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 基于数字分类器的 SwiftUI 手写输入组件，属于下游应用。 | [实现 · 2026-12-29](https://github.com/KantoYamamoto/DigitPad/tree/1161d8ac5201e8807e7e01edfdd4d67c5963656c/Sources)<br>MIT<br>[出处](https://github.com/KantoYamamoto/DigitPad/blob/1161d8ac5201e8807e7e01edfdd4d67c5963656c/README.md) |
| [mattn/go-neo-mnist](https://github.com/mattn/go-neo-mnist) | <a id="repo-mattn-go-neo-mnist"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 通过 Go 移植检查跨运行时行为。 | [实现 · 2026-12-28](https://github.com/mattn/go-neo-mnist/blob/154eb1c916245a8e0a318bb55915dea3e3f0e8dd/README.md)<br>— |
| [CodeWithBehnam/mnist-154-mlx](https://github.com/CodeWithBehnam/mnist-154-mlx) | <a id="repo-codewithbehnam-mnist-154-mlx"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 用 MLX 在 Apple 芯片上复现手写数字实验。 | [实现 · 2026-12-27](https://github.com/CodeWithBehnam/mnist-154-mlx/blob/1bf08939779c8bd85ef9fe6c69d5567a016544c5/README.md)<br>— |
| [mikepapadim/tiny-digits](https://github.com/mikepapadim/tiny-digits) | <a id="repo-mikepapadim-tiny-digits"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 含拟合组件 | 带内嵌拟合数据的 Java 数字识别程序。 | [实现 · 2026-12-29](https://github.com/mikepapadim/tiny-digits/blob/de5905215405c2b3aadbd049e22294c1403b757e/README.md)<br>Apache-2.0 |
| [vukvukovich/mnist-binary](https://github.com/vukvukovich/mnist-binary) | <a id="repo-vukvukovich-mnist-binary"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 将挑战实现为小型 x86 Linux 可执行文件。 | [实现 · 2026-12-29](https://github.com/vukvukovich/mnist-binary/blob/94b209244c2fa108d71f9975c7a5054d4fbf3e1d/README.md)<br>MIT |
| [Paulander/mnist-146](https://github.com/Paulander/mnist-146) | <a id="repo-paulander-mnist-146"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 按汇编指令、偏移量和学习得到的比特分别计量。 | [实现 · 2026-12-28](https://github.com/Paulander/mnist-146/blob/1e8fe7554bbb76f03fba18609aa31ea2ae576cd1/classifier.s)<br>—<br>[出处](https://github.com/Paulander/mnist-146/blob/1e8fe7554bbb76f03fba18609aa31ea2ae576cd1/README.md) |
| [SanderGi/MNIST-Golf](https://github.com/SanderGi/MNIST-Golf) | <a id="repo-sandergi-mnist-golf"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 围绕原始数字分类挑战进一步压缩程序。 | [实现 · 2026-12-29](https://github.com/SanderGi/MNIST-Golf/blob/2cd76bbc60e8b1cca57079bb9d8aa89fc53ad8ae/README.md)<br>— |
| [dh50110/mnist-byte-golf](https://github.com/dh50110/mnist-byte-golf) | <a id="repo-dh50110-mnist-byte-golf"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 面向社区体积比较的 Python 和 Jelly 版本。 | [实现 · 2026-12-30](https://github.com/dh50110/mnist-byte-golf/blob/3127ffc7ddee4577031f055de3b9817573c6cc41/README.md)<br>— |
| [S0ME2/MNIST_142](https://github.com/S0ME2/MNIST_142) | <a id="repo-s0me2-mnist-142"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 附验证脚本和上游来源的 Python 变体。 | [实现 · 2026-12-30](https://github.com/S0ME2/MNIST_142/blob/b910308a8db96f9db5b1ff042b7a815b80b724b9/verify.py)<br>—<br>[出处](https://github.com/S0ME2/MNIST_142/blob/b910308a8db96f9db5b1ff042b7a815b80b724b9/README.md) |
| [S0ME2/MNIST_146](https://github.com/S0ME2/MNIST_146) | <a id="repo-s0me2-mnist-146"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 同一作者的另一体积版本，不构成独立验证。 | [实现 · 2026-12-30](https://github.com/S0ME2/MNIST_146/blob/f904dbe6310ebcc0edbb6105a481f6833b8e04d4/README.md)<br>— |
| [ajanraj/mnist](https://github.com/ajanraj/mnist) | <a id="repo-ajanraj-mnist"></a>未确认<br>参数搜索<br>其他更新 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 含拟合组件 | 比较可打印字符版本，附参数拟合流程。 | [实现 · 2026-12-28](https://github.com/ajanraj/mnist/tree/4ff0f25e05d4c2d169a9d69134235d017bfe0a93/training)<br>MIT<br>[出处](https://github.com/ajanraj/mnist/blob/4ff0f25e05d4c2d169a9d69134235d017bfe0a93/README.md) |
| [paul-tian/mnist-154](https://github.com/paul-tian/mnist-154) | <a id="repo-paul-tian-mnist-154"></a>未确认<br>参数搜索<br>其他更新 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 含拟合组件 | 研究如何重新拟合可打印的参数字符串。 | [实现 · 2026-12-28](https://github.com/paul-tian/mnist-154/blob/b915b1af269b2d21a078763866fa603d7c5f8489/README.md)<br>MIT |
| [joe10897/Crumbforge](https://github.com/joe10897/Crumbforge) | <a id="repo-joe10897-crumbforge"></a>未确认<br>程序搜索<br>其他更新 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 搜索短分类程序及生成其权重的表示。 | [工具 · 2026-12-29](https://github.com/joe10897/Crumbforge/blob/494137bf8b809e2876652a551d96d0b1215c5545/README.md)<br>MIT |
| [catethos/ftlc-mnist](https://github.com/catethos/ftlc-mnist) | <a id="repo-catethos-ftlc-mnist"></a>未确认<br>程序搜索<br>其他更新 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 未确认 | 通过编译器插件演化紧凑数字识别程序。 | [实现 · 2026-12-30](https://github.com/catethos/ftlc-mnist/tree/c6a3ec94f44e7300cf6e84458b38134c23f9b195/outputs)<br>—<br>[出处](https://github.com/catethos/ftlc-mnist/blob/c6a3ec94f44e7300cf6e84458b38134c23f9b195/README.md) |
| [andreasparaskeva/peak398](https://github.com/andreasparaskeva/peak398) | <a id="repo-andreasparaskeva-peak398"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 按序选择少量像素后判断数字。 | [实现 · 2026-12-29](https://github.com/andreasparaskeva/peak398/blob/a82c6e0237ce9e4d4f3291434c0c4f3b8576c365/README.md)<br>— |
| [ubiubi18/thales-digits](https://github.com/ubiubi18/thales-digits) | <a id="repo-ubiubi18-thales-digits"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 分析整数投影与中间图像表示。 | [实现 · 2026-12-27](https://github.com/ubiubi18/thales-digits/blob/855696937f2aae4a93be58732954c904d2723753/README.md)<br>— |
| [Bozu1206/mnist-golf](https://github.com/Bozu1206/mnist-golf) | <a id="repo-bozu1206-mnist-golf"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 原始 NumPy 表达式的复现。 | [实现 · 2026-12-29](https://github.com/Bozu1206/mnist-golf/blob/259114835e69e40fe0558a742260febc000e6559/README.md)<br>— |
| [Bruce-391/tiny-mnist-lab](https://github.com/Bruce-391/tiny-mnist-lab) | <a id="repo-bruce-391-tiny-mnist-lab"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 在浏览器中演示预处理和数字识别步骤。 | [实现 · 2026-12-29](https://github.com/Bruce-391/tiny-mnist-lab/blob/84d757539daca8ebde6cea8aa8ea99d191dd6739/README.md)<br>Apache-2.0 |
| [Vincentqyw/small-mnist](https://github.com/Vincentqyw/small-mnist) | <a id="repo-vincentqyw-small-mnist"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 围绕原始公式制作的紧凑数字分类演示。 | [实现 · 2026-12-29](https://github.com/Vincentqyw/small-mnist/blob/3c6cb170f0f5ce0ef9b5241986c1f14750d663d2/README.md)<br>— |
| [0xAm1r/digit-lab](https://github.com/0xAm1r/digit-lab) | <a id="repo-0xam1r-digit-lab"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 交互式查看分类器如何读取一个数字。 | [实现 · 2026-12-29](https://github.com/0xAm1r/digit-lab/blob/1ef6116f53edaa9308d8e0e692cce8208547f64c/README.md)<br>— |
| [imprasukjain/Tiny-ML](https://github.com/imprasukjain/Tiny-ML) | <a id="repo-imprasukjain-tiny-ml"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 短参数字符串的原理说明与程序实现。 | [实现 · 2026-12-30](https://github.com/imprasukjain/Tiny-ML/blob/2dc3921965071e2f68ecafd4ab7dd79cdd71a07e/README.md)<br>— |
| [ishii4290-gif/MNIST_test](https://github.com/ishii4290-gif/MNIST_test) | <a id="repo-ishii4290-gif-mnist-test"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 将数字识别公式拆开逐步检查。 | [实现 · 2026-12-29](https://github.com/ishii4290-gif/MNIST_test/blob/f0f4d838fc7dd91804dbc225cfdda0b8b2606cc4/README.md)<br>— |
| [paznip/mnist-golf-web-tweet](https://github.com/paznip/mnist-golf-web-tweet) | <a id="repo-paznip-mnist-golf-web-tweet"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 小型 NumPy 模型的网页交互演示。 | [实现 · 2026-12-29](https://github.com/paznip/mnist-golf-web-tweet/blob/1ad1317ec0f81b898bfdaf41a7eadd38d630b98b/README.md)<br>MIT |
| [ntuaha/shortest_minst_research](https://github.com/ntuaha/shortest_minst_research) | <a id="repo-ntuaha-shortest-minst-research"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 紧凑 MNIST 预测器的后续实验。 | [实现 · 2026-12-28](https://github.com/ntuaha/shortest_minst_research/blob/97f69092e732c22a8c819b2d18c722fd99bb05ac04f92cc691c5d72da87148a1/README.md)<br>— |
| [elcronos/byte-sized-classifiers](https://github.com/elcronos/byte-sized-classifiers) | <a id="repo-elcronos-byte-sized-classifiers"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 研究将参数编码为文本的紧凑分类器。 | [实现 · 2026-12-29](https://github.com/elcronos/byte-sized-classifiers/blob/f36ebe5c583844ab28ced0aef15f0af506252c68/README.md)<br>MIT |
| [elcronos/numpy-minis](https://github.com/elcronos/numpy-minis) | <a id="repo-elcronos-numpy-minis"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 用 NumPy 比较多个程序与参数预算。 | [实现 · 2026-12-29](https://github.com/elcronos/numpy-minis/blob/ffa39e1f390db9f96a8ca2d422cd0859c9bf705d/README.md)<br>— |
| [immanuelstarlinger/mnist-78-jelly](https://github.com/immanuelstarlinger/mnist-78-jelly) | <a id="repo-immanuelstarlinger-mnist-78-jelly"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 含拟合组件 | 按 Jelly 码页合计源码和拟合参数的分类器。 | [实现 · 2026-12-30](https://github.com/immanuelstarlinger/mnist-78-jelly/blob/e80afd6d32238be56219b6b55205ef839ebdadc4/verify.py)<br>—<br>[出处](https://github.com/immanuelstarlinger/mnist-78-jelly/blob/e80afd6d32238be56219b6b55205ef839ebdadc4/README.md) |
| [immanuelstarlinger/mnist-548](https://github.com/immanuelstarlinger/mnist-548) | <a id="repo-immanuelstarlinger-mnist-548"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 含拟合组件 | 容量更高的 Jelly 变体，单列权重占用字节。 | [实现 · 2026-12-30](https://github.com/immanuelstarlinger/mnist-548/blob/e751d1883c99f309a950f01dbb7d5a3e201fef9c/verify.py)<br>MIT<br>[出处](https://github.com/immanuelstarlinger/mnist-548/blob/e751d1883c99f309a950f01dbb7d5a3e201fef9c/README.md) |
| [immanuelstarlinger/mnist-628](https://github.com/immanuelstarlinger/mnist-628) | <a id="repo-immanuelstarlinger-mnist-628"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 压缩后的 Python 提交，计量方式与未压缩脚本存在差异。 | [实现 · 2026-12-29](https://github.com/immanuelstarlinger/mnist-628/blob/f1bb763b2f117127a7bf3e6487fb27d2f44a3ec7/verify.py)<br>MIT<br>[出处](https://github.com/immanuelstarlinger/mnist-628/blob/f1bb763b2f117127a7bf3e6487fb27d2f44a3ec7/README.md) |
| [AngadBasandrai/mnist-85](https://github.com/AngadBasandrai/mnist-85) | <a id="repo-angadbasandrai-mnist-85"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 沿用早期 Jelly 分类器并继续缩短，记录上游来源。 | [实现 · 2026-12-29](https://github.com/AngadBasandrai/mnist-85/blob/892228325bec1946b3afeab94ad2ea3c274c2b9b/README.md)<br>— |
| [Pankaj3112/mnist-79](https://github.com/Pankaj3112/mnist-79) | <a id="repo-pankaj3112-mnist-79"></a>未确认<br>参数搜索<br>其他更新 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 含拟合组件 | 沿用 80 字节挑战方案，重新搜索权重编码。 | [实现 · 2026-12-30](https://github.com/Pankaj3112/mnist-79/blob/def14be2fa2b4f206be0dc15af238b1d4494a793/README.md)<br>— |

<a id="extensions"></a>

### 数字分类的跨任务衍生

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [paperpaper886/CellGolf](https://github.com/paperpaper886/CellGolf) | <a id="repo-paperpaper886-cellgolf"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 将短程序挑战扩展到四类细胞图像。 | [实现 · 2026-12-29](https://github.com/paperpaper886/CellGolf/blob/ffcc4b17ed8f2e246cce049f3c2f99ae991a48ef/cellgolf.py)<br>—<br>[出处](https://github.com/paperpaper886/CellGolf/blob/ffcc4b17ed8f2e246cce049f3c2f99ae991a48ef/README.md) |
| [DavidGarson/fashion-mnist-bytes](https://github.com/DavidGarson/fashion-mnist-bytes) | <a id="repo-davidgarson-fashion-mnist-bytes"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 将挑战迁移到服饰分类，计入导入语句和拟合数据。 | [实现 · 2026-12-30](https://github.com/DavidGarson/fashion-mnist-bytes/blob/30a62c22be5511636eb32fd1e423d16af1da7f92/README.md)<br>MIT |
| [Biolyene/StrokeOCR](https://github.com/Biolyene/StrokeOCR) | <a id="repo-biolyene-strokeocr"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 在更广泛的 OCR 实验中复用短数字分类器。 | [实现 · 2026-12-29](https://github.com/Biolyene/StrokeOCR/blob/29c8c076a10d029fb42e82e5ff85aa6a511d8bd51c14ad06b86ebbaeeb016369/README.md)<br>MIT |
| [stantheman0128/chinese-digit-golf](https://github.com/stantheman0128/chinese-digit-golf) | <a id="repo-stantheman0128-chinese-digit-golf"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 将数字实验扩展到手写中文数字。 | [实现 · 2026-12-29](https://github.com/stantheman0128/chinese-digit-golf/tree/a51061a041cf019d94b340c99a3b9f116968ea43/src)<br>MIT<br>[出处](https://github.com/stantheman0128/chinese-digit-golf/blob/a51061a041cf019d94b340c99a3b9f116968ea43/.github/README.md) |
| [tsuyoshi-otake/kana-power-context](https://github.com/tsuyoshi-otake/kana-power-context) | <a id="repo-tsuyoshi-otake-kana-power-context"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 把数字分类器中的思路用于日语假名。 | [实现 · 2026-12-29](https://github.com/tsuyoshi-otake/kana-power-context/blob/a64cd6f7246be5d4c6d2c242238d6229c4802dfc/README.md)<br>Apache-2.0 |
| [xvhuan/TinyAZ](https://github.com/xvhuan/TinyAZ) | <a id="repo-xvhuan-tinyaz"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 观察手写输入改变时的紧凑字母识别行为。 | [实现 · 2026-12-28](https://github.com/xvhuan/TinyAZ/blob/f6c4fa1e3f7bbe2ddf1df294106d831a4dccc08e/README.md)<br>MIT |
| [01554/overflow618byte_shougi_ev](https://github.com/01554/overflow618byte_shougi_ev) | <a id="repo-01554-overflow618byte-shougi-ev"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 将数值编码思路用于将棋引擎的局面评估。 | [实现 · 2026-12-29](https://github.com/01554/overflow618byte_shougi_ev/blob/56cbf55278c87685d663953535facd83d054e9cb/README.md)<br>— |
| [samheutmaker/micro-ml](https://github.com/samheutmaker/micro-ml) | <a id="repo-samheutmaker-micro-ml"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 路径有别 | 比较采用不同推理格式的紧凑分类器和游戏控制器。 | [实现 · 2026-12-28](https://github.com/samheutmaker/micro-ml/blob/a9173dbf90b6916be12d4862ec08a21d9850909e/README.md)<br>— |
| [anxkhn/tiny-ml](https://github.com/anxkhn/tiny-ml) | <a id="repo-anxkhn-tiny-ml"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 跨任务小模型集，提供核查工具。 | [实现 · 2026-12-29](https://github.com/anxkhn/tiny-ml/blob/7f6059b33f54d9f5585792522e85d0921903f705/verify_all.py)<br>MIT<br>[出处](https://github.com/anxkhn/tiny-ml/blob/7f6059b33f54d9f5585792522e85d0921903f705/README.md) |
| [Galaxy-ghost/tiny-afib](https://github.com/Galaxy-ghost/tiny-afib) | <a id="repo-galaxy-ghost-tiny-afib"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 受数字分类实验启发的紧凑心电研究程序，未据此推断临床有效性。 | [实现 · 2026-12-29](https://github.com/Galaxy-ghost/tiny-afib/blob/3dc82a17cb3596da45c61b1701f64b98b2fb9e30/evaluate.py)<br>MIT<br>[出处](https://github.com/Galaxy-ghost/tiny-afib/blob/3dc82a17cb3596da45c61b1701f64b98b2fb9e30/README.md) |
| [problemindustries/lossy-memory](https://github.com/problemindustries/lossy-memory) | <a id="repo-problemindustries-lossy-memory"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 由压缩分类器启发的生成式字体实验。 | [实现 · 2026-12-28](https://github.com/problemindustries/lossy-memory/blob/038e55f20d5e36adb09ff687dad3d2d1379e6e8a/README.md)<br>MIT |
| [superabe/micro-emg2pose](https://github.com/superabe/micro-emg2pose) | <a id="repo-superabe-micro-emg2pose"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 未确认<br>执行 · 未确认 | 将肌电记录映射为手部姿态的紧凑解码器，任务是姿态估计。 | [实现 · 2026-12-29](https://github.com/superabe/micro-emg2pose/blob/8e36b2884203e15520ab8549aadb91e2d4afad08/eval_emg2pose.py)<br>—<br>[出处](https://github.com/superabe/micro-emg2pose/blob/8e36b2884203e15520ab8549aadb91e2d4afad08/README.md) |

<a id="plans"></a>

### 预告或待发布工作

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [CaiZongyuan/speech-runtime](https://github.com/CaiZongyuan/speech-runtime) | <a id="repo-caizongyuan-speech-runtime"></a>提及 HL<br>未确认<br>未确认 | 过程 · 未确认<br>测试 · 不适用<br>执行 · 不适用 | 计划对语音算法进行候选搜索，路线图本身没有给出该实验结果。 | [待发布 · 2026-12-30](https://github.com/CaiZongyuan/speech-runtime/blob/7e5a5a0a9c91573349088c24c956029508fe37d6/README.md)<br>MIT<br>[出处](https://github.com/CaiZongyuan/speech-runtime/blob/7e5a5a0a9c91573349088c24c956029508fe37d6/README.md#L96) |
| [pochenai/jepa](https://github.com/pochenai/jepa) | <a id="repo-pochenai-jepa"></a>以 HL 命名<br>未确认<br>未确认 | 过程 · 未确认<br>测试 · 不适用<br>执行 · 不适用 | 该版本声明了 JEPA 实验，核对时只有说明和元数据。 | [待发布 · 2026-12-30](https://github.com/pochenai/jepa/blob/7a84c86fcd2b6b203a4adfb814d5efdd51a35b6c/README.md)<br>MIT<br>[出处](https://github.com/pochenai/jepa/blob/7a84c86fcd2b6b203a4adfb814d5efdd51a35b6c/README.md#L2) |
| [wxqdoit/Cognia](https://github.com/wxqdoit/Cognia) | <a id="repo-wxqdoit-cognia"></a>以 HL 命名<br>未确认<br>未确认 | 过程 · 未确认<br>测试 · 不适用<br>执行 · 不适用 | 描述通用启发式学习智能体，核对时没有看到实现。 | [待发布 · 2026-12-30](https://github.com/wxqdoit/Cognia/blob/94cfc97ce5fe83e387e989675f201a1f1231e574/README.md)<br>—<br>[出处](https://github.com/wxqdoit/Cognia/blob/94cfc97ce5fe83e387e989675f201a1f1231e574/README.md#L2) |
| [wendinggao/proofs-without-neural-nets](https://github.com/wendinggao/proofs-without-neural-nets) | <a id="repo-wendinggao-proofs-without-neural-nets"></a>简介称 HL<br>未确认<br>未确认 | 过程 · 未确认<br>测试 · 不适用<br>执行 · 不适用 | 仓库简介提及 miniF2F 实验，核对时仍无默认分支提交。 | 待发布<br>— |
| [silencelamb/VibeKernel](https://github.com/silencelamb/VibeKernel) | <a id="repo-silencelamb-vibekernel"></a>提及 HL<br>未确认<br>未确认 | 过程 · 未确认<br>测试 · 不适用<br>执行 · 不适用 | 内核开发基准，在对照表中将 HL 变体列为计划中。 | [待发布 · 2026-06-11](https://github.com/silencelamb/VibeKernel/blob/bcc3c2aaf5a8cf333abadcd50742de65fe8042e1/README.md)<br>—<br>[出处](https://github.com/silencelamb/VibeKernel/blob/bcc3c2aaf5a8cf333abadcd50742de65fe8042e1/README.md#L44) |

[↑ 返回首页目录](../README.zh-CN.md#projects)

<a id="evaluation"></a>

## 08 · 基准、复现与评测

[机器人使用与具身基准 (7)](#robot-eval) · [程序、语言与博弈评测 (9)](#experiment-eval) · [环境、基线与复现工具 (7)](#references)

<a id="robot-eval"></a>

### 机器人使用与具身基准

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [benchflow-ai/GenesisBench](https://github.com/benchflow-ai/GenesisBench) | <a id="repo-benchflow-ai-genesisbench"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 评估智能体对初始控制器、规划器及训练系统的修改，有与翁家翌原文对应的任务组。 | [工具 · 2026-12-09](https://github.com/benchflow-ai/GenesisBench/blob/d1989f7f23c8dc46e4971c31e6f1c794ddc87468/README.md)<br>GPL-3.0 |
| [reinainblood/RoboSWE-ADAPT](https://github.com/reinainblood/RoboSWE-ADAPT) | <a id="repo-reinainblood-roboswe-adapt"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 评估编程智能体能否用试验记录改善机器人动作程序。 | [工具 · 2026-10-26](https://github.com/reinainblood/RoboSWE-ADAPT/tree/ea454407bc146b72685ce02c9a3ce12b2f51e94d/experiments)<br>Apache-2.0<br>[出处](https://github.com/reinainblood/RoboSWE-ADAPT/blob/ea454407bc146b72685ce02c9a3ce12b2f51e94d/README.md) |
| [mll-lab-nu/embodied-first-exam](https://github.com/mll-lab-nu/embodied-first-exam) | <a id="repo-mll-lab-nu-embodied-first-exam"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 覆盖不同机器人、任务集和本体的编程智能体基准，可用于比较评估接口。 | [工具 · 2026-12-25](https://github.com/mll-lab-nu/embodied-first-exam/blob/75bb0f787e39aa44653fd1e85b9586785041d648/README.md)<br>MIT<br>[arXiv](https://arxiv.org/abs/2611.12177) |
| [mll-lab-nu/embodied-olympics](https://github.com/mll-lab-nu/embodied-olympics) | <a id="repo-mll-lab-nu-embodied-olympics"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 评估编程智能体能否持续开发和改善具身系统。 | [工具 · 2026-12-19](https://github.com/mll-lab-nu/embodied-olympics/blob/74c4ddb7b2c9ea0540ceb6fe820afc9cb8e5df11/README.md)<br>MIT |
| [semioz/kinetic-gym](https://github.com/semioz/kinetic-gym) | <a id="repo-semioz-kinetic-gym"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 智能体编写控制器时 MuJoCo 持续运行，决策用时会影响表现。 | [工具 · 2026-12-27](https://github.com/semioz/kinetic-gym/blob/cce39d1976065673ef0913d8a396377d9a834185/README.md)<br>Apache-2.0 |
| [xwzhang221/RUA-Arena](https://github.com/xwzhang221/RUA-Arena) | <a id="repo-xwzhang221-rua-arena"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | RUA-Arena 衡量智能体跨试验的改进。需逐个查看参测智能体采用的更新方法。 | [工具 · 2026-12-28](https://github.com/xwzhang221/RUA-Arena/blob/0aa8f5d37e3991f1bb6197bd628f06f0e7fe1055/results/README.md)<br>—<br>[出处](https://github.com/xwzhang221/RUA-Arena/blob/0aa8f5d37e3991f1bb6197bd628f06f0e7fe1055/README.md) · [arXiv](https://arxiv.org/abs/2612.37516) |
| [RLinf/RUABench](https://github.com/RLinf/RUABench) | <a id="repo-rlinf-ruabench"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | RUABench 用动态任务评估机器人使用智能体。对照演示与基准时需统一时序、观测权限和任务覆盖。 | [工具 · 2026-12-27](https://github.com/RLinf/RUABench/blob/136e2f3a9f2f96f3555da96b5bf4e19ed114d116/README.md)<br>Apache-2.0<br>[arXiv](https://arxiv.org/abs/2612.25287) |

<a id="experiment-eval"></a>

### 程序、语言与博弈评测

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [Linzwcs/EvoPolicyGym](https://github.com/Linzwcs/EvoPolicyGym) | <a id="repo-linzwcs-evopolicygym"></a>提及 HL<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 作者报告留出<br>执行 · 不适用 | 限制智能体与环境的交互预算，评估可执行策略的迭代过程。 | [工具 · 2026-09-14](https://github.com/Linzwcs/EvoPolicyGym/blob/a3d96691c2145b35d2bb80e74d9277c929815538/README.md)<br>MIT<br>[出处](https://github.com/Linzwcs/EvoPolicyGym/blob/a3d96691c2145b35d2bb80e74d9277c929815538/README.md#L363) · [arXiv](https://arxiv.org/abs/2607.02440) |
| [THU-CST-SAST/AAArena](https://github.com/THU-CST-SAST/AAArena) | <a id="repo-thu-cst-sast-aaarena"></a>以 HL 命名<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 在持续博弈中观察智能体如何根据对手选择、回放和反馈改写程序。 | [工具 · 2026-12-18](https://github.com/THU-CST-SAST/AAArena/tree/c265e7950cbe0ac4ccad3a2d2e471c321c49e5ca/results)<br>MIT<br>[出处](https://github.com/THU-CST-SAST/AAArena/blob/c265e7950cbe0ac4ccad3a2d2e471c321c49e5ca/README.md#L3) · [arXiv](https://arxiv.org/abs/2610.12341) |
| [namespace-ERI/AutonomousOptimizationArena-TrackA](https://github.com/namespace-ERI/AutonomousOptimizationArena-TrackA) | <a id="repo-namespace-eri-autonomousoptimizationarena-tracka"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 通用优化基准，策略分区关联早期 Atari 实验。 | [工具 · 2026-07-31](https://github.com/namespace-ERI/AutonomousOptimizationArena-TrackA/tree/2130d653647088131cf59b91b3376f4f563afe0c/tracks)<br>—<br>[出处](https://github.com/namespace-ERI/AutonomousOptimizationArena-TrackA/blob/2130d653647088131cf59b91b3376f4f563afe0c/README.md) |
| [Harzva/CodeModels](https://github.com/Harzva/CodeModels) | <a id="repo-harzva-codemodels"></a>提及 HL<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 独立程序登记库和验证工具，需逐项核对测试引入的上游模型。 | [工具 · 2026-12-29](https://github.com/Harzva/CodeModels/tree/cc58cc0672941df252eddd25f80da810c320c567/benchmarks)<br>MIT<br>[出处](https://github.com/Harzva/CodeModels/blob/cc58cc0672941df252eddd25f80da810c320c567/README.md#L80) |
| [shangliy/code-as-model-bench](https://github.com/shangliy/code-as-model-bench) | <a id="repo-shangliy-code-as-model-bench"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 跨任务比较经典机器学习、纯程序模型和 C 语言实现。 | [工具 · 2026-12-30](https://github.com/shangliy/code-as-model-bench/blob/617ed595781b39e8fdbbc6e2ea6988f3bea3f290/README.md)<br>MIT |
| [yks23/How-Far-Can-Heuristic-Learning-Go](https://github.com/yks23/How-Far-Can-Heuristic-Learning-Go) | <a id="repo-yks23-how-far-can-heuristic-learning-go"></a>以 HL 命名<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 关于博弈学习曲线、程序复杂度与样本效率的论文草稿。 | [报告 · 2026-08-23](https://github.com/yks23/How-Far-Can-Heuristic-Learning-Go/blob/5490407beade66e1474361be85e3269c349f9e98/main.tex)<br>—<br>[出处](https://github.com/yks23/How-Far-Can-Heuristic-Learning-Go/blob/5490407beade66e1474361be85e3269c349f9e98/README.md#L1) |
| [qianlihuang/hl-lm](https://github.com/qianlihuang/hl-lm) | <a id="repo-qianlihuang-hl-lm"></a>以 HL 命名<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 以验证集每字节比特数为指标的语言建模挑战，明确规定提交条件。 | [工具 · 2026-12-30](https://github.com/qianlihuang/hl-lm/blob/53f6d7b1bac631ca52229d5e2040b833355cfba9/RULES.md)<br>MIT<br>[出处](https://github.com/qianlihuang/hl-lm/blob/53f6d7b1bac631ca52229d5e2040b833355cfba9/README.md#L1) |
| [vastaq/heuristic-eval](https://github.com/vastaq/heuristic-eval) | <a id="repo-vastaq-heuristic-eval"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 保存评测样例、证据与取舍，供后续迭代使用。 | [工具 · 2026-06-05](https://github.com/vastaq/heuristic-eval/tree/b6ad46969879677218edde9d97859b28aa8e8b07/skills)<br>MIT<br>[出处](https://github.com/vastaq/heuristic-eval/blob/b6ad46969879677218edde9d97859b28aa8e8b07/README.md) |
| [yellowstonely/weight-free-adapt](https://github.com/yellowstonely/weight-free-adapt) | <a id="repo-yellowstonely-weight-free-adapt"></a>局部采用 HL<br>程序改写<br>智能体改写 | 过程 · 有流程说明<br>测试 · 未确认<br>执行 · 路径有别 | 固定模型权重，对比程序改写、提示词演化与上下文路由。 | [分析 · 2026-05-19](https://github.com/yellowstonely/weight-free-adapt/tree/a23c2e557e4f04d6322ded74c9e97ada22c35983/experiments)<br>—<br>[出处](https://github.com/yellowstonely/weight-free-adapt/blob/a23c2e557e4f04d6322ded74c9e97ada22c35983/README.md#L9) |

<a id="references"></a>

### 环境、基线与复现工具

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [sail-sg/envpool](https://github.com/sail-sg/envpool) | <a id="repo-sail-sg-envpool"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 早期实验使用的环境运行库。复现时要核对版本与任务配置。 | [基线 · 2026-12-26](https://github.com/sail-sg/envpool/blob/3baecd0ce50c0e9b1664b4a9e291ed0c8e68dd74/README.md)<br>Apache-2.0 |
| [unitreerobotics/unitree_dex5s_pen_spin](https://github.com/unitreerobotics/unitree_dex5s_pen_spin) | <a id="repo-unitreerobotics-unitree-dex5s-pen-spin"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 使用神经网络 | 原始转笔任务与已训练的检查点。翁家翌的短控制器见 Beating Neural Nets with Code。 | [基线 · 2026-12-29](https://github.com/unitreerobotics/unitree_dex5s_pen_spin/blob/3f11f6ecd60caf33df4acaa15f22f1a0933143ef/evaluate.py)<br>BSD-3-Clause<br>[出处](https://github.com/unitreerobotics/unitree_dex5s_pen_spin/blob/3f11f6ecd60caf33df4acaa15f22f1a0933143ef/README.md) · [X1](https://x.com/UnitreeRobotics/status/2137506962111955271) |
| [huggingface/pybot](https://github.com/huggingface/pybot) | <a id="repo-huggingface-pybot"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 据报不用神经网络 | X 讨论中的公开聊天程序基线，翁家翌所称的改进版本需另查。 | [基线 · 2026-11-16](https://github.com/huggingface/pybot/blob/7d63c7fbebb44c7e466e5c8b5c1f341ab767929e/pybot.py)<br>Apache-2.0<br>[出处](https://github.com/huggingface/pybot/blob/7d63c7fbebb44c7e466e5c8b5c1f341ab767929e/README.md) · [X1](https://x.com/Trinkle23897/status/2136948086408921100) · [X2](https://x.com/gamccarthy/status/2136954864144105604) |
| [KantoYamamoto/mnist-lab](https://github.com/KantoYamamoto/mnist-lab) | <a id="repo-kantoyamamoto-mnist-lab"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 作者报告留出<br>执行 · 不适用 | 分别计算模型与完整程序体积，并用额外 QMNIST 样本验证。 | [分析 · 2026-12-30](https://github.com/KantoYamamoto/mnist-lab/blob/4b62c929876f2ee03c8f1c4b1b9d57fcdd171f9d/README.md)<br>— |
| [jolle-ag/ink-mnist](https://github.com/jolle-ag/ink-mnist) | <a id="repo-jolle-ag-ink-mnist"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 记录短编码及解释这些编码所需的额外机制。 | [分析 · 2026-12-29](https://github.com/jolle-ag/ink-mnist/blob/eb6fcba61cdc40d6c7033447aa15d2763e60205f/COMPACT.md)<br>—<br>[出处](https://github.com/jolle-ag/ink-mnist/blob/eb6fcba61cdc40d6c7033447aa15d2763e60205f/README.md) |
| [fjqz177/mnist-golf-lab](https://github.com/fjqz177/mnist-golf-lab) | <a id="repo-fjqz177-mnist-golf-lab"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 对照原始预测器与更小的实现。 | [分析 · 2026-12-29](https://github.com/fjqz177/mnist-golf-lab/blob/c9cae6adf5afdc90043cd7ed2073d6ae9d0d8383/README.md)<br>MIT |
| [paperpaper886/mnist-byte-golf-bench](https://github.com/paperpaper886/mnist-byte-golf-bench) | <a id="repo-paperpaper886-mnist-byte-golf-bench"></a>专题清单<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 不适用<br>执行 · 不适用 | 收录不同计量规则下的短 MNIST 程序。 | [清单 · 2026-12-29](https://github.com/paperpaper886/mnist-byte-golf-bench/blob/c3ba9f390b811a86a77c479929c320d5ca96d34e/README.md)<br>— |

[↑ 返回首页目录](../README.zh-CN.md#projects)

<a id="limits"></a>

## 09 · 局限、反例与负结果

[迁移、接触与传感变化 (5)](#transfer) · [过拟合、退步与评测缺口 (8)](#selection) · [已替换的方法与失效来源 (3)](#retired)

<a id="transfer"></a>

### 迁移、接触与传感变化

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [EZfan/hl-policy-audit](https://github.com/EZfan/hl-policy-audit) | <a id="repo-ezfan-hl-policy-audit"></a>提及 HL<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 未确认 | 对程序策略施加物理与传感偏移，并删减程序模块检查作用。 | [分析 · 2026-12-30](https://github.com/EZfan/hl-policy-audit/tree/f01af16142d1988925ec2e78d6c61c03f7082082/src)<br>—<br>[出处](https://github.com/EZfan/hl-policy-audit/blob/f01af16142d1988925ec2e78d6c61c03f7082082/README.md#L3) |
| [koriyoshi2041/heuristic-learning-experiments](https://github.com/koriyoshi2041/heuristic-learning-experiments) | <a id="repo-koriyoshi2041-heuristic-learning-experiments"></a>提及 HL<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 未确认 | 把整只手的摩擦变化与笔接触面的变化分开测试，也涵盖步行、谜题和规划。 | [分析 · 2026-12-30](https://github.com/koriyoshi2041/heuristic-learning-experiments/blob/1eee18e784b768a96a762386da5f245502f4fa72/EXPERIMENTS.md)<br>MIT<br>[出处](https://github.com/koriyoshi2041/heuristic-learning-experiments/blob/1eee18e784b768a96a762386da5f245502f4fa72/README.md#L3) · [X1](https://x.com/ShuaizhiC54843/status/2138211236999512437) |
| [Chrisbryan17/pen-spin-robustness-evaluation](https://github.com/Chrisbryan17/pen-spin-robustness-evaluation) | <a id="repo-chrisbryan17-pen-spin-robustness-evaluation"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 作者报告留出<br>执行 · 未确认 | 对照 Dex5-S 转笔仿真的平滑与相位反馈，效果随力矩限制改变。上游限定非商业评估用途。 | [分析 · 2026-12-30](https://github.com/Chrisbryan17/pen-spin-robustness-evaluation/blob/479f07dd26135512b36d214618437d9bec7c2b5a/REPORT.md)<br>—<br>[配对复算](EVIDENCE.md#zh) · [出处](https://github.com/Chrisbryan17/pen-spin-robustness-evaluation/blob/479f07dd26135512b36d214618437d9bec7c2b5a/README.md) |
| [ZemingL/Maskless](https://github.com/ZemingL/Maskless) | <a id="repo-zemingl-maskless"></a>未确认<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 未确认 | 从首帧掩码向后跟踪视频中的物体，示例也展示了目标丢失。 | [实现 · 2026-12-29](https://github.com/ZemingL/Maskless/blob/306994860edf42668151c2e1e3fcf6d4d14b67cc/kernel_readable.py)<br>—<br>[出处](https://github.com/ZemingL/Maskless/blob/306994860edf42668151c2e1e3fcf6d4d14b67cc/README.md) |
| [AfonsoZhang/tiny-shift-mnist](https://github.com/AfonsoZhang/tiny-shift-mnist) | <a id="repo-afonsozhang-tiny-shift-mnist"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 未确认 | 检查字符位置改变后的识别表现。 | [分析 · 2026-12-28](https://github.com/AfonsoZhang/tiny-shift-mnist/blob/3f66dd0da03ea89e794d63ccc451dd8254df0601/README.md)<br>MIT |

<a id="selection"></a>

### 过拟合、退步与评测缺口

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [Quriosity-agent/articles](https://github.com/Quriosity-agent/articles) | <a id="repo-quriosity-agent-articles"></a>提及 HL<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 通过图像分类逐例对照，分析同一修改怎样修复一批样本又破坏另一批。 | [报告 · 2026-12-30](https://github.com/Quriosity-agent/articles/blob/6f2062b034f5e7c07d6019329649f27c27f93653/2026-12-29/2026-12-29-heuristic-learning-code-as-model-en.md)<br>—<br>[出处](https://github.com/Quriosity-agent/articles/blob/6f2062b034f5e7c07d6019329649f27c27f93653/2026-12-29/2026-12-29-heuristic-learning-code-as-model-en.md#L14) |
| [xisen-w/hl-imagenet](https://github.com/xisen-w/hl-imagenet) | <a id="repo-xisen-w-hl-imagenet"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 据报不用神经网络 | Tiny ImageNet 规则分类实验，第二阶段报告了增加规则后的训练与验证落差。 | [实现 · 2026-05-25](https://github.com/xisen-w/hl-imagenet/blob/64cf016273a511edf1b89a8620b2c9dc996c7b11/docs/phase2/blog.md)<br>—<br>[出处](https://github.com/xisen-w/hl-imagenet/blob/64cf016273a511edf1b89a8620b2c9dc996c7b11/README.md#L1) · [X1](https://x.com/learningPikachu/status/2054186951616397583) · [X2](https://x.com/learningPikachu/status/2054189494207693244) · [X3](https://x.com/learningPikachu/status/2058748470299619503) · [X4](https://x.com/Trinkle23897/status/2058754170241585639) · [X5](https://x.com/learningPikachu/status/2058756052162609601) · [X6](https://x.com/learningPikachu/status/2058756236523262047) |
| [jacksonjp0311-gif/hl-imagenet](https://github.com/jacksonjp0311-gif/hl-imagenet) | <a id="repo-jacksonjp0311-gif-hl-imagenet"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 开发或复用<br>执行 · 据报不用神经网络 | 沿用上游实验的分支，补充归因诊断和未采纳改动的记录。 | [分析 · 2026-05-13](https://github.com/jacksonjp0311-gif/hl-imagenet/tree/f62ac2e5bbf2ce4153bacb7a66639ec0109cb9d5/docs)<br>—<br>[出处](https://github.com/jacksonjp0311-gif/hl-imagenet/blob/f62ac2e5bbf2ce4153bacb7a66639ec0109cb9d5/README.md#L1) · [X1](https://x.com/unifiedenergy11/status/2054197597032546454) · [X2](https://x.com/unifiedenergy11/status/2054537333412712515) |
| [neelTheCoder/tiny-2048](https://github.com/neelTheCoder/tiny-2048) | <a id="repo-neelthecoder-tiny-2048"></a>未确认<br>未确认<br>未确认 | 过程 · 仅核到实现<br>测试 · 作者报告留出<br>执行 · 未确认 | 在源码体积限制下做期望极大搜索。首帖成绩需结合第二批测试阅读。 | [实现 · 2026-12-30](https://github.com/neelTheCoder/tiny-2048/blob/5777d6a9ea489d36350f9353a21442c61d4ba4bc/ITERATIONS.md)<br>MIT<br>[出处](https://github.com/neelTheCoder/tiny-2048/blob/5777d6a9ea489d36350f9353a21442c61d4ba4bc/README.md) · [X1](https://x.com/neelahuja123/status/2137975408578482280) · [X2](https://x.com/neelahuja123/status/2137975411904807367) |
| [linnnnCTCT/biology-heuristic-learning](https://github.com/linnnnCTCT/biology-heuristic-learning) | <a id="repo-linnnnctct-biology-heuristic-learning"></a>以 HL 命名<br>程序改写<br>智能体改写 | 过程 · 改版记录<br>测试 · 作者报告留出<br>执行 · 含拟合组件 | 作者报告相对先验有所改进，与两种选定传统方法对照时，留出集差值区间均跨零。 | [分析 · 2026-12-28](https://github.com/linnnnCTCT/biology-heuristic-learning/blob/29072141902464a2109daa930ab849e5d4ace10b/METHOD.md)<br>—<br>[出处](https://github.com/linnnnCTCT/biology-heuristic-learning/blob/29072141902464a2109daa930ab849e5d4ace10b/METHOD.md#L3) |
| [jamessfbay/PERFIT-Bench](https://github.com/jamessfbay/PERFIT-Bench) | <a id="repo-jamessfbay-perfit-bench"></a>局部采用 HL<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 开发或复用<br>执行 · 未确认 | 配对检索回放复用了公开结果。报告记录了退步案例，吞吐量也未达到目标。 | [分析 · 2026-12-30](https://github.com/jamessfbay/PERFIT-Bench/blob/d2b908f6b4226a6aa1ddeea865a2b4a931ac28e3/HEURISTIC_LOOP.md)<br>—<br>[出处](https://github.com/jamessfbay/PERFIT-Bench/blob/d2b908f6b4226a6aa1ddeea865a2b4a931ac28e3/README.md#L10) |
| [Sqaard/HSA-Heuristic-System-Analyst](https://github.com/Sqaard/HSA-Heuristic-System-Analyst) | <a id="repo-sqaard-hsa-heuristic-system-analyst"></a>局部采用 HL<br>程序改写<br>流程设计 | 过程 · 协议<br>测试 · 未确认<br>执行 · 未确认 | 这份分析区分提出规则改动、核验证据与训练。改动提议仍需评估才能确认收益。 | [分析 · 2026-06-22](https://github.com/Sqaard/HSA-Heuristic-System-Analyst/tree/b0656b7fae9e7456f42b17eeb6e93c16c4d9217b/data)<br>—<br>[出处](https://github.com/Sqaard/HSA-Heuristic-System-Analyst/blob/b0656b7fae9e7456f42b17eeb6e93c16c4d9217b/README.md#L12) |
| [immanuelstarlinger/mnist-48](https://github.com/immanuelstarlinger/mnist-48) | <a id="repo-immanuelstarlinger-mnist-48"></a>未确认<br>对照或资料<br>不适用 | 过程 · 不适用<br>测试 · 未确认<br>执行 · 不适用 | 在专用解释器下区分修复的错误和新引入的错误。 | [分析 · 2026-12-29](https://github.com/immanuelstarlinger/mnist-48/blob/4c9afd925292fd194309ad90676ca66156e6971a/README.md)<br>— |

<a id="retired"></a>

### 已替换的方法与失效来源

| 仓库 | 用词 · 改动 · 闭环 | 证据 | 看什么 | 版本 · 许可 · 来源 |
| --- | --- | --- | --- | --- |
| [tonyzhu163/robodojo-hl](EVIDENCE.md#robodojo) （不可访问） | <a id="repo-tonyzhu163-robodojo-hl"></a>以 HL 命名<br>程序改写<br>证据不全 | 过程 · 有流程说明<br>测试 · 开发或复用<br>执行 · 未确认 | 历史记录。同一策略的开发集为 65/126，验证集汇总为 47/126。复查时原仓库返回 404。 | [历史记录](EVIDENCE.md#robodojo)<br>—<br>[结果复算](EVIDENCE.md#zh) |
| [Br0kenSmi1e/gristmill-heuristics](https://github.com/Br0kenSmi1e/gristmill-heuristics) | <a id="repo-br0kensmi1e-gristmill-heuristics"></a>曾采用 HL<br>程序改写<br>证据不全 | 过程 · 改版记录<br>测试 · 未确认<br>执行 · 未确认 | 编译器项目保留了较早的启发式学习实验和失败记录。 | [实现 · 2026-11-04](https://github.com/Br0kenSmi1e/gristmill-heuristics/tree/473e094fd9f1cd432edcb5ba5d37fafc7a91ff87/archive)<br>—<br>[出处](https://github.com/Br0kenSmi1e/gristmill-heuristics/blob/473e094fd9f1cd432edcb5ba5d37fafc7a91ff87/README.md#L31) |
| [zhudongming/embodex](https://github.com/zhudongming/embodex) | <a id="repo-zhudongming-embodex"></a>曾采用 HL<br>未确认<br>未确认 | 过程 · 未确认<br>测试 · 不适用<br>执行 · 不适用 | 历史记录，作者说明 2026 年 5 月已替换先前的 HL 工作流。 | [报告 · 2026-05-12](https://github.com/zhudongming/embodex/blob/a0eed00542f5c062e559361d8fe0c212fbe2f9b5/README.md)<br>—<br>[出处](https://github.com/zhudongming/embodex/blob/a0eed00542f5c062e559361d8fe0c212fbe2f9b5/README.md#L83) |

[↑ 返回首页目录](../README.zh-CN.md#projects)

<a id="topics"></a>

## 按原领域筛选

按原来的领域重新查找同一批记录。点击仓库名定位上方对应的证据行。

<a id="origins"></a>

**源头工作与参考环境 · 4**

- [Trinkle23897/learning-beyond-gradients](#repo-trinkle23897-learning-beyond-gradients) · [Trinkle23897/beating-neural-nets](#repo-trinkle23897-beating-neural-nets) · [sail-sg/envpool](#repo-sail-sg-envpool)
- [unitreerobotics/unitree_dex5s_pen_spin](#repo-unitreerobotics-unitree-dex5s-pen-spin)

**双臂操作与五任务挑战 · 20**

- [brian-muen/2265](#repo-brian-muen-2265) · [HaochenZhao/myjepa](#repo-haochenzhao-myjepa) · [ziangit/5kb-robot](#repo-ziangit-5kb-robot)
- [CoreSheep/trinkle](#repo-coresheep-trinkle) · [gaoypeng/gaoypeng.github.io](#repo-gaoypeng-gaoypeng-github-io) · [copula-lab/intact-zero-hl](#repo-copula-lab-intact-zero-hl)
- [LinghaoChan/code2jepa](#repo-linghaochan-code2jepa) · [HHFBM/jepa-hl](#repo-hhfbm-jepa-hl) · [ZhiyaoWen999/intact-zero-5kb](#repo-zhiyaowen999-intact-zero-5kb)
- [LIHUA919/piper-heuristics](#repo-lihua919-piper-heuristics) · [hrm-666/heuristic-piper](#repo-hrm-666-heuristic-piper) · [PzMNo1/solved-jepa-4plus1-hl](#repo-pzmno1-solved-jepa-4plus1-hl)
- [jiayaoqijia/jepa-rgb](#repo-jiayaoqijia-jepa-rgb) · [KenWuqianghao/jepa-letters](#repo-kenwuqianghao-jepa-letters) · [DrErwin/heuristic-jepa-3d](#repo-drerwin-heuristic-jepa-3d)
- [YasinOlin/five-demos-mujoco](#repo-yasinolin-five-demos-mujoco) · [yokipan77-gif/heuristic-learning-practice](#repo-yokipan77-gif-heuristic-learning-practice) · [allen-yi-95/code-solve-jepa](#repo-allen-yi-95-code-solve-jepa)
- [zirui/evocode](#repo-zirui-evocode) · [yuefengw/airpods-499b](#repo-yuefengw-airpods-499b)

**机器人程序、仿真与真机 · 30**

- [YolandaXZhu/ARISE-harness](#repo-yolandaxzhu-arise-harness) · [YolandaXZhu/agentic-data-curation](#repo-yolandaxzhu-agentic-data-curation) · [graph-robots/agentic-self-learning](#repo-graph-robots-agentic-self-learning)
- [graph-robots/graph-as-policy](#repo-graph-robots-graph-as-policy) · [BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit](#repo-berkeleyautomation-berkeley-agentic-robotics-toolkit) · [NVlabs/ENPIRE](#repo-nvlabs-enpire)
- [google-research/x-as-policies](#repo-google-research-x-as-policies) · [Jianghanxiao/PixelCodePolicy](#repo-jianghanxiao-pixelcodepolicy) · [yusenthebot/GraspByCode](#repo-yusenthebot-graspbycode)
- [ForthgoerGa/AgenDexGrasp](#repo-forthgoerga-agendexgrasp) · [tonyzhu163/robodojo-hl](#repo-tonyzhu163-robodojo-hl) · [WeiminWu2000/RUA-Rule](#repo-weiminwu2000-rua-rule)
- [ZhongYeah1/aloha-fold-and-box](#repo-zhongyeah1-aloha-fold-and-box) · [smith-nathanh/fold-by-code](#repo-smith-nathanh-fold-by-code) · [DongzheZheng/world-models-as-unit-tests](#repo-dongzhezheng-world-models-as-unit-tests)
- [study-overflow/Robotics-Final-HeuristicAirhockey](#repo-study-overflow-robotics-final-heuristicairhockey) · [meiotoufa/tiny-return](#repo-meiotoufa-tiny-return) · [FVL-Repo/TouchMem](#repo-fvl-repo-touchmem)
- [etmcode-bit/etmcode-bit.github.io](#repo-etmcode-bit-etmcode-bit-github-io) · [hzyjerry/robotics-at-home-2x2](#repo-hzyjerry-robotics-at-home-2x2) · [XuyangZz/xuyangZz.github.io](#repo-xuyangzz-xuyangzz-github-io)
- [shimamooo/ENPIRE-so101](#repo-shimamooo-enpire-so101) · [ehehee/push-alphabet](#repo-ehehee-push-alphabet) · [JaxonZhu/PixelCodePolicy](#repo-jaxonzhu-pixelcodepolicy)
- [graph-robots/open-robot-skills](#repo-graph-robots-open-robot-skills) · [robosimstudio/robosimstudio](#repo-robosimstudio-robosimstudio) · [RUA-RSI/RUA-RSI](#repo-rua-rsi-rua-rsi)
- [roboterax/Fast-RUA](#repo-roboterax-fast-rua) · [RoboAgentLab/RoboAgentLab](#repo-roboagentlab-roboagentlab) · [google-research/google-research](#repo-google-research-google-research)

**灵巧手、步态与运动控制 · 21**

- [ImDipsy/heuristic-hands](#repo-imdipsy-heuristic-hands) · [DavidLXu/revo3-heuristic-learning](#repo-davidlxu-revo3-heuristic-learning) · [DavidLXu/g1-heuristic-learning](#repo-davidlxu-g1-heuristic-learning)
- [ArtificialZeng/PenRehearsal](#repo-artificialzeng-penrehearsal) · [abenoharukas/dex-piano](#repo-abenoharukas-dex-piano) · [MineSunshineone/elf3-heuristic-learning](#repo-minesunshineone-elf3-heuristic-learning)
- [skywalkertzh/agent-humanoid-retargeter](#repo-skywalkertzh-agent-humanoid-retargeter) · [fxxie2/cbwbt_blog](#repo-fxxie2-cbwbt-blog) · [ottoctrl/zero-nn-humanoid](#repo-ottoctrl-zero-nn-humanoid)
- [ljding94/backflip-hl](#repo-ljding94-backflip-hl) · [fangchenantek/mujoco-highwire](#repo-fangchenantek-mujoco-highwire) · [ziangit/beating-driving-nns-with-1kb](#repo-ziangit-beating-driving-nns-with-1kb)
- [Mozilla2004/Genesis-Robot-HL-Repro](#repo-mozilla2004-genesis-robot-hl-repro) · [amar3012005/g1-harness](#repo-amar3012005-g1-harness) · [my-rice/acta-agentic-control](#repo-my-rice-acta-agentic-control)
- [ArtificialZeng/ReLink](#repo-artificialzeng-relink) · [gcgarychen25/can-you-kick-like-ronaldo](#repo-gcgarychen25-can-you-kick-like-ronaldo) · [AlanLiangC/AL_Walker](#repo-alanliangc-al-walker)
- [mengchongxi/co-retargeting](#repo-mengchongxi-co-retargeting) · [Huy-Quang-Dao/codeTrack](#repo-huy-quang-dao-codetrack) · [eureka-research/Eureka](#repo-eureka-research-eureka)

**评测、审计与失败分析 · 17**

- [EZfan/hl-policy-audit](#repo-ezfan-hl-policy-audit) · [koriyoshi2041/heuristic-learning-experiments](#repo-koriyoshi2041-heuristic-learning-experiments) · [Linzwcs/EvoPolicyGym](#repo-linzwcs-evopolicygym)
- [benchflow-ai/GenesisBench](#repo-benchflow-ai-genesisbench) · [THU-CST-SAST/AAArena](#repo-thu-cst-sast-aaarena) · [reinainblood/RoboSWE-ADAPT](#repo-reinainblood-roboswe-adapt)
- [mll-lab-nu/embodied-first-exam](#repo-mll-lab-nu-embodied-first-exam) · [mll-lab-nu/embodied-olympics](#repo-mll-lab-nu-embodied-olympics) · [semioz/kinetic-gym](#repo-semioz-kinetic-gym)
- [namespace-ERI/AutonomousOptimizationArena-TrackA](#repo-namespace-eri-autonomousoptimizationarena-tracka) · [Harzva/CodeModels](#repo-harzva-codemodels) · [shangliy/code-as-model-bench](#repo-shangliy-code-as-model-bench)
- [yks23/How-Far-Can-Heuristic-Learning-Go](#repo-yks23-how-far-can-heuristic-learning-go) · [Quriosity-agent/articles](#repo-quriosity-agent-articles) · [Chrisbryan17/pen-spin-robustness-evaluation](#repo-chrisbryan17-pen-spin-robustness-evaluation)
- [xwzhang221/RUA-Arena](#repo-xwzhang221-rua-arena) · [RLinf/RUABench](#repo-rlinf-ruabench)

**视觉、生成与图形学 · 15**

- [xisen-w/hl-imagenet](#repo-xisen-w-hl-imagenet) · [jacksonjp0311-gif/hl-imagenet](#repo-jacksonjp0311-gif-hl-imagenet) · [shentonyan/heuristic-learning-imagenet](#repo-shentonyan-heuristic-learning-imagenet)
- [dangxingyu/few-shot-imagenet](#repo-dangxingyu-few-shot-imagenet) · [ChannelMinusOne/cat-or-elephant](#repo-channelminusone-cat-or-elephant) · [ZemingL/Maskless](#repo-zemingl-maskless)
- [XiaobenLi00/tiny-face-landmarks](#repo-xiaobenli00-tiny-face-landmarks) · [SnowingFox/flashface-numpy](#repo-snowingfox-flashface-numpy) · [YesianRohn/ocr-without-neural-nets](#repo-yesianrohn-ocr-without-neural-nets)
- [ArtificialZeng/InkMatch](#repo-artificialzeng-inkmatch) · [a-little-hoof/beating-neural-nets-in-generation](#repo-a-little-hoof-beating-neural-nets-in-generation) · [henry123-boy/heuristic-code-field](#repo-henry123-boy-heuristic-code-field)
- [Trinkle23897/Computational-Graphics-THU-2018](#repo-trinkle23897-computational-graphics-thu-2018) · [CoreSheep/MNIST-Under-1KB-Without-Neural-Nets](#repo-coresheep-mnist-under-1kb-without-neural-nets) · [jiangyinzuo/code-golf](#repo-jiangyinzuo-code-golf)

**语言、音频与文档处理 · 13**

- [Saidgurbuz/table-extract-hl](#repo-saidgurbuz-table-extract-hl) · [sragnarsson/pdf2epub-hl](#repo-sragnarsson-pdf2epub-hl) · [lyra-one/hl-webxtract](#repo-lyra-one-hl-webxtract)
- [SaladDay/heuristic-nlp](#repo-saladday-heuristic-nlp) · [krisgale34/micro-langid](#repo-krisgale34-micro-langid) · [qianlihuang/hl-lm](#repo-qianlihuang-hl-lm)
- [Zhuohao-Li/hl-agi](#repo-zhuohao-li-hl-agi) · [swagshaw/kws-without-neural-nets](#repo-swagshaw-kws-without-neural-nets) · [nickfast2025/AlgoDig](#repo-nickfast2025-algodig)
- [LIHUA919/tiny-vad-hl](#repo-lihua919-tiny-vad-hl) · [huggingface/pybot](#repo-huggingface-pybot) · [Mahdikalantari555/Blooduck](#repo-mahdikalantari555-blooduck)
- [shanec7825/project-shijing](#repo-shanec7825-project-shijing)

**游戏、谜题与推理 · 23**

- [zpjbtdjm/pong-heuristic-learning](#repo-zpjbtdjm-pong-heuristic-learning) · [Hchnr/XiangqiHL](#repo-hchnr-xiangqihl) · [carpenter-h/ARC-HL](#repo-carpenter-h-arc-hl)
- [Mininglamp-AI/polyphony-arc-3](#repo-mininglamp-ai-polyphony-arc-3) · [hushicai/heuristic-learning-snake](#repo-hushicai-heuristic-learning-snake) · [Mrchen116/snake-arena-hl-trainer](#repo-mrchen116-snake-arena-hl-trainer)
- [ChesterHsieh/Always_try_to_learn](#repo-chesterhsieh-always-try-to-learn) · [Luoject/software_as_llm](#repo-luoject-software-as-llm) · [devfun-org/poker-arena-starter-kit](#repo-devfun-org-poker-arena-starter-kit)
- [chchiuleroy/doudizhu-hl](#repo-chchiuleroy-doudizhu-hl) · [chchiuleroy/thirteen-poker](#repo-chchiuleroy-thirteen-poker) · [chchiuleroy/darkchess_npc-with-hl](#repo-chchiuleroy-darkchess-npc-with-hl)
- [chchiuleroy/pachislot_mali_by_hl_design](#repo-chchiuleroy-pachislot-mali-by-hl-design) · [evancbarnett/orbit-wars](#repo-evancbarnett-orbit-wars) · [neelTheCoder/tiny-2048](#repo-neelthecoder-tiny-2048)
- [muto404/1-byte-rock-paper-scissors](#repo-muto404-1-byte-rock-paper-scissors) · [chinaflowdev/blind-cube-robot](#repo-chinaflowdev-blind-cube-robot) · [SakanaAI/drq](#repo-sakanaai-drq)
- [Lawnsonic/lawnsonic-poker-agent](#repo-lawnsonic-lawnsonic-poker-agent) · [LolExile/arenadev_poker](#repo-lolexile-arenadev-poker) · [travelfromfuture/poker-bot](#repo-travelfromfuture-poker-bot)
- [AndyLongest/TetrisAiLab](#repo-andylongest-tetrisailab) · [rndmcnlly/xorex-fx](#repo-rndmcnlly-xorex-fx)

<a id="science"></a>

**科学计算、表格预测与优化 · 13**

- [DonsetPG/fluid-heuristic-learning](#repo-donsetpg-fluid-heuristic-learning) · [LZF1111/hl-rsi-bubble-column](#repo-lzf1111-hl-rsi-bubble-column) · [JGong-CatenaryGong/beating-schnet-without-neural-nets](#repo-jgong-catenarygong-beating-schnet-without-neural-nets)
- [NJUAgent/Heuristic-Learning-Tabular](#repo-njuagent-heuristic-learning-tabular) · [linnnnCTCT/biology-heuristic-learning](#repo-linnnnctct-biology-heuristic-learning) · [MPU-Li-OmicsLab/medical-heuristic-learning](#repo-mpu-li-omicslab-medical-heuristic-learning)
- [ZeroDevi1/HL-ECG](#repo-zerodevi1-hl-ecg) · [Open-SSI/life.zip](#repo-open-ssi-life-zip) · [chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-wit…](#repo-chchiuleroy-bayesian-gmm-wind-power-forecasting-with-heuristic-learning-sequential-bayesian-inference)
- [chchiuleroy/Random_fatigue_limit-full_baysian_infer…](#repo-chchiuleroy-random-fatigue-limit-full-baysian-inference-data-augmentation-heuristic-learning) · [LucianoXu/AI4SMT](#repo-lucianoxu-ai4smt) · [nico-koltermann/LitCEoH](#repo-nico-koltermann-litceoh)
- [google-deepmind/funsearch](#repo-google-deepmind-funsearch)

<a id="tools"></a>

**智能体迭代与开发工具 · 26**

- [zzzeal2026/heuristic-learning-loop](#repo-zzzeal2026-heuristic-learning-loop) · [nittygritty-zzy/heuristic-learning-kit](#repo-nittygritty-zzy-heuristic-learning-kit) · [zgdllt/heuristic-learning-plugin](#repo-zgdllt-heuristic-learning-plugin)
- [sragnarsson/hl-template](#repo-sragnarsson-hl-template) · [wonderful-0803/hl-framework](#repo-wonderful-0803-hl-framework) · [Beckettsapere824/program-space](#repo-beckettsapere824-program-space)
- [StefanRohringer/loopback-hl](#repo-stefanrohringer-loopback-hl) · [yzhu319/outer_loop](#repo-yzhu319-outer-loop) · [SMU-DIGA/drsi-anything-programme](#repo-smu-diga-drsi-anything-programme)
- [scaling-group/escher-loop](#repo-scaling-group-escher-loop) · [vastaq/heuristic-eval](#repo-vastaq-heuristic-eval) · [rrrKK318/mini_hl_lab](#repo-rrrkk318-mini-hl-lab)
- [felixlark/heuristic-learning](#repo-felixlark-heuristic-learning) · [wangleye/skillmentor](#repo-wangleye-skillmentor) · [timwhitez/harness-evolver](#repo-timwhitez-harness-evolver)
- [LiuChaoXD/LBG](#repo-liuchaoxd-lbg) · [yellowstonely/weight-free-adapt](#repo-yellowstonely-weight-free-adapt) · [Ki-Seki/jev-heuristic-adapter](#repo-ki-seki-jev-heuristic-adapter)
- [MessyLab/Workflow-Learning-Agent-Runtime](#repo-messylab-workflow-learning-agent-runtime) · [nightwhite/noesis](#repo-nightwhite-noesis) · [KE7/helix](#repo-ke7-helix)
- [CUHKSZzxy/Infra-Skills](#repo-cuhkszzxy-infra-skills) · [luckyxinggo/GEPASE](#repo-luckyxinggo-gepase) · [glangzh/self-improving-agent-v](#repo-glangzh-self-improving-agent-v)
- [MineDojo/Voyager](#repo-minedojo-voyager) · [FeiLiu36/EoH](#repo-feiliu36-eoh)

<a id="applications"></a>

**研究工具与其他应用 · 17**

- [JerryLi1218/paper-heuristic-system](#repo-jerryli1218-paper-heuristic-system) · [AMAPVOICE/GrowLoop](#repo-amapvoice-growloop) · [jamessfbay/PERFIT-Bench](#repo-jamessfbay-perfit-bench)
- [EpsilonHQ/hl-log-compiler](#repo-epsilonhq-hl-log-compiler) · [misdolicc/archive-classifier](#repo-misdolicc-archive-classifier) · [s010mn/AtmaPlot](#repo-s010mn-atmaplot)
- [Br0kenSmi1e/gristmill-heuristics](#repo-br0kensmi1e-gristmill-heuristics) · [Jnnndjjsnxbhhunheng/PlaybookMate](#repo-jnnndjjsnxbhhunheng-playbookmate) · [timmyyuan/heuris](#repo-timmyyuan-heuris)
- [zcs366/ita](#repo-zcs366-ita) · [ZiAngGu1/product-to-patent-heuristic-learning](#repo-zianggu1-product-to-patent-heuristic-learning) · [geneweng/heuristic](#repo-geneweng-heuristic)
- [toddwyl/hl-quant](#repo-toddwyl-hl-quant) · [Ivis4ml/LBG-Agent](#repo-ivis4ml-lbg-agent) · [API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL](#repo-api-capital-hello-crystal-heuristic-learning-over-crystalrl)
- [Sqaard/HSA-Heuristic-System-Analyst](#repo-sqaard-hsa-heuristic-system-analyst) · [memovai/mimiclaw](#repo-memovai-mimiclaw)

**短程序及其衍生实现 · 54**

- [jphilleo/mnist-golf-1000](#repo-jphilleo-mnist-golf-1000) · [joedzado/smallest-mnist](#repo-joedzado-smallest-mnist) · [ynishi2014/tiny-mnist-exe](#repo-ynishi2014-tiny-mnist-exe)
- [paperpaper886/CellGolf](#repo-paperpaper886-cellgolf) · [Kane1440/ByteDigits](#repo-kane1440-bytedigits) · [KantoYamamoto/mnist-lab](#repo-kantoyamamoto-mnist-lab)
- [KantoYamamoto/swift-neo-mnist](#repo-kantoyamamoto-swift-neo-mnist) · [KantoYamamoto/DigitPad](#repo-kantoyamamoto-digitpad) · [mattn/go-neo-mnist](#repo-mattn-go-neo-mnist)
- [CodeWithBehnam/mnist-154-mlx](#repo-codewithbehnam-mnist-154-mlx) · [mikepapadim/tiny-digits](#repo-mikepapadim-tiny-digits) · [vukvukovich/mnist-binary](#repo-vukvukovich-mnist-binary)
- [Paulander/mnist-146](#repo-paulander-mnist-146) · [SanderGi/MNIST-Golf](#repo-sandergi-mnist-golf) · [dh50110/mnist-byte-golf](#repo-dh50110-mnist-byte-golf)
- [S0ME2/MNIST_142](#repo-s0me2-mnist-142) · [S0ME2/MNIST_146](#repo-s0me2-mnist-146) · [ajanraj/mnist](#repo-ajanraj-mnist)
- [jolle-ag/ink-mnist](#repo-jolle-ag-ink-mnist) · [paul-tian/mnist-154](#repo-paul-tian-mnist-154) · [joe10897/Crumbforge](#repo-joe10897-crumbforge)
- [AfonsoZhang/tiny-shift-mnist](#repo-afonsozhang-tiny-shift-mnist) · [catethos/ftlc-mnist](#repo-catethos-ftlc-mnist) · [andreasparaskeva/peak398](#repo-andreasparaskeva-peak398)
- [ubiubi18/thales-digits](#repo-ubiubi18-thales-digits) · [Bozu1206/mnist-golf](#repo-bozu1206-mnist-golf) · [Bruce-391/tiny-mnist-lab](#repo-bruce-391-tiny-mnist-lab)
- [Vincentqyw/small-mnist](#repo-vincentqyw-small-mnist) · [0xAm1r/digit-lab](#repo-0xam1r-digit-lab) · [fjqz177/mnist-golf-lab](#repo-fjqz177-mnist-golf-lab)
- [imprasukjain/Tiny-ML](#repo-imprasukjain-tiny-ml) · [ishii4290-gif/MNIST_test](#repo-ishii4290-gif-mnist-test) · [paznip/mnist-golf-web-tweet](#repo-paznip-mnist-golf-web-tweet)
- [ntuaha/shortest_minst_research](#repo-ntuaha-shortest-minst-research) · [elcronos/byte-sized-classifiers](#repo-elcronos-byte-sized-classifiers) · [elcronos/numpy-minis](#repo-elcronos-numpy-minis)
- [DavidGarson/fashion-mnist-bytes](#repo-davidgarson-fashion-mnist-bytes) · [Biolyene/StrokeOCR](#repo-biolyene-strokeocr) · [stantheman0128/chinese-digit-golf](#repo-stantheman0128-chinese-digit-golf)
- [tsuyoshi-otake/kana-power-context](#repo-tsuyoshi-otake-kana-power-context) · [xvhuan/TinyAZ](#repo-xvhuan-tinyaz) · [01554/overflow618byte_shougi_ev](#repo-01554-overflow618byte-shougi-ev)
- [samheutmaker/micro-ml](#repo-samheutmaker-micro-ml) · [anxkhn/tiny-ml](#repo-anxkhn-tiny-ml) · [Galaxy-ghost/tiny-afib](#repo-galaxy-ghost-tiny-afib)
- [byin-cwi/pico-tts-687](#repo-byin-cwi-pico-tts-687) · [problemindustries/lossy-memory](#repo-problemindustries-lossy-memory) · [superabe/micro-emg2pose](#repo-superabe-micro-emg2pose)
- [immanuelstarlinger/mnist-78-jelly](#repo-immanuelstarlinger-mnist-78-jelly) · [immanuelstarlinger/mnist-548](#repo-immanuelstarlinger-mnist-548) · [immanuelstarlinger/mnist-48](#repo-immanuelstarlinger-mnist-48)
- [immanuelstarlinger/mnist-628](#repo-immanuelstarlinger-mnist-628) · [AngadBasandrai/mnist-85](#repo-angadbasandrai-mnist-85) · [Pankaj3112/mnist-79](#repo-pankaj3112-mnist-79)

<a id="indexes"></a>

**其他专题清单 · 10**

- [LV-Robotics-Lab/awesome-heuristic-learning](#repo-lv-robotics-lab-awesome-heuristic-learning) · [Ryanhu2001/awesome-heuristic-learning](#repo-ryanhu2001-awesome-heuristic-learning) · [guozihang/awesome-heuristic-learning](#repo-guozihang-awesome-heuristic-learning)
- [lyra-one/awesome-heuristic-learning](#repo-lyra-one-awesome-heuristic-learning) · [qianjinhao/awesome-hl-experiments](#repo-qianjinhao-awesome-hl-experiments) · [Tesla-SHT/awesome-solved-jepa](#repo-tesla-sht-awesome-solved-jepa)
- [paperpaper886/mnist-byte-golf-bench](#repo-paperpaper886-mnist-byte-golf-bench) · [liuxjerry/awesome-frontier-models-as-robot-policies](#repo-liuxjerry-awesome-frontier-models-as-robot-policies) · [OpenDCAI/Coding2Anything](#repo-opendcai-coding2anything)
- [acensia/awesome-physical-harness](#repo-acensia-awesome-physical-harness)

<a id="limited"></a>

**发布预告与边界案例 · 8**

- [CaiZongyuan/speech-runtime](#repo-caizongyuan-speech-runtime) · [pochenai/jepa](#repo-pochenai-jepa) · [wxqdoit/Cognia](#repo-wxqdoit-cognia)
- [wendinggao/proofs-without-neural-nets](#repo-wendinggao-proofs-without-neural-nets) · [UM-ARM-Lab/wisp](#repo-um-arm-lab-wisp) · [silencelamb/VibeKernel](#repo-silencelamb-vibekernel)
- [zhudongming/embodex](#repo-zhudongming-embodex) · [RikiyaT/lm_understand-logs](#repo-rikiyat-lm-understand-logs)
