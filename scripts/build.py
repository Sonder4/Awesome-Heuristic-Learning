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
    "compact": ("Adjacent work on compact programs", "附录 · 短程序及其衍生实现"),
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
        check(re.fullmatch(r"[\w.-]+/[\w.-]+", k) and ".." not in k, k)
        check(p["topic"] in TOPICS and p["artifact"] in TYPES and p["relation"] in RELATIONS, k)
        check((p["relation"] == "index") == (p["artifact"] == "list"), k)
        check(not p["arxiv"] or p["arxiv"] in ids, k)
        check(p["description"] and p["description_zh"], k)
        day(p["checked"])
        if p["commit"]:
            check(re.fullmatch("(?:[a-f0-9]{40}|[a-f0-9]{64})", p["commit"]), k)
            check(p["entry_type"] in ("tree", "blob") and p["entry"] and ".." not in p["entry"], k)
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
    "CoreSheep/lenat": "Lenat",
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
}

# The repository home pages below cover multiple projects. Add the relevant file too.
DEEP_LINKS = {
    "gaoypeng/gaoypeng.github.io", "XuyangZz/xuyangZz.github.io",
    "Quriosity-agent/articles", "memovai/mimiclaw",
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


def homepage_directory(cn, projects, posts):
    """Generate direct repository links in both READMEs from the reviewed data."""
    lang = int(cn)
    suffix = ".zh-CN" if cn else ""
    relation = {key: pair[lang] for key, pair in RELATIONS.items()}
    duplicates = Counter(p["repo"].split("/")[1].casefold() for p in projects)
    counts = Counter(p["topic"] for p in projects)
    xcounts = Counter(p["topic"] for p in posts)
    by_topic = defaultdict(list)
    for p in projects:
        by_topic[p["topic"]].append(p)

    def label(p):
        owner, slug = p["repo"].split("/")
        if duplicates[slug.casefold()] > 1:
            return f"{owner}/{slug}"
        return DISPLAY_NAMES.get(p["repo"], slug)

    def direct(p):
        repo = p["repo"]
        name = format_text(label(p))
        result = f"[{name}]({PREFIX}{repo})"
        if repo in DEEP_LINKS and p["entry"]:
            text = "项目文件" if cn else "file"
            result += f" ([{text}]({entry_url(p)}))"
        if p["artifact"] in ("report", "plan", "protocol", "baseline"):
            result += f" ({TYPES[p['artifact']][lang]})"
        return result

    def links(rows):
        # Keep each line short and usable on mobile, without wide Markdown tables.
        return " · ".join(direct(row) for row in rows)

    notes = {
        "manipulation": (
            "JEPA here often means four letters on a table. [Compare the nine challenge entries](docs/CHALLENGE.md) before comparing scores.",
            "这里的 JEPA 常指桌面上的四个字母。比较分数前，请先看[九份挑战提交的输入和计量差异](docs/CHALLENGE.md)。",
        ),
        "compact": (
            "Ports and short programs follow the [digit challenge](https://x.com/MilesCranmer/status/2137236204248764563). Size alone tells us little about the search process.",
            "这一组追踪[数字分类挑战](https://x.com/MilesCranmer/status/2137236204248764563)与移植。程序很小，本身不能说明智能体如何改进了它。",
        ),
        "limited": (
            "Some projects have only a plan, an old workflow or a paper site. Check the release status before relying on code.",
            "部分条目只有计划、历史记录或论文介绍页，使用前请核对发布状态。",
        ),
    }
    out = [DIRECTORY_START, "", '<a id="projects"></a>', "",
           "## 项目直达" if cn else "## Project directory", "",
           ("点击项目名直接进入 GitHub。专题旁的数字链接到版本、说明和 X 原帖。同名项目保留作者名。"
            if cn else "Select a project name to open its GitHub repository. The counts link to reviewed versions, notes and X posts. Names shared by multiple projects include the owner."), ""]
    nav = [f"[{title[lang]}](#{topic})" for topic, title in TOPICS.items() if counts[topic]]
    demos = unlinked_demos(posts)
    if demos:
        nav.append("[X 演示](#demos)" if cn else "[X demos](#demos)")
    out += [" · ".join(nav), ""]
    relation["hl"] = "HL"
    relation["response"] = "关联实验" if cn else "Follow-ups"
    relation["related"] = "相关项目" if cn else "Related work"
    for topic, title in TOPICS.items():
        group = by_topic[topic]
        if not group:
            continue
        out += [f'<a id="{topic}"></a>', "", f"### {title[lang]}", ""]
        n, m = counts[topic], xcounts[topic]
        refs = [f"[{n}](docs/projects{suffix}.md#{topic}) " + ("份项目说明" if cn else "project notes")]
        if m:
            refs.append(f"[{m}](docs/posts{suffix}.md#{topic}) " + ("条 X 原帖及回复" if cn else ("X post" if m == 1 else "X posts")))
        refs.append("[↑ 目录](#projects)" if cn else "[↑ Topics](#projects)")
        out += [" · ".join(refs), ""]
        if topic in notes:
            out += [notes[topic][lang], ""]
        show_relations = len({p["relation"] for p in group}) > 1
        for tag in RELATIONS:
            rows = [p for p in group if p["relation"] == tag]
            if not rows:
                continue
            if show_relations:
                out += [f"**{relation[tag]}**", ""]
            if topic in ("compact", "indexes"):
                rows.sort(key=lambda row: label(row).casefold())
            for i in range(0, len(rows), 4):
                out.append("- " + links(rows[i:i + 4]))
            out.append("")

    if demos:
        out += ['<a id="demos"></a>', "", "### 尚未匹配仓库的 X 演示" if cn else "### Demos on X", ""]
        out += [(f"按主题和账号汇总为 [{len(demos)} 组演示与线索](docs/leads{suffix}.md)。下方链接直达 X。目前未确认对应的作者仓库。"
                 if cn else f"These [{len(demos)} groups](docs/leads{suffix}.md) have no confirmed author repository. Links go to the original X posts."), ""]
        for topic in TOPICS:
            sources = []
            for (section, author), (p, _) in demos.items():
                if section == topic:
                    status = ("（线索）" if cn else " (lead)") if p["kind"] == "lead" else ""
                    sources.append(f"[{format_text(p['project'])} · @{author}]({p['url']}){status}")
            if sources:
                out += [f"**{TOPICS[topic][lang]}**", ""]
                for i in range(0, len(sources), 3):
                    out.append("- " + " · ".join(sources[i:i + 3]))
                out.append("")
    return "\n".join(out + [DIRECTORY_END])


def update_directory(text, block):
    check(text.count(DIRECTORY_START) == text.count(DIRECTORY_END) == 1, "Invalid README directory markers")
    prefix, _, tail = text.partition(DIRECTORY_START)
    check(DIRECTORY_END in tail, "Reversed README directory markers")
    return prefix + block + tail.partition(DIRECTORY_END)[2]


def document(cn, projects, posts, papers):
    def tr(en, zh):
        return zh if cn else en

    def table(labels):
        return ["", "| " + " | ".join(labels) + " |", "| " + " | ".join(["---"] * len(labels)) + " |"]

    def link(k):
        return f"[{repo_name(k)}]({PREFIX}{k})"

    def post_link(p):
        return "[@" + p["url"].split("/")[3] + "](" + p["url"] + ")"

    lang = int(cn)
    suffix = ".zh-CN" if cn else ""
    other = "" if cn else ".zh-CN"
    home = f"../README{suffix}.md"
    dest = f"projects{suffix}.md"
    xdest = f"posts{suffix}.md"
    prows, xrows, papers_by_id, xrefs = (defaultdict(list) for _ in range(4))
    for row in projects:
        prows[row["topic"]].append(row)
        if row["arxiv"]:
            papers_by_id[row["arxiv"]].append(row["repo"])
    for row in posts:
        xrows[row["topic"]].append(row)
        if row["repo"]:
            xrefs[row["repo"]].append(row)

    def title(file, name):
        return [f"# {name}", "", f"[{tr('Home', '首页')}]({home}) · [{tr('中文','English')}]({file}{other}.md) · "
                f"[{tr('GitHub index', 'GitHub 目录')}]({dest}) · [X]({xdest}) · "
                f"[{tr('Papers', '论文')}](papers{suffix}.md) · [{tr('Review method','筛选方法')}](METHOD.md)", ""]

    def nav(rows):
        return [" · ".join(f"[{TOPICS[t][lang]} ({len(rows[t])})](#{t})" for t in TOPICS if rows[t]), ""]

    a = title("projects", tr("GitHub projects", "GitHub 项目目录"))
    a.extend([tr(f"{len(projects)} repositories. Each name opens the current repository. The artifact link opens the reviewed commit. Related work and plans have separate labels.",
                 f"共 {len(projects)} 个仓库。项目名指向当前仓库，材料链接固定到核对版本。相邻工作和预告有单独标签。"),
              "", tr("**Explicit HL** uses the label in the project or linked release. **Follow-up** responds to an essay, challenge or experiment. **Related** covers comparable methods, dependencies and controls. These labels describe provenance, not validation.",
                     "**明确提及 HL** 表示项目或关联发布使用了该名称。**关联实验** 回应原文、挑战或已有实验。**相邻方向** 包含相关方法、依赖和对照。标签只说明来源关系，无法证明实验效果。"),
              "", tr("License IDs are GitHub metadata. A dash means no detected ID or a nonstandard license. Inspect upstream terms before reuse.",
                     "许可证标识取自 GitHub 元数据，横线表示未识别或非标准许可，复用前请查看上游说明。"), ""])
    a += [tr(f"[Explicit HL only](hl{suffix}.md) · [Demos without a matched repository](leads{suffix}.md)",
             f"[仅看明确提及 HL 的条目](hl{suffix}.md) · [未匹配仓库的项目与演示](leads{suffix}.md)"), ""]
    a += nav(prows)
    b = title("posts", tr("X posts and replies", "X 帖子与回复"))
    b += [tr(f"{len(posts)} distinct status IDs from {len({x['url'].split('/')[3].lower() for x in posts})} accounts. The author links open the original posts. Dates use UTC. Entries are summarized, not quoted.",
             f"共 {len(posts)} 个不同帖号，来自 {len({x['url'].split('/')[3].lower() for x in posts})} 个账号。点击作者跳到原帖。日期按 UTC 统计，内容为编者摘要。"), "",
          tr("A repository may be a comparison, a project page or a code release. A blank association means no specific repository was confirmed or applicable. The same project can have several posts. A lead needs further evidence.",
             "仓库可能是基线、项目页或代码发布。横线表示未确认或不适用。一个项目可有多条帖子，标作线索的内容尚缺关键证据。"), "",
          tr("The links were checked against X’s public oEmbed service. Display and login requirements can change. One post can discuss several artifacts. The association points to the main one.",
             "已通过 X 官方公开嵌入接口核对原帖链接，后续可见性和登录要求可能变化。涉及多份材料的帖子链接到主要相关仓库。"), ""]
    b += [tr(f"[Browse demos awaiting a repository match](leads{suffix}.md)",
             f"[只看待匹配仓库的演示与实验](leads{suffix}.md)"), ""]
    b += nav(xrows)
    for topic in TOPICS:
        heading = [f'<a id="{topic}"></a>', "", "## " + TOPICS[topic][lang]]
        if prows[topic]:
            a += heading
            if topic == "compact":
                a += ["", tr("This branch traces a compact digit-program challenge and its derivatives. A port, a compressed representation or a low byte count alone does not establish an HL loop.",
                             "这里追踪短数字识别程序及衍生项目。移植、压缩或体积小本身不能证明存在 HL 闭环。")]
            if topic == "manipulation":
                a += ["", tr("JEPA here often refers to the letters on a table. Solving a reconstructed scene does not verify a learned world model. Scene geometry, observation access and what counts toward program size vary.",
                             "这里的 JEPA 常指桌面上的四个字母。完成重建场景无法验证学习型世界模型。各项目的几何、观测权限和代码计量范围不同。")]
            a += table(tr(["Repository", "Relation", "What to inspect", "Snapshot · license", "Sources"],
                          ["仓库", "关系", "看什么", "核对版本 · 许可", "来源"]))
            for p in prows[topic]:
                k = p["repo"]
                name = link(k)
                rel = RELATIONS[p["relation"]][lang]
                summary = format_text(p["description_zh" if cn else "description"])
                art = TYPES[p["artifact"]][lang]
                lic = p["license_id"] if p["license_id"] not in ("", "NOASSERTION") else "—"
                ref = f"[{art} · {p['commit_date']}]({entry_url(p)})<br>{lic}" if p["commit"] else art
                refs = [f"[arXiv](https://arxiv.org/abs/{p['arxiv']})"] if p["arxiv"] else []
                related = sorted(xrefs[k], key=lambda x: (x["kind"] not in ("release","demo"), int(post_id(x))))
                refs.extend(f"[X{n}]({r['url']})" for n,r in enumerate(related,1))
                refs = " · ".join(refs) or "—"
                a.append(f"| {name} | {rel} | {summary} | {ref} | {refs} |")
            a += [""]
        if xrows[topic]:
            b += heading
            b += table(tr(["UTC", "Original", "Role", "Project and evidence", "GitHub"],
                          ["UTC 日期", "原帖", "类型", "项目与证据", "GitHub"]))
            for p in sorted(xrows[topic], key=lambda r: (r["repo"] or "~",r["url"].split("/")[3].lower(),int(post_id(r)))):
                project = format_text(p["project"])
                summary = format_text(p["summary_zh" if cn else "summary"])
                repo = link(p["repo"]) if p["repo"] else "—"
                b.append(f"| {p['date_utc']} | {post_link(p)} | {KINDS[p['kind']][lang]} | **{project}** · {summary} | {repo} |")
            b += [""]
    c = title("papers", tr("Research papers", "论文索引"))
    c += [tr("Use the identifier to check the abstract, authors and version history. Links can point to related tools or project sites. A dash means this index has no matched repository.",
             "点击编号查看摘要、作者及版本记录。关联项可能是配套工具或项目页，横线表示本索引尚未匹配仓库。")]
    c += table(tr(["arXiv", "Paper", "Linked resources"], ["arXiv", "论文", "关联材料"]))
    for p in sorted(papers, key=lambda x:x["arxiv"],reverse=True):
        aid = p["arxiv"]
        links = "<br>".join(map(link,papers_by_id[aid])) or "—"
        c.append(f"| [{aid}](https://arxiv.org/abs/{aid}) | {format_text(p['title'])} | {links} |")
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
    explicit = defaultdict(list)
    for row in projects:
        if row["relation"] == "hl":
            explicit[row["artifact"]].append(row)
    core = title("hl", tr("Explicit Heuristic Learning projects", "明确以 HL 介绍的项目"))
    n = sum(map(len, explicit.values()))
    core += [tr(f"**{n} repositories** grouped by what is public. The name is a discovery criterion. Some projects contain a complete revision history, while others publish a policy, a protocol or a plan. The full index also includes follow-ups that use different terminology.",
                f"**{n} 个仓库**，按实际发布的材料分类。名称只是查找依据。有的仓库提供完整的改写过程，有的只有策略、协议或计划。完整目录还包含使用其他术语的关联实验。"), ""]
    core += [" · ".join(f"[{label[lang]} ({len(explicit[k])})](#{k})"
                        for k, label in TYPES.items() if explicit[k]), ""]
    for kind in TYPES:
        if not explicit[kind]:
            continue
        core += [f'<a id="{kind}"></a>', "", "## " + TYPES[kind][lang]]
        core += table(tr(["Project", "Topic", "What to inspect", "Reviewed entry"],
                         ["项目", "领域", "看什么", "核查入口"]))
        for p in explicit[kind]:
            k, t = p["repo"], p["topic"]
            en = format_text(p["description_zh" if cn else "description"])
            ref = f"[{p['commit_date']}]({entry_url(p)})" if p["commit"] else "—"
            core.append(f"| {link(k)} | [{TOPICS[t][lang]}]({dest}#{t}) | {en} | {ref} |")
        core += [""]
    return {dest:a, xdest:b, f"papers{suffix}.md":c, f"leads{suffix}.md":lead_page,
            f"hl{suffix}.md":core}


def check_homepages(projects, posts, papers, checks):
    topics = {"projects": Counter(r["topic"] for r in projects),
              "posts": Counter(r["topic"] for r in posts)}
    for suffix in ("", ".zh-CN"):
        page = ROOT / f"README{suffix}.md"
        text = page.read_text(encoding="utf-8")
        block = text.split(DIRECTORY_START)[1].split(DIRECTORY_END)[0]
        direct = re.findall(r"\]\(https://github\.com/([\w.-]+/[\w.-]+)\)", block)
        check(Counter(direct) == Counter(p["repo"] for p in projects),
              f"Missing or duplicate direct links in {page.name}")
        for group, records in (("projects", projects), ("posts", posts), ("papers", papers), ("checks", checks)):
            check(re.search(rf"\[{len(records)} [^\]]+\]\(data/{group}\.csv\)", text),
                  f"Check {group} count in {page.name}")
        for count in Counter(r["relation"] for r in projects).values():
            check(f"**{count}{' 个' if suffix else ''}**" in text, f"Review category totals in {page.name}")
        for group, counter in topics.items():
            for topic, count in counter.items():
                check(f"[{count}](docs/{group}{suffix}.md#{topic})" in text,
                      f"Check {topic} count in {page.name}")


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
        new = update_directory(old, homepage_directory(cn, projects, posts))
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
        check_homepages(projects, posts, papers, checks)
    print(f"{len(projects)} repos, {len(posts)} posts, {len(papers)} papers, {len(queries)} queries, {len(checks)} evidence files.")
    print(dict(Counter(p["relation"] for p in projects)))


if __name__ == "__main__":
    main()
