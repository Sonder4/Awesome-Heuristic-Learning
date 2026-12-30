"""Build the English and Chinese Markdown index from reviewed UTF-8 CSV files."""
from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

from compare_rua import SOURCES, source_url
from taxonomy import FOCI, HOLDOUT, LOOPS, NAMED, RUNTIME, SECTIONS, TESTS, TRACES, UPDATES, USAGE

ROOT = Path(__file__).resolve().parents[1]
TOPICS = {
    "origins": ("Original work and reference environments", "源头工作与参考环境"),
    "manipulation": ("Dual-arm manipulation and the five-task challenge", "双臂操作与五任务挑战"),
    "robotics": ("Robot programs, simulation and real hardware", "机器人程序、仿真与真机"),
    "control": ("Dexterous hands, locomotion and control", "灵巧手、步态与运动控制"),
    "evaluation": ("Benchmarks, audits and failure analysis", "评测、审计与失败分析"),
    "vision": ("Vision, generation and graphics", "视觉、生成与图形学"),
    "language": ("Language, audio and document processing", "语言、音频与文档处理"),
    "games": ("Games, puzzles and reasoning", "游戏、谜题与推理"),
    "science": ("Science, tabular prediction and optimization", "科学计算、表格预测与优化"),
    "tools": ("Agent loops and development tools", "智能体迭代与开发工具"),
    "applications": ("Research and applied systems", "研究工具与其他应用"),
    "compact": ("Compact programs and derivatives", "短程序及其衍生实现"),
    "indexes": ("Other curated collections", "其他专题清单"),
    "limited": ("Announcements and boundary cases", "发布预告与边界案例"),
}
TYPES = {
    "code": ("Code", "实现"), "tool": ("Tool", "工具"), "report": ("Report", "报告"),
    "protocol": ("Protocol", "协议"), "plan": ("Planned", "待发布"),
    "audit": ("Audit", "分析"), "baseline": ("Baseline", "基线"), "list": ("List", "清单"),
}
RELATIONS = {
    "hl": ("Explicit HL", "明确提及 HL"),
    "response": ("Follow-up", "关联实验"),
    "related": ("Related", "相邻方向"),
    "index": ("Index", "资料清单"),
}
KINDS = {
    "test": ("Results", "结果"), "context": ("Context", "背景"), "caveat": ("Caveat", "限制"),
    "critique": ("Critique", "质疑"), "correction": ("Correction", "更正"),
    "source": ("Source", "材料"), "release": ("Release", "发布"), "demo": ("Demo", "展示"),
    "challenge": ("Challenge", "挑战"), "roundup": ("Roundup", "汇总"), "method": ("Method", "方法"),
    "baseline": ("Baseline", "基线"), "lead": ("Lead", "线索"),
}
PREFIX = "https://github.com/"


def load(name):
    with (ROOT / f"data/{name}.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    for n, row in enumerate(rows, start=2):
        check(None not in row and None not in row.values(), f"Column count at {name}:{n}")
        for value in row.values():
            check(value == value.strip() and "\n" not in value, f"Whitespace at {name}:{n}")
            check(not value.startswith(("=", "+", "-", "@")), f"Unsafe CSV cell at {name}:{n}")
    return rows


def check(ok, error):
    if not ok:
        raise ValueError(error)


def day(s):
    return datetime.strptime(s, "%Y-%m-%d").date()


def post_id(row):
    return row["url"].rsplit("/", 1)[-1]


def validate(projects, posts, papers, queries, checks):
    repos = {p["repo"]: p for p in projects}
    check(len({p.lower() for p in repos}) == len(projects), "Duplicate repo")
    ids = {x["arxiv"] for x in papers}
    check(len(ids) == len(papers), "Duplicate arXiv identifier")
    for x in papers:
        check(re.fullmatch(r"[0-9]{4}\.[0-9]{4,5}", x["arxiv"]) and x["title"], x)
    for p in projects:
        k = p["repo"]
        check(re.fullmatch(r"[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+", k) and ".." not in k, k)
        check(p["topic"] in TOPICS and p["artifact"] in TYPES and p["relation"] in RELATIONS, k)
        check((p["relation"] == "index") == (p["artifact"] == "list"), k)
        check(not p["arxiv"] or p["arxiv"] in ids, k)
        check(p["description"] and p["description_zh"], k)
        day(p["checked"])
        if p["commit"]:
            check(re.fullmatch("(?:[a-f0-9]{40}|[a-f0-9]{64})", p["commit"]), k)
            check(p["entry_type"] in ("tree", "blob") and p["entry"] and ".." not in p["entry"] and not p["entry"].startswith("/"), k)
            check(day(p["commit_date"]) <= day(p["checked"]), k)
        else:
            check(p["artifact"] == "plan" and not any(p[a] for a in ("entry", "entry_type", "commit_date")), k)
    check(len(set(map(post_id, posts))) == len(posts), "Duplicate status ID")
    for p in posts:
        check(re.fullmatch(r"https://x\.com/\w{1,15}/status/\d{16,20}", p["url"]), p["url"])
        check(p["topic"] in TOPICS and p["kind"] in KINDS, p)
        check(not p["repo"] or p["repo"] in repos, p)
        check(p["summary"] and p["summary_zh"] and p["project"], p)
        ts = ((int(post_id(p)) >> 22) + 1288834974657) / 1000
        check(datetime.fromtimestamp(ts, timezone.utc).date() == day(p["date_utc"]) <= day(p["checked"]), p)
    check(len({(q["query"], q["type"], q["utc"]) for q in queries}) == len(queries), "Duplicate query")
    for q in queries:
        check(q["type"] in ("code", "repositories") and q["query"], q)
        check(0 <= int(q["unique_repositories"]) <= int(q["search_total"]), q)
        datetime.strptime(q["utc"], "%Y-%m-%dT%H:%M:%SZ")
    check(len({(x["repo"], x["path"]) for x in checks}) == len(checks), "Duplicate check")
    for x in checks:
        check(x["repo"] in repos and x["commit"] == repos[x["repo"]]["commit"], x)
        check(re.fullmatch("[a-f0-9]{64}", x["sha256"]) and int(x["size"]) > 0, x)
    counted = {x["repo"] for x in checks}
    check(counted == {r["repo"] for r in projects if r["evaluation"] in {"paired", "recount"}},
          "Recount labels must match the evidence manifest")
    validate_taxonomy(projects, posts, papers)


def format_text(value):
    return value.replace("&", "&amp;").replace("|", "&#124;").replace("<", "&lt;").replace(">", "&gt;").replace("[", "&#91;").replace("]", "&#93;")


def repo_name(k):
    owner, name = k.split("/")
    if len(name) > 48:
        name = name[:39].rstrip("-_") + "…"
    return format_text(f"{owner}/{name}")


def entry_url(p):
    return PREFIX + p["repo"] + "/" + p["entry_type"] + "/" + p["commit"] + "/" + quote(p["entry"])


# Only the section between these markers is generated. The editorial text stays hand-written.
DIRECTORY_START = "<!-- projects:start -->"
DIRECTORY_END = "<!-- projects:end -->"

# Clear names for monorepos, personal sites and especially long slugs.
DISPLAY_NAMES = {
    "Trinkle23897/learning-beyond-gradients": "Learning Beyond Gradients",
    "Trinkle23897/beating-neural-nets": "Beating Neural Nets with Code",
    "CoreSheep/trinkle": "Trinkle",
    "HHFBM/jepa-hl": "JEPA-HL",
    "gaoypeng/gaoypeng.github.io": "Five on CPU",
    "YolandaXZhu/ARISE-harness": "ARISE Harness",
    "google-research/x-as-policies": "X-Harness",
    "etmcode-bit/etmcode-bit.github.io": "Embodied Turing Machines",
    "XuyangZz/xuyangZz.github.io": "SO-101 sim-to-real",
    "Quriosity-agent/articles": "Image classifier analysis",
    "ImDipsy/heuristic-hands": "Heuristic Hands",
    "tonyzhu163/robodojo-hl": "RoboDojo HL",
    "BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit": "Berkeley Agentic Robotics Toolkit",
    "study-overflow/Robotics-Final-HeuristicAirhockey": "Heuristic Air Hockey",
    "namespace-ERI/AutonomousOptimizationArena-TrackA": "Autonomous Optimization Arena",
    "yks23/How-Far-Can-Heuristic-Learning-Go": "How Far Can HL Go?",
    "a-little-hoof/beating-neural-nets-in-generation": "Image generation with code",
    "CoreSheep/MNIST-Under-1KB-Without-Neural-Nets": "MNIST under 1 KB",
    "JGong-CatenaryGong/beating-schnet-without-neural-nets": "QM9 energy prediction",
    "chchiuleroy/Bayesian-GMM-Wind-Power-Forecasting-with-Heuristic-Learning-Sequential-Bayesian-Inference": "Wind power forecasting",
    "chchiuleroy/Random_fatigue_limit-full_baysian_inference-data_augmentation-heuristic_learning": "Fatigue limit inference",
    "ZiAngGu1/product-to-patent-heuristic-learning": "Product-to-patent HL",
    "API-Capital/Hello-Crystal-Heuristic-Learning-over-CrystalRL": "Hello Crystal",
    "liuxjerry/awesome-frontier-models-as-robot-policies": "Frontier Models as Robot Policies",
    "geneweng/heuristic": "Fraud detection",
    "Chrisbryan17/pen-spin-robustness-evaluation": "Pen spinning robustness",
    "UM-ARM-Lab/wisp": "WISP",
    "google-research/google-research": "Code as Policies",
    "RikiyaT/lm_understand-logs": "Sparks of Weight Space Programming",
    "google-deepmind/funsearch": "FunSearch",
    "WeiminWu2000/RUA-Rule": "RUA-Rule (RuleRUA)",
    "SakanaAI/drq": "Digital Red Queen",
    "Jianghanxiao/PixelCodePolicy": "Pixel Code Policy",
    "graph-robots/agentic-self-learning": "Agentic Self-Learning",
    "sail-sg/envpool": "EnvPool",
    "shanec7825/project-shijing": "Project Shijing",
}

# The repository home pages below cover multiple projects. Add the relevant file too.
DEEP_LINKS = {
    "gaoypeng/gaoypeng.github.io", "XuyangZz/xuyangZz.github.io",
    "Quriosity-agent/articles", "memovai/mimiclaw", "google-research/google-research",
    "RoboAgentLab/RoboAgentLab",
}


def unlinked_demos(posts):
    """Reuse the leads page's definition of one public demo group."""
    groups = defaultdict(list)
    for row in sorted(posts, key=lambda x: int(post_id(x))):
        if not row["repo"]:
            key = row["topic"], row["url"].split("/")[3]
            groups[key].append(row)
    result = {}
    for key, rows in groups.items():
        first = next((p for p in rows if p["kind"] in {"demo", "test", "lead", "release"}), None)
        if first:
            result[key] = (first, rows)
    return result


def validate_taxonomy(projects, posts, papers):
    fields = {
        "usage": USAGE, "update": UPDATES, "loop": LOOPS, "trace": TRACES,
        "evaluation": TESTS, "holdout": HOLDOUT, "runtime": RUNTIME, "availability": {"public", "unavailable"},
    }
    check(list(FOCI) == list(SECTIONS), "Section and focus lists disagree")
    groups = [f for sub in FOCI.values() for f in sub]
    check(len(set(groups)) == len(groups) and not set(groups) & set(SECTIONS), "Duplicate focus anchor")
    check({r["section"] for r in projects} == set(SECTIONS), "Empty or unexpected primary section")
    check(len({repo_anchor(p) for p in projects}) == len(projects), "Duplicate project fragment")
    statuses = {post_id(p): p["repo"] for p in posts}
    for r in posts + papers:
        check(r["section"] in SECTIONS, r)
    for r in projects:
        k, section, usage = r["repo"], r["section"], r["usage"]
        check(r["focus"] in FOCI[section], f"{k} focus belongs to a different section")
        for field, labels in fields.items():
            check(r[field] in labels, f"{k} unknown {field} label")
        if section == "explicit":
            check(usage in NAMED and r["artifact"] != "plan", f"{k} has no current HL attribution")
        if section == "history":
            check(usage == "prior", f"{k} needs a historical source")
        if r["artifact"] == "plan":
            check(r["loop"] == r["trace"] == "unconfirmed", f"{k} is still a plan")
            check(r["holdout"] == "na" and r["evaluation"] == "none", f"{k} needs a published test")
        if r["artifact"] == "list":
            check(usage == "index" and r["loop"] == "na", f"{k} is a collection")
        if r["loop"] == "documented":
            check(r["trace"] in {"records", "process"} and r["update"] in {"program", "system", "search", "hybrid", "reward"},
                  f"{k} requires a documented agent revision")
        basis = r["basis"]
        check(bool(basis) == bool(r["commit"] and available(r)), f"{k} evidence availability mismatch")
        if basis.startswith("x/"):
            check(statuses.get(basis[2:]) == k, f"{k} missing X source")
        elif basis:
            check(re.fullmatch(r"[\w./ -]+(?:#L[1-9]\d*(?:-L[1-9]\d*)?)?", basis)
                  and ".." not in basis and not basis.startswith("/"), f"{k} invalid source path")
        if not available(r):
            check(section == "limits" and r["commit"], f"Missing historical metadata for {k}")


def available(row):
    return row["availability"] == "public"


def repo_anchor(p):
    return "repo-" + re.sub(r"[^a-z0-9]+", "-", p["repo"].casefold()).strip("-")


def missing_url(p):
    if p["repo"] == "tonyzhu163/robodojo-hl":
        return "EVIDENCE.md#robodojo"
    return "METHOD.md"


def basis_url(p):
    source, _, line = p["basis"].partition("#")
    url = f"{PREFIX}{p['repo']}/blob/{p['commit']}/{quote(source)}"
    return url + ("#" + line if line else "")


def grouped(rows, key):
    groups = defaultdict(list)
    for r in rows:
        groups[r[key]].append(r)
    return groups


def by_subsection(projects):
    # A paper's initial release year can differ substantially from a code commit.
    groups = grouped(projects, "focus")
    early = ["google-research/google-research", "MineDojo/Voyager", "google-deepmind/funsearch",
             "FeiLiu36/EoH", "nico-koltermann/LitCEoH", "SakanaAI/drq", "scaling-group/escher-loop"]
    order = {k: i for i, k in enumerate(early)}
    for f in FOCI["history"]:
        groups[f].sort(key=lambda row: order.get(row["repo"], len(order)))
    return groups


def nav_sections(rows, lang):
    groups = grouped(rows, "section")
    return " · ".join(f"[{n:02d} {label[lang]} ({len(groups[s])})](#{s})"
                      for n, (s, label) in enumerate(SECTIONS.items(), 1) if groups[s])


def bullets(items, limit=4):
    return ["- " + " · ".join(items[i:i + limit]) for i in range(0, len(items), limit)] + [""]


def table(head):
    return ["| " + " | ".join(head) + " |", "| " + " | ".join(["---"] * len(head)) + " |"]


def anchor(name):
    return f'<a id="{name}"></a>'


def section_title(key, lang):
    return f"{list(SECTIONS).index(key) + 1:02d} · {SECTIONS[key][lang]}"


def same_name_links(projects, cn):
    slugs = Counter(p["repo"].split("/")[1].casefold() for p in projects)

    def direct(p):
        owner, slug = p["repo"].split("/")
        name = f"{owner}/{slug}" if slugs[slug.casefold()] > 1 else DISPLAY_NAMES.get(p["repo"], slug)
        label = format_text(name)
        if not available(p):
            label += "（原仓库不可访问）" if cn else " (source unavailable)"
            return f"[{label}](docs/{missing_url(p)})"
        result = f"[{label}]({PREFIX}{p['repo']})"
        if p["repo"] in DEEP_LINKS:
            result += " ([" + ("项目文件" if cn else "file") + f"]({entry_url(p)}))"
        if p["artifact"] in ("report", "plan", "protocol", "baseline", "list"):
            result += f" ({TYPES[p['artifact']][int(cn)]})"
        return result

    return direct


# Historical README fragments that are no longer section headings.
ALIASES = {
    "origins": "essays", "indexes": "collections", "tools": "frameworks",
    "science": "science-hl", "applications": "applications-hl", "limited": "plans",
}


def homepage_directory(cn, projects, posts, papers, checks):
    """Build the nine primary groups, one direct link per public repository."""
    def tr(en, zh):
        return zh if cn else en

    lang = int(cn)
    suffix = ".zh-CN" if cn else ""
    detail = f"docs/projects{suffix}.md"
    title = f"docs/papers{suffix}.md"
    thesis = "docs/TAXONOMY.md" + ("#zh" if cn else "")
    public = sum(available(p) for p in projects)
    history = len(projects) - public
    named = sum(p["usage"] in NAMED for p in projects)
    documented = sum(p["loop"] == "documented" for p in projects)
    both = sum(p["usage"] in NAMED and p["loop"] == "documented" for p in projects)
    in_explicit = sum(p["section"] == "explicit" and p["loop"] == "documented" for p in projects)
    plans = sum(p["artifact"] == "plan" for p in projects)
    when = max(r["checked"] for r in projects + posts)
    direct = same_name_links(projects, cn)
    by_focus = by_subsection(projects)
    demos = unlinked_demos(posts)
    out = [DIRECTORY_START, "", anchor("projects"), "",
           tr("## Browse by question", "## 按研究问题浏览"), "",
           tr(f"**{when} UTC** · [{len(projects)} repository records](data/projects.csv) · **{public} public** · {history} unavailable · "
              f"[{len(posts)} X posts and replies](data/posts.csv) · [{len(papers)} arXiv papers](data/papers.csv) · [{len(checks)} evidence files](data/checks.csv)",
              f"**{when} UTC** · [共 {len(projects)} 条仓库记录](data/projects.csv)，其中 **{public} 个公开可访问**，{history} 个仅保留历史记录。"
              f"[{len(posts)} 条 X 帖子及回复](data/posts.csv) · [{len(papers)} 篇 arXiv 论文](data/papers.csv) · [{len(checks)} 份复算记录](data/checks.csv)"), "",
           tr(f"Each repository is counted once. Follow a name to GitHub or a count to its evidence. "
              f"Across sections, [{named} records use HL terminology](docs/hl{suffix}.md) and [{documented} describe agent revisions](docs/loops{suffix}.md). "
              f"[{both} satisfy both criteria](docs/loops{suffix}.md#both). The total includes {plans} planned releases.",
              f"每条记录只归入一个主类。点项目名直达 GitHub，点数量查证据。跨类筛选有 [{named} 条采用 HL 名称](docs/hl{suffix}.md) 和 "
              f"[{documented} 条有智能体改写说明](docs/loops{suffix}.md)，[其中 {both} 条同时满足两项](docs/loops{suffix}.md#both)。总数内含 {plans} 条待发布的工作。"), ""]
    out += table(tr(["Section", "Reading guide", "Records"], ["分类", "阅读线索", "记录数"]))
    totals = Counter(p["section"] for p in projects)
    for key, info in SECTIONS.items():
        out.append(f"| [{section_title(key, lang)}](#{key}) | {info[lang + 2]} | [{totals[key]}]({detail}#{key}) |")
    out += ["", tr(f"[All projects]({detail}) · [Filter by subject]({detail}#topics) · [X posts](docs/posts{suffix}.md) · "
                  f"[{len(demos)} unmatched demos](#demos) · [Papers]({title}) · [Classification rules]({thesis})",
                  f"[逐项证据]({detail}) · [按原领域筛选]({detail}#topics) · [X 原帖](docs/posts{suffix}.md) · "
                  f"[{len(demos)} 组待匹配演示](#demos) · [论文]({title}) · [分类判据]({thesis})"), ""]

    notes = {
        "foundations": tr(
            "Start with [Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/) "
            "([post](https://x.com/Trinkle23897/status/2052596837547495549)) and [Beating Neural Nets with Code](https://trinkle23897.github.io/beating-neural-nets/) "
            "([post](https://x.com/Trinkle23897/status/2136741783677829219)). The maintained system can include code, diagnostics and memory.",
            "从 [Learning Beyond Gradients](https://trinkle23897.github.io/learning-beyond-gradients/)（[原帖](https://x.com/Trinkle23897/status/2052596837547495549)）和 "
            "[Beating Neural Nets with Code](https://trinkle23897.github.io/beating-neural-nets/)（[原帖](https://x.com/Trinkle23897/status/2136741783677829219)）读起。"
            "智能体维护的系统可以包含代码、诊断工具与记忆。"),
        "history": tr(
            "Follow [PIRL](https://proceedings.mlr.press/v80/verma18a.html) from program policies to [Act-Observe-Rewrite](https://arxiv.org/abs/2603.04466) "
            "and its between-trial controller rewrites. [Eureka](#reward) also predates the essay. We retain the original terminology.",
            "从 [PIRL](https://proceedings.mlr.press/v80/verma18a.html) 的程序策略到 [Act-Observe-Rewrite](https://arxiv.org/abs/2603.04466) 的跨试验控制器改写。"
            "[Eureka](#reward) 也早于 HL 原文。历史工作保留作者原称。"),
        "explicit": tr(
            f"Of the projects listed here, [{in_explicit} also describe agent revisions](docs/loops{suffix}.md#explicit). The [full HL name index](docs/hl{suffix}.md) also covers projects filed under robotics, neural networks and other sections.",
            f"本类有 [{in_explicit} 条同时描述了智能体改写](docs/loops{suffix}.md#explicit)。另见[完整 HL 用词名录](docs/hl{suffix}.md)，涵盖归入机器人、神经网络等其他主类的项目。"),
        "related": tr(
            "Check who proposes a change and whether selection can alter a program or only its constants. The final group includes narrower uses of the same words.",
            "先看谁提出改动，再看搜索能改变程序结构还是只能调现有常数。最后一组也收录同名但更新范围较窄的例子。"),
        "robotics": tr(
            f"[Robot-use agents](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html) can write a program, use a trained model or refine skills. "
            f"[Compare stages]({thesis}) · [Two RUA lists](docs/rua{suffix}.md) · [RUA](#rua) · [Policy code](#policies) · [Skill evolution](#skills) · [Simulation](#real2sim) · [Hardware](#hardware) · [Two arms](#manipulation) · [Control](#control) · [Benchmarks](#robot-eval)",
            f"[RUA](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html) 可以编写程序、调用训练好的模型或迭代技能。"
            f"[分阶段对照]({thesis}) · [两份 RUA 清单交叉核对](docs/rua{suffix}.md) · [RUA 项目](#rua) · [代码策略](#policies) · [技能演化](#skills) · [仿真](#real2sim) · [真机](#hardware) · [双臂](#manipulation) · [控制](#control) · [基准](#robot-eval)"),
        "neural": tr(
            "In [HyMeS](https://arxiv.org/abs/2608.09410) the agent edits memory code and a trained VLA executes skills. "
            "Contrast that with editing reward functions or writing neural weights directly.",
            "[HyMeS](https://arxiv.org/abs/2608.09410) 让智能体改写记忆管理代码，由训练好的 VLA 执行技能。可与修改奖励函数、直接写入神经权重分别对照。"),
        "community": tr(
            "The [digit challenge](https://x.com/MilesCranmer/status/2137236204248764563) includes many compact variants. "
            "A byte count can include fitted parameters and says little about how the solution was found. [Browse demos on X](#demos).",
            "[数字分类挑战](https://x.com/MilesCranmer/status/2137236204248764563) 衍生了大量短程序。程序字节里也能藏有拟合参数，体积本身无法说明搜索过程。[查看 X 演示](#demos)。"),
        "evaluation": tr(
            "Match the inputs, the budget and the split before comparing success rates. [Seven published-data checks](docs/EVIDENCE.md) · "
            "[How to test a revision](docs/ANALYSIS.md)",
            "比较成功率之前先对齐观测权限、预算和数据划分。[七组公开记录复算](docs/EVIDENCE.md#zh) · [如何检验一次改写](docs/ANALYSIS.md#zh)"),
        "limits": tr(
            "Read the [ImageNet correction](https://x.com/learningPikachu/status/2054186951616397583), [2265 rotation follow-up](https://x.com/brianmuen/status/2138197753528254863) "
            "and [paired pen trials](docs/EVIDENCE.md#pen). Source availability and performance are separate issues.",
            "可先读 [ImageNet 更正](https://x.com/learningPikachu/status/2054186951616397583)、[2265 转角补测](https://x.com/brianmuen/status/2138197753528254863) 和 "
            "[转笔配对复算](docs/EVIDENCE.md#pen)。来源失效与性能退步分开记录。"),
    }
    by_section = grouped(posts, "section")
    paper_counts = Counter(p["section"] for p in papers)
    for s, subgroups in FOCI.items():
        refs = ["[" + tr("Evidence", "逐项证据") + f"]({detail}#{s})"]
        if by_section[s]:
            refs.append(f"[X · {len(by_section[s])}](docs/posts{suffix}.md#{s})")
        if paper_counts[s]:
            refs.append("[" + tr("Papers", "论文") + f" · {paper_counts[s]}]({title}#{s})")
        refs.append("[" + tr("↑ Directory", "↑ 目录") + "](#projects)")
        out += [anchor(s), "", "### " + section_title(s, lang), "", notes[s], "",
                " · ".join(refs), ""]
        for f, label in subgroups.items():
            group = by_focus[f]
            if not group:
                continue
            for alias, target in ALIASES.items():
                if target == f:
                    out += [anchor(alias), ""]
            out += [anchor(f), "", f"**{label[lang]}** · [{len(group)}]({detail}#{f})", ""]
            if f == "rua":
                out += [tr("Also see [RUA-RSI under Real2Sim2Real](#real2sim) and [RUABench and RUA-Arena](#robot-eval).",
                           "另见 [Real2Sim2Real 中的 RUA-RSI](#real2sim) 与 [RUABench、RUA-Arena](#robot-eval)。"), ""]
            if f == "weights":
                out += [tr("Start with [WISP](https://arxiv.org/abs/2612.29333) and [Sparks of Weight-Space Programming](https://rikiyat.github.io/blog/weight-space-programming/). "
                           "Project Shijing is a comparison using corpus statistics.",
                           "可先读 [WISP](https://arxiv.org/abs/2612.29333) 和 [Sparks of Weight-Space Programming](https://rikiyat.github.io/blog/weight-space-programming/)。"
                           "Project Shijing 用语料统计构造权重，作为对照。"), ""]
            if f == "manipulation":
                out += [tr("JEPA often refers to the letters on a table. [Compare nine challenge entries](docs/CHALLENGE.md).",
                           "这里的 JEPA 常指桌面上的四个字母。[对照九份挑战提交](docs/CHALLENGE.md)。"), ""]
            if f == "compact":
                out += [tr("<details><summary>Show all compact implementations</summary>",
                           "<details><summary>展开全部短程序与移植</summary>"), ""]
            out += bullets([direct(p) for p in group])
            if f == "compact":
                out += ["</details>", ""]
        if s == "community":
            out += [anchor("demos"), "", tr("**X demos awaiting a repository match**", "**尚未匹配仓库的 X 演示**"), "",
                    tr(f"[{len(demos)} groups](docs/leads{suffix}.md) by topic and author. These are already included in the X count.",
                       f"按主题和账号归为 [{len(demos)} 组](docs/leads{suffix}.md)，已计入 X 原帖总数。"), ""]
            for topic, label in TOPICS.items():
                links = []
                for (key, author), (r, _) in demos.items():
                    if key == topic:
                        tag = tr(" (lead)", "（线索）") if r["kind"] == "lead" else ""
                        links.append(f"[{format_text(r['project'])} · @{author}]({r['url']}){tag}")
                if links:
                    out += [f"*{label[lang]}*", ""] + bullets(links, 3)
    return "\n".join(out + [DIRECTORY_END])


def update_directory(text, block):
    check(text.count(DIRECTORY_START) == text.count(DIRECTORY_END) == 1, "Invalid README directory markers")
    prefix, _, tail = text.partition(DIRECTORY_START)
    check(DIRECTORY_END in tail, "Reversed README directory markers")
    return prefix + block + tail.partition(DIRECTORY_END)[2]


def document(cn, projects, posts, papers):
    def tr(en, zh):
        return zh if cn else en

    lang = int(cn)
    suffix, other = (".zh-CN", "") if cn else ("", ".zh-CN")
    home = f"../README{suffix}.md"
    dest, xdest = f"projects{suffix}.md", f"posts{suffix}.md"
    guide = "TAXONOMY.md" + ("#zh" if cn else "")
    method = "METHOD.md" + ("#zh" if cn else "")
    by_repo = {r["repo"]: r for r in projects}
    by_id = {post_id(r): r["url"] for r in posts}
    by_focus, xrefs = by_subsection(projects), grouped(posts, "repo")
    xrows, papers_by_id = grouped(posts, "section"), grouped(projects, "arxiv")

    def link(k):
        if not available(by_repo[k]):
            return f"[{repo_name(k)}]({missing_url(by_repo[k])}) " + tr("(unavailable)", "（不可访问）")
        return f"[{repo_name(k)}]({PREFIX}{k})"

    def post_link(p):
        return "[@" + p["url"].split("/")[3] + "](" + p["url"] + ")"

    def basis(p):
        if not p["basis"]:
            return "—"
        source = p["basis"]
        url = by_id[source[2:]] if source.startswith("x/") else basis_url(p)
        return "[" + tr("Source", "出处") + f"]({url})"

    def snapshot(p):
        kind = TYPES[p["artifact"]][lang]
        if not available(p):
            return "[" + tr("Historical record", "历史记录") + f"]({missing_url(p)})"
        return f"[{kind} · {p['commit_date']}]({entry_url(p)})" if p["commit"] else kind

    def title(file, name):
        return [f"# {name}", "", f"[{tr('Home', '首页')}]({home}) · [{tr('中文','English')}]({file}{other}.md) · "
                f"[{tr('GitHub index', 'GitHub 目录')}]({dest}) · [X]({xdest}) · "
                f"[{tr('Papers', '论文')}](papers{suffix}.md) · [{tr('Classification','分类判据')}]({guide}) · "
                f"[{tr('Review method','筛选方法')}]({method})", ""]

    def section_header(s):
        return [anchor(s), "", "## " + section_title(s, lang), ""]

    def question(p):
        return format_text(p["description_zh" if cn else "description"])

    def assessment(p):
        return "<br>".join([tr("Trace · ", "过程 · ") + TRACES[p["trace"]][lang],
                            tr("Split · ", "测试 · ") + HOLDOUT[p["holdout"]][lang],
                            tr("Runtime · ", "执行 · ") + RUNTIME[p["runtime"]][lang]])

    def attribution(p):
        return "<br>".join([USAGE[p["usage"]][lang], UPDATES[p["update"]][lang], LOOPS[p["loop"]][lang]])

    def project_row(p):
        k, aid = p["repo"], p["arxiv"]
        lic = p["license_id"] if p["license_id"] not in ("", "NOASSERTION") else "—"
        refs = [f"[arXiv](https://arxiv.org/abs/{aid})"] if aid else []
        related = sorted(xrefs[k], key=lambda x: (x["kind"] not in ("release","demo"), int(post_id(x))))
        refs.extend(f"[X{n}]({r['url']})" for n,r in enumerate(related,1))
        if p["basis"] and p["basis"] != p["entry"] and not p["basis"].startswith("x/"):
            refs.insert(0, basis(p))
        if p["evaluation"] in {"paired", "recount"}:
            ref = "EVIDENCE.md" + ("#zh" if cn else "")
            refs.insert(0, f"[{TESTS[p['evaluation']][lang]}]({ref})")
        sources = f"{snapshot(p)}<br>{lic}" + ("<br>" + " · ".join(refs) if refs else "")
        return f"| {link(k)} | {anchor(repo_anchor(p))}{attribution(p)} | {assessment(p)} | {question(p)} | {sources} |"

    a = title("projects", tr("Project evidence by research question", "按研究问题查项目证据"))
    a += [tr(f"**{len(projects)} records.** Read the second column from top to bottom for author terminology, the object changed and the evidence of a coding-agent loop. "
             "The third covers revision history, test splits and runtime neural dependencies. Recounts are linked in the last column. An unconfirmed field is an open question.",
             f"**共 {len(projects)} 条。** 第二列从上到下依次为作者用词、修改对象和智能体改写证据。第三列依次列出版本记录、测试划分与执行时的神经网络依赖。复算链接见最后一列。“未确认”代表材料不足。"), "",
          tr("Names open the repository. The dated link pins the inspected artifact. Source points to a supporting file or author post. An HL label in the GitHub description is weaker evidence and may change. "
             "License metadata is advisory. An author split alone cannot show independent verification.",
             "项目名直达仓库，日期链接固定到所查材料，出处指向辅助文件或作者帖子。“简介称 HL”依据可变的 GitHub 简介，证据较弱。许可标识仅供参考。作者分集不保证独立验证。"), "",
          tr(f"[Author terminology](hl{suffix}.md) · [Agent revisions](loops{suffix}.md) · [Subject view](#topics) · [Unmatched demos](leads{suffix}.md)",
             f"[作者用词](hl{suffix}.md) · [智能体改写](loops{suffix}.md) · [领域视图](#topics) · [待匹配演示](leads{suffix}.md)"),
          "", nav_sections(projects, lang), ""]
    for s, subgroups in FOCI.items():
        a += section_header(s)
        a += [" · ".join(f"[{name[lang]} ({len(by_focus[f])})](#{f})"
                         for f, name in subgroups.items() if by_focus[f]), ""]
        for f, label in subgroups.items():
            group = by_focus[f]
            if not group:
                continue
            a += [anchor(f), "", "### " + label[lang], ""]
            if f == "manipulation":
                a += [tr("JEPA often refers to the letters on a table. [Compare observation access and scoring](CHALLENGE.md).",
                         "这里的 JEPA 常指桌面上的四个字母。[对照观测权限与计分方式](CHALLENGE.md)。"), ""]
            a += table(tr(["Repository", "Naming · change · loop", "Evidence", "What to inspect", "Snapshot · license · sources"],
                          ["仓库", "用词 · 改动 · 闭环", "证据", "看什么", "版本 · 许可 · 来源"]))
            a += [project_row(p) for p in group] + [""]
        a += [tr(f"[↑ Home directory]({home}#projects)", f"[↑ 返回首页目录]({home}#projects)"), ""]

    a += [anchor("topics"), "", tr("## By original subject", "## 按原领域筛选"), "",
          tr("These links open the exact record above. Each repository also has a primary section.",
             "按原来的领域重新查找同一批记录。点击仓库名定位上方对应的证据行。"), ""]
    anchors = set(SECTIONS) | {f for groups in FOCI.values() for f in groups}
    for topic, topic_rows in grouped(projects, "topic").items():
        if topic not in anchors:
            a += [anchor(topic), ""]
        refs = [f"[{repo_name(p['repo'])}](#{repo_anchor(p)})" for p in topic_rows]
        a += [f"**{TOPICS[topic][lang]} · {len(topic_rows)}**", ""] + bullets(refs, 3)

    b = title("posts", tr("X posts and replies", "X 帖子与回复"))
    accounts = len({x["url"].split("/")[3].lower() for x in posts})
    b += [tr(f"{len(posts)} distinct status IDs from {accounts} accounts. Author links open original posts. Dates are UTC. "
             "A reply that qualifies or corrects a result appears in section 09 even if the linked project has a different home.",
             f"共 {len(posts)} 个不同帖号，来自 {accounts} 个账号。点击作者跳到原帖，日期按 UTC。质疑、限制或更正归入第 09 类，仓库可以在另一类。"), "",
          tr("The original review checked handle and ID against X’s public oEmbed service. Availability may change. A repository can be a comparator or a project site. "
             "A dash indicates no confirmed match or no applicable repository. A lead needs further evidence.",
             "首次收录时已通过 X 官方公开嵌入接口核对账号和帖号，可见性可能变化。仓库可为对照或项目页。横线表示未确认或不适用。线索仍待核实。"), "",
          tr(f"[Browse demos awaiting a match](leads{suffix}.md) · [Subject index](#topics)",
             f"[待匹配仓库的演示与实验](leads{suffix}.md) · [按原领域查找](#topics)"), "",
          nav_sections(posts, lang), ""]
    for s in SECTIONS:
        if not xrows[s]:
            continue
        b += section_header(s)
        b += table(tr(["UTC", "Original", "Role", "Project and evidence", "GitHub"],
                      ["UTC 日期", "原帖", "类型", "项目与证据", "GitHub"]))
        for p in sorted(xrows[s], key=lambda r: (r["repo"] or "~",r["url"].split("/")[3].lower(),int(post_id(r)))):
            name = format_text(p["project"])
            summary = format_text(p["summary_zh" if cn else "summary"])
            repo = link(p["repo"]) if p["repo"] else "—"
            b.append(f"| {p['date_utc']} | {post_link(p)} | {KINDS[p['kind']][lang]} | {anchor('post-' + post_id(p))}**{name}** · {summary} | {repo} |")
        b += [""]
    b += [anchor("topics"), "", tr("## Threads by subject", "## 按原领域查找帖子"), ""]
    for t, rows in grouped(posts, "topic").items():
        if not xrows.get(t):
            b += [anchor(t), ""]
        refs = [f"[{format_text(p['project'])}](#post-{post_id(p)})" for p in rows]
        b += [f"**{TOPICS[t][lang]} · {len(rows)}**", ""] + bullets(refs, 3)

    c = title("papers", tr("Research papers", "论文索引"))
    c += [tr(f"{len(papers)} arXiv records. The identifier opens the authors, abstract and version history. Each paper is listed once by its main contribution. "
             "Links can lead to tools or research sites. A dash means no linked repository here.",
             f"共 {len(papers)} 篇 arXiv 论文。编号指向摘要、作者和版本记录。按主要贡献各列一次。关联材料可为配套工具或项目页，横线表示本索引尚未匹配仓库。"), "",
          tr("Other historical sources include [PIRL](https://proceedings.mlr.press/v80/verma18a.html) and [FunSearch](https://doi.org/10.1038/s41586-023-06924-6).",
             "另见历史来源 [PIRL](https://proceedings.mlr.press/v80/verma18a.html) 与 [FunSearch](https://doi.org/10.1038/s41586-023-06924-6)。"),
          "", nav_sections(papers, lang), ""]
    groups = grouped(papers, "section")
    for s in SECTIONS:
        if not groups[s]:
            continue
        c += section_header(s)
        c += table(tr(["arXiv", "Paper", "Linked resources"], ["arXiv", "论文", "关联材料"]))
        for p in sorted(groups[s], key=lambda x:x["arxiv"], reverse=s != "history"):
            aid = p["arxiv"]
            links = "<br>".join(link(r["repo"]) for r in papers_by_id[aid]) or "—"
            c.append(f"| [{aid}](https://arxiv.org/abs/{aid}) | {format_text(p['title'])} | {links} |")
        c += [""]


    leads = unlinked_demos(posts)
    lead_page = title("leads", tr("Demos awaiting a repository match", "待匹配仓库的演示与实验"))
    lead_page += [tr(f"Grouped by topic and author, these {len(leads)} threads and author groups point to demonstrations, tests or tentative leads. A post may include source text even if a repository was not located. Related replies appear next to it.",
                     f"按主题和账号汇总为 {len(leads)} 组，含演示、测试及尚待确认的线索。有些原帖直接给出程序片段。未匹配到仓库不代表作者没有公开代码，相关回复一并列出。"),
                  "", tr("These are a subset of the X index. They do not add to the repository or post totals. Use [the contribution guide](../CONTRIBUTING.md) to suggest a matching source.",
                         "这些条目取自 X 索引，不计入额外仓库或帖子。发现对应的一手仓库时，欢迎[补充链接](../CONTRIBUTING.md)。")]
    for topic in TOPICS:
        rows = [v for k,v in leads.items() if k[0] == topic]
        if not rows:
            continue
        lead_page += ["", "## " + TOPICS[topic][lang]]
        lead_page += table(tr(["Original", "Project", "Evidence", "Other posts"],
                              ["原帖", "项目", "已有证据", "同主题补充"]))
        for p, related in rows:
            summary = format_text(p["summary_zh" if cn else "summary"])
            name = format_text(p["project"])
            if p["kind"] == "lead":
                name += tr(" (unconfirmed)", "（线索）")
            refs = " · ".join(f"[{KINDS[r['kind']][lang]}]({r['url']})" for r in related if r != p)
            lead_page.append(f"| {post_link(p)} | {name} | {summary} | {refs or '—'} |")
    explicit = [p for p in projects if p["usage"] in NAMED]
    loops = [p for p in projects if p["loop"] == "documented"]
    shared = sum(p["loop"] == "documented" for p in explicit)
    core = title("hl", tr("Where authors use the HL name", "哪些工作采用了 HL 这个名称"))
    core += [tr(f"**{len(explicit)} records** across all sections, including components, proposals and description-only attributions. "
                f"Of these, {shared} also appear in [the agent revision register](loops{suffix}.md). "
                "A citation, inherited README or acronym by itself is insufficient. A project can explicitly use the expression for a different update rule.",
                f"跨九类共 **{len(explicit)} 条**，含局部采用、计划及仅有仓库简介说明的情况。"
                f"其中 {shared} 条也在[智能体改写名录](loops{suffix}.md)中。单纯引用、继承上游说明或只有缩写均不足以入选。使用同一名称的工作可能采用不同的更新方法。"), ""]
    mechanism = title("loops", tr("Projects describing a coding-agent revision", "有编程智能体改写说明的项目"))
    mechanism += [tr(f"**{len(loops)} records** identify an editable program or skill, an agent that changes it and feedback used for that change. "
                      f"{shared} also appear in [the author terminology register](hl{suffix}.md). "
                      "This conservative reading list admits process descriptions. It does not certify performance, an uninterrupted audit trail or a novel method.",
                      f"**{len(loops)} 条**材料中能指明编程智能体、被改写的程序或技能，以及用于这次改写的反馈。"
                      f"其中 {shared} 条也在[作者用词名录](hl{suffix}.md)中。该名录接受有具体流程说明的材料，无法据此证明性能、完整审计链或方法首创。"),
                  "", tr("For a mixed system the label covers only the documented stage. Earlier work can use the same mechanism. "
                         "The broader register also covers proposals, partial evidence and comparisons.",
                         "对混合系统，标签只适用于已记录的环节。较早的研究可能有相近机制。完整目录还保留流程设计、部分证据与对照。"), ""]
    for view, rows in [(core, explicit), (mechanism, loops)]:
        view += [nav_sections(rows, lang), ""]
        by_section = grouped(rows, "section")
        for s in SECTIONS:
            if not by_section[s]:
                continue
            view += section_header(s)
            view += table(tr(["Project", "Naming · change · loop", "Evidence", "What to inspect", "Sources"],
                             ["项目", "用词 · 改动 · 闭环", "证据", "看什么", "来源"]))
            view += [project_row(p) for p in by_section[s]] + [""]
    mechanism += [anchor("both"), "", tr("## Also named HL by the authors", "## 同时有 HL 用词和智能体改写说明"), "",
                  tr(f"These {shared} links point to records above. The evidence can cover just one branch.",
                     f"下列 {shared} 条均链接到上方对应记录。证据可仅覆盖其中一个分支。"), ""]
    mechanism += bullets([f"[{repo_name(p['repo'])}](#{repo_anchor(p)})" for p in loops if p["usage"] in NAMED], 3)
    core += [tr("## By release type", "## 按发布材料查找"), ""]
    for kind, rows in grouped(explicit, "artifact").items():
        refs = [f"[{repo_name(p['repo'])}](#{repo_anchor(p)})" for p in rows]
        core += [anchor(kind), "", f"**{TYPES[kind][lang]} · {len(rows)}**", ""] + bullets(refs, 3)
    rua = title("rua", tr("Where this index overlaps two RUA reading lists", "与两份 RUA 清单的交叉核对"))
    matches = load("rua")
    check(len({r["repo"] for r in matches}) == len(matches), "Duplicate RUA association")
    check(all(r["repo"] in by_repo and any(r[s] for s in SOURCES)
              and all(not r[s] or re.fullmatch(r"[1-9]\d*", r[s]) for s in SOURCES) for r in matches),
          "Invalid RUA association")
    counts = [sum(bool(r[s]) for r in matches) for s in SOURCES]
    common = sum(all(r[k] for k in SOURCES) for r in matches)
    covered = sum(by_repo[r["repo"]]["loop"] == "documented" for r in matches)
    refs = " · ".join(f"[{s} · {SOURCES[s][0]}]({source_url(s)})" for s in SOURCES)
    rua += [refs, "",
            tr(f"**{len(matches)} distinct repositories** appear in this index and at least one of the two frozen RUA lists. "
               f"A links to {counts[0]}, B to {counts[1]}, and {common} appear in both. "
               f"Of the {len(matches)}, {covered} describe an agent revision in at least one stage. This count includes linked components of the same workflow.",
               f"**{len(matches)} 个不同仓库**同时出现在这里和至少一份固定版本的 RUA 清单中。A 命中 {counts[0]} 个，B 命中 {counts[1]} 个，两者共有 {common} 个。"
               f"其中有 {covered} 条记录至少在一个阶段描述了智能体改写。同一流程的不同组件可能分属不同仓库。"), "",
            tr("The match is a link to a repository. It can refer to an environment, benchmark, implementation or reading list. "
               "The two line columns point to the source of each match. In the Google Research monorepo we require the Code as Policies path. "
               "See [boundary cases](" + guide + ") for why a match cannot establish an HL method.",
               "命中只说明清单链接到相同仓库，其中包括环境、基准、实现和资料清单。A、B 两列可定位原文行号。Google Research 大仓库只接受指向 Code as Policies 子目录的链接。"
               f"参见[边界案例]({guide})，不能凭共同收录判定为 HL。"), "",
            tr("Reproduce the match with `python3 scripts/compare_rua.py`. The [manifest](../data/rua.csv) stores line numbers. "
               "The code verifies both source digests and compares canonical names. Neither list defines membership in this index.",
               "运行 `python3 scripts/compare_rua.py` 可核验两份原文的摘要并按仓库名重新匹配。[清单](../data/rua.csv)保留行号。此对照不决定本索引的分类。"), ""]
    rua += table(tr(["Repository", "A", "B", "Section", "Author usage", "Agent revision", "Evidence"],
                    ["仓库", "A", "B", "主类", "作者用词", "改写机制", "依据"]))
    for r in matches:
        p = by_repo[r["repo"]]
        where = " | ".join(f"[L{r[s]}]({source_url(s)}#L{r[s]})" if r[s] else "—" for s in SOURCES)
        section = f"[{section_title(p['section'], lang)}]({dest}#{repo_anchor(p)})"
        rua.append(f"| {link(p['repo'])} | {where} | {section} | {USAGE[p['usage']][lang]} | {LOOPS[p['loop']][lang]} | {basis(p)} |")

    return {dest:a, xdest:b, f"papers{suffix}.md":c, f"leads{suffix}.md":lead_page,
            f"hl{suffix}.md":core, f"loops{suffix}.md":mechanism, f"rua{suffix}.md":rua}


def check_homepages(projects, posts, papers):
    demos = {p["url"] for p, _ in unlinked_demos(posts).values()}
    for suffix in ("", ".zh-CN"):
        page = ROOT / f"README{suffix}.md"
        text = page.read_text(encoding="utf-8")
        block = text.split(DIRECTORY_START)[1].split(DIRECTORY_END)[0]
        direct = re.findall(r"\]\(https://github\.com/([\w.-]+/[\w.-]+)\)", block)
        check(Counter(direct) == Counter(p["repo"] for p in projects if available(p)),
              f"Missing or duplicate direct links in {page.name}")
        check(all(f"]({u})" in block for u in demos), f"Missing demo in {page.name}")
        for key in SECTIONS:
            check(block.count(anchor(key)) == 1, f"Missing section in {page.name} {key}")
        for name in ("projects", "posts", "papers", "checks"):
            check(f"](data/{name}.csv)" in block, f"Missing manifest link in {page.name}")
        for view, rows in (("projects", projects), ("hl", [p for p in projects if p["usage"] in NAMED]),
                           ("loops", [p for p in projects if p["loop"] == "documented"])):
            data = (ROOT / "docs" / f"{view}{suffix}.md").read_text(encoding="utf-8")
            hits = re.findall(r"^\| \[.*?\]\(https://github\.com/([\w.-]+/[\w.-]+)\) \|", data, re.M)
            check(Counter(hits) == Counter(r["repo"] for r in rows if available(r)), f"Invalid {view} coverage")
        for view, rows, url in (("posts", posts, lambda p:p["url"]),
                                ("papers", papers, lambda p:"https://arxiv.org/abs/" + p["arxiv"])):
            data = (ROOT / "docs" / f"{view}{suffix}.md").read_text(encoding="utf-8")
            check(all(data.count(f"]({url(p)})") == 1 for p in rows), f"Invalid {view} coverage")


def check_internal_links():
    """Check all internal files and explicit fragments, including hand-written pages."""
    files = [*ROOT.glob("*.md"), *(ROOT / "docs").glob("*.md")]
    pages = {f: f.read_text(encoding="utf-8") for f in files}
    anchors = {}
    for filename, text in pages.items():
        ids = re.findall(r'<a id="([^"]+)"></a>', text)
        check(len(ids) == len(set(ids)), f"Duplicate anchor in {filename.name}")
        anchors[filename] = set(ids)
    for filename, text in pages.items():
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if target.startswith("https://"):
                continue
            path, _, fragment = target.partition("#")
            dest = (filename.parent / path).resolve() if path else filename
            check(ROOT in dest.parents and dest.is_file(), f"{filename.name} missing {target}")
            if fragment:
                check(fragment in anchors.get(dest, set()), f"{filename.name} missing {target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate without changing files")
    args = parser.parse_args()
    projects, posts, papers, queries, checks = (load(t) for t in ("projects","posts","papers","queries","checks"))
    validate(projects,posts,papers,queries,checks)
    stale = []
    for cn in (False, True):
        path = ROOT / ("README.zh-CN.md" if cn else "README.md")
        old = path.read_text(encoding="utf-8")
        new = update_directory(old, homepage_directory(cn, projects, posts, papers, checks))
        if new != old:
            if args.check:
                stale.append(path.name)
            else:
                path.write_text(new, encoding="utf-8")
        for name, lines in document(cn, projects, posts, papers).items():
            f = ROOT / "docs" / name
            data = ("\n".join(lines).rstrip() + "\n").encode()
            if not f.is_file() or data != f.read_bytes():
                if args.check:
                    stale.append(name)
                else:
                    f.write_bytes(data)
    if stale:
        sys.exit(f"Out of date: {stale}. Run python3 scripts/build.py")
    if args.check:
        check_homepages(projects, posts, papers)
        check_internal_links()
    print(f"{len(projects)} repos, {len(posts)} posts, {len(papers)} papers, {len(queries)} queries, {len(checks)} evidence files.")
    print(dict(Counter(p["section"] for p in projects)))


if __name__ == "__main__":
    main()
