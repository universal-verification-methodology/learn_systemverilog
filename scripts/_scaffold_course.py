#!/usr/bin/env python3
"""Scaffold courses/learn_systemverilog from syllabus (lab-driven + dual tracks)."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # courses/learn_systemverilog
COURSES = ROOT.parent
DST = ROOT

LAB_BASE_LOCAL = "http://127.0.0.1:8080/tools"
LAB_BASE_LIVE = "https://universal-verification-methodology.github.io/learning/tools"

# All primary labs audited shipped under platform/tools/ (2026-07).
MODULES = [
    (0, "intro", "intro", "Welcome to SV design", None, None),
    (1, "bit-vs-logic", "lab", "bit vs logic", "bit-vs-logic", "S"),
    (2, "sv-always-procs", "lab", "always_comb / ff / latch", "sv-always-procs", "S"),
    (3, "sv-typedefs", "lab", "Typedef / enum / struct", "sv-typedefs", "S"),
    (4, "multi-dim-arrays", "lab", "Multi-dimensional arrays", "multi-dim-arrays", "S"),
    (5, "signed-width", "lab", "Signed / unsigned width", "signed-width", "S"),
    (6, "sv-interfaces", "lab", "Interfaces & modports", "sv-interfaces", "S"),
    (7, "sv-packages", "lab", "Packages & import", "sv-packages", "S"),
    (8, "sv-case-unique", "lab", "unique / priority case", "sv-case-unique", "S"),
    (9, "sv-inside", "lab", "inside / wildcards", "sv-inside", "S"),
    (10, "sv-checker", "lab", "Checker / bind", "sv-checker", "S"),
    (11, "ieee-version-map", "lab", "IEEE construct → version map", "ieee-version-map", "S"),
    (12, "sv-migration", "lab", "1364 → 1800 migration", "sv-migration", "S"),
    (13, "wrap", "wrap", "SV design complete → UVM or protocols", None, None),
]


def mod_dir(num: int, slug: str) -> Path:
    return DST / f"module{num:02d}-{slug}"


def lab_urls(lab_id: str) -> tuple[str, str]:
    return (f"{LAB_BASE_LOCAL}/{lab_id}/index.html", f"{LAB_BASE_LIVE}/{lab_id}/")


def write_module_readme(
    num: int, slug: str, kind: str, title: str, lab_id: str | None, status: str | None
) -> None:
    d = mod_dir(num, slug)
    d.mkdir(parents=True, exist_ok=True)
    nn = f"{num:02d}"
    prev = next((m for m in MODULES if m[0] == num - 1), None)
    nxt = next((m for m in MODULES if m[0] == num + 1), None)

    nav = []
    if prev:
        nav.append(f"[← {prev[3]}](../module{prev[0]:02d}-{prev[1]}/README.md)")
    else:
        nav.append("← Start")
    nav.append("[Course README](../README.md)")
    if nxt:
        nav.append(f"[{nxt[3]} →](../module{nxt[0]:02d}-{nxt[1]}/README.md)")
    else:
        nav.append("End →")
    nav_line = " · ".join(nav)

    if kind == "intro":
        body = f"""# Module {nn}: {title}

**Kind:** `intro` · Dual-track course welcome

{nav_line}

## What this course is

**learn_systemverilog** teaches SystemVerilog **design** constructs (IEEE 1800) — **not UVM** — with two modes on every lab:

| Track | Where you practice | Best for |
|-------|--------------------|----------|
| **A — Real SV** | Local editor + optional simulator | Muscle memory, packages/interfaces you keep |
| **B — Browser lab** | Interactive lab on the learning platform | Concept literacy, instant feedback |

Prereq: **learn_verilog** (1364 RTL). Next: **learn_uvm2017**, protocols, or simulators. Legacy: [`../learn_verilog_systemverilog/`](../learn_verilog_systemverilog/).

## Setup (Track A)

1. Text editor for `.sv` / `.v` files.
2. Optional: iverilog (limited SV), Verilator, or the [HDL Simulator](https://universal-verification-methodology.github.io/systemverilog-simulator/).
3. Open this repo at `courses/learn_systemverilog`.

## Setup (Track B)

1. Serve the platform: `python -m http.server 8080 --directory platform` (from monorepo root).
2. Open http://127.0.0.1:8080/tools/index.html
3. Or use the live site: {LAB_BASE_LIVE}/

## How to move through modules

1. Read the module **README** (outcomes).
2. Pick a track (or both).
3. Check off **CHECKLIST.md**.
4. Optional: skim `outline.yaml` / `transcript.md` for upcoming slides & clips.

## Media (planned)

| Artifact | Path |
|----------|------|
| Outline | [outline.yaml](outline.yaml) |
| Transcript stub | [transcript.md](transcript.md) |
| Slides / video | generate later with **module-slides** |

## Next

→ [Module 01: bit vs logic](../module01-bit-vs-logic/README.md)
"""
    elif kind == "wrap":
        body = f"""# Module {nn}: {title}

**Kind:** `wrap`

{nav_line}

## You can now

- Choose `bit` vs `logic` and modern always procedures intentionally
- Use typedef / enum / struct and multi-dimensional arrays in design RTL
- Sketch interfaces + modports and packages with `import`
- Apply `unique`/`priority`, `inside`, and checker/bind literacy
- Map constructs to IEEE versions and migrate 1364 idioms to 1800

## Dual-track recap

If you mainly used **browser labs**, write one small `.sv` for modules 02, 06–07, and 12.  
If you mainly used **real SV**, skim any skipped browser labs for interactive challenges.

## Next courses

→ **learn_uvm2017** · **learn_uart** / **learn_spi** / **learn_i2c** · simulator tracks  
Syllabus ladder: [../../syllabus.md](../../syllabus.md#suggested-learning-ladder)

## Checklist

- [ ] I completed Track A and/or Track B for the lab modules I care about
- [ ] I can explain always_comb / always_ff vs legacy always without guessing
- [ ] I know this course is design SV — UVM is a separate path
"""
    else:
        assert lab_id and status
        local, live = lab_urls(lab_id)
        status_note = (
            "Shipped"
            if status == "S"
            else "Planned (Coming soon on tools index — use Track A until it ships)"
        )
        body = f"""# Module {nn}: {title}

**Kind:** `lab` · Primary lab: `{lab_id}` · **{status_note}**

{nav_line}

## Outcomes

After this module you can explain and practice the ideas taught by **`{lab_id}`**, in the browser and/or with real SystemVerilog design RTL.

## Two tracks (pick one or both)

### Track A — Real SV (hands-on)

1. Open [EXAMPLES.md](EXAMPLES.md) and write / edit the suggested sketch.
2. Complete [CHECKLIST.md](CHECKLIST.md) in a local `.sv` file (simulator optional).
3. Optional self-check: `./scripts/module.sh {nn} --check` (from course root).

### Track B — Browser lab (online)

1. Local: [{local}]({local})
2. Live: [{live}]({live})
3. Load the **starter example**, then work challenges.
4. Check off the Track B items in [CHECKLIST.md](CHECKLIST.md).

> Browser labs teach literacy — they do not replace writing design SV you will commit. UVM stays in **learn_uvm2017**.

## Media (planned)

| Artifact | Path |
|----------|------|
| Outline | [outline.yaml](outline.yaml) |
| Transcript stub | [transcript.md](transcript.md) |
| Slides / video | generate later with **module-slides** |

## Files

```
module{nn}-{slug}/
├── README.md
├── CHECKLIST.md
├── EXAMPLES.md
├── outline.yaml
├── transcript.md
└── (optional) examples/
```
"""
    (d / "README.md").write_text(body, encoding="utf-8")


def write_checklist(num: int, slug: str, kind: str, title: str, lab_id: str | None) -> None:
    d = mod_dir(num, slug)
    nn = f"{num:02d}"
    if kind == "intro":
        text = f"""# Module {nn} checklist — {title}

## Setup

- [ ] Editor ready for `.sv` files
- [ ] Opened this repo at `courses/learn_systemverilog`
- [ ] Opened the [tools index]({LAB_BASE_LOCAL}/index.html) once (or live site)
- [ ] Optional: confirmed a simulator path (iverilog/Verilator/HDL Simulator)

## Mindset

- [ ] I understand Track A = real SV, Track B = browser lab
- [ ] I know this course is **design** SV — not UVM
"""
    elif kind == "wrap":
        text = f"""# Module {nn} checklist — {title}

- [ ] Reviewed outcomes in [README.md](README.md)
- [ ] Ready for **learn_uvm2017** and/or protocol courses
"""
    else:
        text = f"""# Module {nn} checklist — {title}

## Track A — Real SV

- [ ] Worked through at least one prompt in [EXAMPLES.md](EXAMPLES.md)
- [ ] Have a `.sv` sketch (even incomplete) for this idea
- [ ] Can explain the outcome in my own words

## Track B — Browser lab (`{lab_id}`)

- [ ] Opened the lab (local or live)
- [ ] Loaded the starter example
- [ ] Completed a few challenges (or noted the lab is still Coming soon)

## Done when

- [ ] I can do the task in real SV **or** I finished the browser challenges (preferably both)
"""
    (d / "CHECKLIST.md").write_text(text, encoding="utf-8")


def write_examples_md(num: int, slug: str, kind: str, title: str) -> None:
    d = mod_dir(num, slug)
    nn = f"{num:02d}"
    if kind == "lab":
        text = f"""# Module {nn} examples — {title}

Track A (real SystemVerilog design). Keep sketches tiny and synthesizable-minded where applicable.

## Prompts

1. Restate the core idea of **{title}** in one sentence.
2. Write a minimal `.sv` fragment that demonstrates it.
3. Name one 1364 pitfall this construct improves (or a new SV pitfall to avoid).

## Stretch (optional)

Peek at [`../learn_verilog_systemverilog/`](../learn_verilog_systemverilog/) for fuller examples — not required to finish the checklist.
"""
    else:
        text = f"""# Module {nn} — no example trees

This is an `{kind}` module. See [README.md](README.md).
"""
    (d / "EXAMPLES.md").write_text(text, encoding="utf-8")


def write_outline_transcript(num: int, slug: str, kind: str, title: str, lab_id: str | None) -> None:
    d = mod_dir(num, slug)
    nn = f"{num:02d}"
    (d / "outline.yaml").write_text(
        f"""# Module {nn} outline
title: "{title}"
kind: {kind}
lab: {lab_id or "null"}
slides:
  - Course context / why IEEE 1800 design constructs matter
  - Core idea (1 concept)
  - Track B: show lab starter (if lab module)
  - Track A: one tiny .sv demo
  - Common pitfalls
  - Your turn + quiz prompt
duration_minutes: 8
""",
        encoding="utf-8",
    )
    if lab_id:
        show_b = f"Open the browser lab, `{lab_id}`. Load the starter. Point at the UI."
        show_a = "In an editor, demonstrate one tiny SystemVerilog fragment from EXAMPLES.md."
    else:
        show_b = "Point at the course map / tools index."
        show_a = "Show how the 1364 → 1800 story fits the path."
    (d / "transcript.md").write_text(
        f"""# Module {nn} transcript — {title}

> Stub for voiceover / clip. Expand when recording (module-slides).

## Hook

SystemVerilog design constructs change how you write RTL. This module: **{title}**.

## Teach

(3–5 sentences on the concept.)

## Show Track B

{show_b}

## Show Track A

{show_a}

## Your turn

Complete the checklist for at least one track. Then take the short quiz.
""",
        encoding="utf-8",
    )


def write_docs_index() -> None:
    docs = DST / "docs"
    docs.mkdir(exist_ok=True)
    rows = []
    for num, slug, kind, title, lab_id, status in MODULES:
        lab = f"`{lab_id}`" if lab_id else "—"
        st = status or "—"
        rows.append(
            f"| {num:02d} | `{kind}` | [{title}](../module{num:02d}-{slug}/README.md) | {lab} | {st} |"
        )
    (docs / "MODULES.md").write_text(
        f"""# learn_systemverilog — module index

Lab-driven syllabus (pass 3). Full product syllabus: [../../syllabus.md](../../syllabus.md#5-learn_systemverilog).

| # | Kind | Module | Lab | Status |
|---|------|--------|-----|--------|
{chr(10).join(rows)}

## Dual tracks

See [TWO_TRACKS.md](TWO_TRACKS.md).
""",
        encoding="utf-8",
    )
    (docs / "TWO_TRACKS.md").write_text(
        f"""# Two learning tracks

## Track A — Real SV

Practice by writing small `.sv` design sketches (optional simulator).

- Prompts live under each `moduleNN-*/EXAMPLES.md`
- Self-check: `./scripts/module.sh NN --check`

Use this track when you need **fidelity**: packages, interfaces, and always_* you will commit.

## Track B — Browser lab

Practice in the learning platform concept labs.

- Local tools: {LAB_BASE_LOCAL}/
- Live: {LAB_BASE_LIVE}/
- Each lab module README links its primary lab id

Use this track for **intuition** and quick challenges.

## Recommended path

1. **Track B** starter + a few challenges (5–10 min)
2. **Track A** tiny `.sv` sketch + checklist (10–20 min)
3. Optional quiz / transcript review

This course is **design SV only**. UVM methodology is **learn_uvm2017**.
""",
        encoding="utf-8",
    )


def write_course_readme() -> None:
    landing = [
        f"| {num:02d} — {title} | [module{num:02d}-{slug}](module{num:02d}-{slug}/README.md) |"
        for num, slug, _k, title, *_ in MODULES
    ]
    shipped = sum(1 for m in MODULES if m[5] == "S")
    planned = sum(1 for m in MODULES if m[5] == "P")
    (DST / "README.md").write_text(
        "\n".join(
            [
                "# learn_systemverilog",
                "",
                "[![GitHub](https://img.shields.io/badge/GitHub-learn__systemverilog-181717?logo=github)](https://github.com/universal-verification-methodology/learn_systemverilog)",
                "[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-green?logo=creativecommons&logoColor=white)](LICENSE)",
                "[![Role](https://img.shields.io/badge/role-Git%20submodule-orange)](https://github.com/universal-verification-methodology/learning)",
                "[![Parent](https://img.shields.io/badge/parent-learning%20monorepo-0A9EDC)](https://github.com/universal-verification-methodology/learning)",
                "[![Labs](https://img.shields.io/badge/labs-GitHub%20Pages-222?logo=githubpages)](https://universal-verification-methodology.github.io/learning/tools/)",
                "[![Domain](https://img.shields.io/badge/domain-SystemVerilog%20%7C%20IEEE%201800%20design-purple)](https://github.com/universal-verification-methodology/learn_systemverilog)",
                "",
                "**learn_systemverilog** is the open learning path for *SystemVerilog design constructs (IEEE 1800) — not UVM*.",
                "",
                "Readers and students usually **open a module README** (or the live tools) or clone this public repo. Authors edit content here (or via the parent monorepo checkout), rebuild slides/audio with **module-slides** in the parent, and push; the parent repo only stores a pinned submodule commit.",
                "",
                "",
                "## Table of contents",
                "",
                "- [Contents](#contents)",
                "- [Browse or clone](#browse-or-clone)",
                "- [Consume from the parent](#consume-from-the-parent)",
                "- [Author: publish or update](#author-publish-or-update)",
                "- [Two learning tracks](#two-learning-tracks)",
                "- [Module landings](#module-landings)",
                "- [Browser labs](#browser-labs)",
                "- [License](#license)",
                "",
                "## Contents",
                "",
                "```text",
                "learn_systemverilog/",
                "├── README.md",
                "├── LICENSE",
                "├── docs/",
                "│   ├── MODULES.md       # full module index (00–13)",
                "│   └── TWO_TRACKS.md",
                "├── scripts/",
                "│   └── module.sh",
                "├── module00-intro/",
                "├── module01-bit-vs-logic/",
                "│   ├── README.md · CHECKLIST.md · EXAMPLES.md",
                "│   ├── outline.yaml · transcript.md",
                "│   └── (optional) slides / video / assets/",
                "├── …",
                "└── module13-wrap/",
                "```",
                "",
                "Videos and decks are optional per module. Generate with the **module-slides** skill in the parent monorepo when ready.",
                "",
                "## Browse or clone",
                "",
                "- **Browser labs:** [https://universal-verification-methodology.github.io/learning/tools/](https://universal-verification-methodology.github.io/learning/tools/)",
                "- **Syllabus (parent):** [`syllabus.md` § learn_systemverilog](https://github.com/universal-verification-methodology/learning/blob/main/syllabus.md#5-learn_systemverilog)",
                "- **Clone this repo alone:**",
                "",
                "```bash",
                "git clone https://github.com/universal-verification-methodology/learn_systemverilog.git",
                "cd learn_systemverilog",
                "chmod +x scripts/*.sh",
                "./scripts/module.sh 01 --check",
                "```",
                "",
                "Then open [module00-intro/README.md](module00-intro/README.md).",
                "",
                "## Consume from the parent",
                "",
                "```bash",
                "git clone --recurse-submodules \\",
                "  git@github.com:universal-verification-methodology/learning.git",
                "ls courses/learn_systemverilog",
                "```",
                "",
                "## Author: publish or update",
                "",
                "```bash",
                "cd courses/learn_systemverilog",
                "# … edit module README / CHECKLIST / EXAMPLES / transcript …",
                "cd ../..",
                "python .cursor/skills/module-slides/scripts/transcript_to_outline.py \\",
                "  courses/learn_systemverilog/moduleNN-slug",
                "bash .cursor/skills/module-slides/scripts/narrate_clips.sh \\",
                "  courses/learn_systemverilog/moduleNN-slug",
                "```",
                "",
                "## Two learning tracks",
                "",
                "Every **lab** module documents both tracks. Intro/wrap have no lab. Details: [docs/TWO_TRACKS.md](docs/TWO_TRACKS.md).",
                "",
                "| Track | Practice surface | Start here |",
                "|-------|------------------|------------|",
                "| **A — Real SV** | `.sv` sketches + optional simulator | [docs/TWO_TRACKS.md](docs/TWO_TRACKS.md) |",
                f"| **B — Browser lab** | Platform tools | [local]({LAB_BASE_LOCAL}/) · [live]({LAB_BASE_LIVE}/) |",
                "",
                f"Lab status snapshot: **{shipped} shipped** · **{planned} planned** (see [docs/MODULES.md](docs/MODULES.md)).",
                "",
                "## Module landings",
                "",
                "Full status table: **[docs/MODULES.md](docs/MODULES.md)**. Clusters: 00 intro · 01–05 types/procs · 06–07 interfaces/packages · 08–10 case/inside/checker · 11–12 version/migration · 13 wrap.",
                "",
                "| Module | Landing |",
                "|--------|---------|",
                *landing,
                "",
                "## Browser labs",
                "",
                "All primary labs for this course are **shipped**: [bit-vs-logic](https://universal-verification-methodology.github.io/learning/tools/bit-vs-logic/) → [sv-always-procs](https://universal-verification-methodology.github.io/learning/tools/sv-always-procs/) → [sv-typedefs](https://universal-verification-methodology.github.io/learning/tools/sv-typedefs/) → [multi-dim-arrays](https://universal-verification-methodology.github.io/learning/tools/multi-dim-arrays/) → [signed-width](https://universal-verification-methodology.github.io/learning/tools/signed-width/) → [sv-interfaces](https://universal-verification-methodology.github.io/learning/tools/sv-interfaces/) → [sv-packages](https://universal-verification-methodology.github.io/learning/tools/sv-packages/) → [sv-case-unique](https://universal-verification-methodology.github.io/learning/tools/sv-case-unique/) → [sv-inside](https://universal-verification-methodology.github.io/learning/tools/sv-inside/) → [sv-checker](https://universal-verification-methodology.github.io/learning/tools/sv-checker/) → [ieee-version-map](https://universal-verification-methodology.github.io/learning/tools/ieee-version-map/) → [sv-migration](https://universal-verification-methodology.github.io/learning/tools/sv-migration/).",
                "",
                "## License",
                "",
                "[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — see [`LICENSE`](LICENSE).",
                "",
                "Path split from [`learn_verilog_systemverilog`](https://github.com/universal-verification-methodology/learn_verilog_systemverilog). Platform tools and the parent monorepo may carry additional notices.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def write_scripts() -> None:
    scripts = DST / "scripts"
    scripts.mkdir(exist_ok=True)
    (scripts / "module.sh").write_text(
        r"""#!/usr/bin/env bash
# Generic module helper: ./scripts/module.sh NN [--check|--demo|--help]
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
NN="${1:-}"
shift || true
if [[ -z "$NN" || "$NN" == "--help" ]]; then
  echo "Usage: $0 NN [--check|--demo|--help]"
  exit 0
fi
NN="$(printf '%02d' "$((10#$NN))")"
MOD_DIR="$(find "$ROOT" -maxdepth 1 -type d -name "module${NN}-*" | head -1)"
if [[ -z "$MOD_DIR" ]]; then
  echo "No module directory for $NN"
  exit 1
fi
ACTION="${1:---check}"
case "$ACTION" in
  --check)
    echo "Module $NN self-check (Track A environment)"
    echo "Module dir: $MOD_DIR"
    command -v bash >/dev/null && echo "[OK] bash"
    if command -v verilator >/dev/null 2>&1; then
      echo "[OK] verilator: $(verilator --version 2>&1 | head -1)"
    else
      echo "[INFO] verilator not on PATH (optional)"
    fi
    if command -v iverilog >/dev/null 2>&1; then
      echo "[OK] iverilog present (SV support varies)"
    else
      echo "[INFO] iverilog not on PATH (optional)"
    fi
    [[ -f "$MOD_DIR/EXAMPLES.md" ]] && echo "[OK] EXAMPLES.md"
    [[ -f "$MOD_DIR/CHECKLIST.md" ]] && echo "[OK] CHECKLIST.md"
    echo "[INFO] Track B lab link is in README.md"
    ;;
  --demo)
    echo "Demo: open $MOD_DIR/EXAMPLES.md and README.md"
    ;;
  *)
    echo "Unknown option: $ACTION"
    exit 1
    ;;
esac
""",
        encoding="utf-8",
    )
    (scripts / "README.md").write_text(
        """# Scripts

| Script | Purpose |
|--------|---------|
| `module.sh NN` | `--check` / `--demo` for module number `NN` |
| `_scaffold_course.py` | Regenerate course stubs from syllabus (authors) |

```bash
chmod +x scripts/*.sh
./scripts/module.sh 01 --check
```
""",
        encoding="utf-8",
    )


def write_license() -> None:
    src = COURSES / "learn_unix" / "LICENSE"
    dst = DST / "LICENSE"
    if src.exists():
        dst.write_text(
            src.read_text(encoding="utf-8").replace("learn_unix", "learn_systemverilog"),
            encoding="utf-8",
        )
    else:
        dst.write_text(
            "Creative Commons Attribution 4.0 International (CC BY 4.0)\n\n"
            "Copyright (c) The learn_systemverilog contributors.\n\n"
            "https://creativecommons.org/licenses/by/4.0/\n",
            encoding="utf-8",
        )


def main() -> None:
    DST.mkdir(parents=True, exist_ok=True)
    write_license()
    write_course_readme()
    write_docs_index()
    write_scripts()
    for num, slug, kind, title, lab_id, status in MODULES:
        print(f"module{num:02d}-{slug} …")
        write_module_readme(num, slug, kind, title, lab_id, status)
        write_checklist(num, slug, kind, title, lab_id)
        write_examples_md(num, slug, kind, title)
        write_outline_transcript(num, slug, kind, title, lab_id)
    print("Done:", DST)


if __name__ == "__main__":
    main()
