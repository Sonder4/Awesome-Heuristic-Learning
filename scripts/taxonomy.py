"""Editorial categories for the bilingual HL index. Order is the reading order."""

# Values are (English heading, Chinese heading, English guide, Chinese guide).
SECTIONS = {
    "foundations": (
        "Foundations & Definitions", "原始文章、定义与讨论",
        "What does the coding agent keep between trials?",
        "智能体在两次试验之间保留了什么？"),
    "history": (
        "Historical Foundations", "历史技术与前置研究",
        "Which ideas were published before the May 2026 essay?",
        "哪些方法在 2026 年 5 月的原文之前已经出现？"),
    "explicit": (
        "Explicit Heuristic Learning", "明确采用 HL 的工作",
        "Which authors frame their work as HL, and what have they released?",
        "哪些作者明确采用 HL，实际公开了哪些材料？"),
    "related": (
        "Related Methods", "相近方法与对照",
        "How do other approaches search, score and keep revisions?",
        "其他方法如何搜索、评价和保留改动？"),
    "robotics": (
        "HL × Robotics", "HL × 机器人",
        "When does robot feedback change the next program?",
        "哪些反馈会改写下一版机器人程序？"),
    "neural": (
        "HL × Neural Networks", "HL × 神经网络",
        "Does the agent edit code, rewards or model weights?",
        "智能体改动的是程序、奖励函数还是神经网络权重？"),
    "community": (
        "Community Experiments", "社区实验与演示",
        "Which challenges, replications and ports can you inspect?",
        "哪些挑战、复现和移植可以直接查看？"),
    "evaluation": (
        "Benchmarks & Evaluation", "基准、复现与评测",
        "What is measured, on which examples, with what budget?",
        "测量的指标、测试样本与预算分别是什么？"),
    "limits": (
        "Limitations & Negative Results", "局限、反例与负结果",
        "Which changes failed, lost cases or did not transfer?",
        "哪些改动失效、引入退步或未能泛化？"),
}

# Each project has one primary section and a focus inside that section.
FOCI = {
    "foundations": {
        "essays": ("Jiayi Weng’s essays and experiments", "翁家翌的原文与实验"),
        "discussion": ("Tutorials and discussions", "教程与讨论"),
        "collections": ("Reading lists", "专题清单"),
    },
    "history": {
        "early-policies": ("Programs as policies and skills", "程序策略与技能库"),
        "early-search": ("Program search and heuristic evolution", "程序搜索与启发式算法演化"),
    },
    "explicit": {
        "frameworks": ("Coding agents and revision tools", "编程智能体与改写工具"),
        "documents": ("Vision, documents and speech", "视觉、文档与语音"),
        "games-hl": ("Games and puzzles", "游戏与推理"),
        "science-hl": ("Science and optimization", "科学计算与优化"),
        "applications-hl": ("Applications and workflows", "应用与工作流"),
    },
    "related": {
        "search": ("Program search and agent improvement", "程序搜索与智能体自改进"),
        "workflows": ("Workflow, skill and rule editing", "工作流、技能与规则改写"),
        "comparators": ("Constrained search and terminology comparisons", "受限搜索与术语对照"),
    },
    "robotics": {
        "rua": ("Robot-Use Agents", "机器人使用智能体（RUA）"),
        "policies": ("Code as Policies", "代码策略"),
        "skills": ("Robot Skill Evolution", "机器人技能演化"),
        "real2sim": ("Real2Sim2Real and simulation tools", "Real2Sim2Real 与仿真工具"),
        "hardware": ("Real-World Experiments and hardware notes", "真机实验与硬件记录"),
        "manipulation": ("Dual-arm manipulation and the five-task challenge", "双臂操作与五任务挑战"),
        "control": ("Hands, locomotion and control", "灵巧手、步态与运动控制"),
        "robot-lists": ("Robot research collections", "机器人研究清单"),
    },
    "neural": {
        "hybrid": ("Hybrid Learning and learned components", "混合学习与学习型组件"),
        "reward": ("Reward Optimization", "奖励函数优化"),
        "weights": ("Weight-Space Programming", "权重空间编程"),
    },
    "community": {
        "vision": ("Vision and graphics", "视觉与图形学"),
        "language": ("Language, audio and documents", "语言、音频与文档"),
        "games": ("Games and challenges", "游戏与挑战"),
        "other": ("Science and engineering", "科学与工程"),
        "compact": ("Compact programs and ports", "短程序与移植"),
        "extensions": ("Beyond digits", "数字分类的跨任务衍生"),
        "plans": ("Announced or pending work", "预告或待发布工作"),
    },
    "evaluation": {
        "robot-eval": ("Robot-use and embodied benchmarks", "机器人使用与具身基准"),
        "experiment-eval": ("Program, language and game evaluation", "程序、语言与博弈评测"),
        "references": ("Environments, baselines and replication tools", "环境、基线与复现工具"),
    },
    "limits": {
        "transfer": ("Transfer, contact and sensor shifts", "迁移、接触与传感变化"),
        "selection": ("Overfitting, regressions and evaluation gaps", "过拟合、退步与评测缺口"),
        "retired": ("Retired methods and unavailable source material", "已替换的方法与失效来源"),
    },
}

USAGE = {
    "named": ("Uses HL label", "以 HL 命名"),
    "part": ("HL component", "局部采用 HL"),
    "metadata": ("HL in description", "简介称 HL"),
    "mention": ("Mentions HL", "提及 HL"),
    "initials": ("Initials only", "仅见缩写"),
    "past": ("Earlier HL work", "曾采用 HL"),
    "prior": ("Earlier work", "前置工作"),
    "unconfirmed": ("Unconfirmed", "未确认"),
    "index": ("Reading list", "专题清单"),
}
NAMED = {"named", "part", "metadata"}

UPDATES = {
    "program": ("Program edits", "程序改写"),
    "system": ("Skills or workflow", "技能或流程"),
    "search": ("Program search", "程序搜索"),
    "tuning": ("Parameter search", "参数搜索"),
    "hybrid": ("Code + learning", "程序与学习"),
    "weights": ("Direct weight edits", "直接写权重"),
    "reward": ("Reward code", "奖励代码"),
    "training": ("Model training", "模型训练"),
    "unconfirmed": ("Unconfirmed", "未确认"),
    "reference": ("Reference", "对照或资料"),
}

TRACES = {
    "records": ("Revision records", "改版记录"),
    "process": ("Process described", "有流程说明"),
    "implementation": ("Implementation seen", "仅核到实现"),
    "protocol": ("Protocol", "协议"),
    "unconfirmed": ("Unconfirmed", "未确认"),
    "na": ("N/A", "不适用"),
}
HOLDOUT = {
    "reported": ("Author reports split", "作者报告留出"),
    "dev": ("Dev or reused", "开发或复用"),
    "unconfirmed": ("Unconfirmed", "未确认"),
    "na": ("N/A", "不适用"),
}
TESTS = {
    "paired": ("Paired recount", "配对复算"),
    "recount": ("Outcomes recounted", "结果复算"),
    "none": ("No recount here", "未复算"),
}
RUNTIME = {
    "yes": ("NN used", "使用神经网络"),
    "no": ("Reported NN-free", "据报不用神经网络"),
    "fitted": ("Fitted component", "含拟合组件"),
    "varies": ("Varies by path", "路径有别"),
    "unconfirmed": ("Unconfirmed", "未确认"),
    "na": ("N/A", "不适用"),
}

LOOPS = {
    "documented": ("Agent revision", "智能体改写"),
    "partial": ("Partial evidence", "证据不全"),
    "protocol": ("Proposed loop", "流程设计"),
    "manual": ("Manual edits", "人工改写"),
    "different": ("Different update", "其他更新"),
    "unconfirmed": ("Unconfirmed", "未确认"),
    "na": ("N/A", "不适用"),
}
