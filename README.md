# learn_systemverilog

[![GitHub](https://img.shields.io/badge/GitHub-learn__systemverilog-181717?logo=github)](https://github.com/universal-verification-methodology/learn_systemverilog)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-green?logo=creativecommons&logoColor=white)](LICENSE)
[![Role](https://img.shields.io/badge/role-Git%20submodule-orange)](https://github.com/universal-verification-methodology/learning)
[![Parent](https://img.shields.io/badge/parent-learning%20monorepo-0A9EDC)](https://github.com/universal-verification-methodology/learning)
[![Labs](https://img.shields.io/badge/labs-GitHub%20Pages-222?logo=githubpages)](https://universal-verification-methodology.github.io/learning/tools/)
[![Domain](https://img.shields.io/badge/domain-SystemVerilog%20%7C%20IEEE%201800%20design-purple)](https://github.com/universal-verification-methodology/learn_systemverilog)

**learn_systemverilog** is the open learning path for *SystemVerilog design constructs (IEEE 1800) — not UVM*.

Readers and students usually **open a module README** (or the live tools) or clone this public repo. Authors edit content here (or via the parent monorepo checkout), rebuild slides/audio with **module-slides** in the parent, and push; the parent repo only stores a pinned submodule commit.


## Table of contents

- [Contents](#contents)
- [Browse or clone](#browse-or-clone)
- [Consume from the parent](#consume-from-the-parent)
- [Author: publish or update](#author-publish-or-update)
- [Two learning tracks](#two-learning-tracks)
- [Module landings](#module-landings)
- [Browser labs](#browser-labs)
- [License](#license)

## Contents

```text
learn_systemverilog/
├── README.md
├── LICENSE
├── docs/
│   ├── MODULES.md       # full module index (00–13)
│   └── TWO_TRACKS.md
├── scripts/
│   └── module.sh
├── module00-intro/
├── module01-bit-vs-logic/
│   ├── README.md · CHECKLIST.md · EXAMPLES.md
│   ├── outline.yaml · transcript.md
│   └── (optional) slides / video / assets/
├── …
└── module13-wrap/
```

Videos and decks are optional per module. Generate with the **module-slides** skill in the parent monorepo when ready.

## Browse or clone

- **Browser labs:** [https://universal-verification-methodology.github.io/learning/tools/](https://universal-verification-methodology.github.io/learning/tools/)
- **Syllabus (parent):** [`syllabus.md` § learn_systemverilog](https://github.com/universal-verification-methodology/learning/blob/main/syllabus.md#5-learn_systemverilog)
- **Clone this repo alone:**

```bash
git clone https://github.com/universal-verification-methodology/learn_systemverilog.git
cd learn_systemverilog
chmod +x scripts/*.sh
./scripts/module.sh 01 --check
```

Then open [module00-intro/README.md](module00-intro/README.md).

## Consume from the parent

```bash
git clone --recurse-submodules \
  git@github.com:universal-verification-methodology/learning.git
ls courses/learn_systemverilog
```

## Author: publish or update

```bash
cd courses/learn_systemverilog
# … edit module README / CHECKLIST / EXAMPLES / transcript …
cd ../..
python .cursor/skills/module-slides/scripts/transcript_to_outline.py \
  courses/learn_systemverilog/moduleNN-slug
bash .cursor/skills/module-slides/scripts/narrate_clips.sh \
  courses/learn_systemverilog/moduleNN-slug
```

## Two learning tracks

Every **lab** module documents both tracks. Intro/wrap have no lab. Details: [docs/TWO_TRACKS.md](docs/TWO_TRACKS.md).

| Track | Practice surface | Start here |
|-------|------------------|------------|
| **A — Real SV** | `.sv` sketches + optional simulator | [docs/TWO_TRACKS.md](docs/TWO_TRACKS.md) |
| **B — Browser lab** | Platform tools | [local](http://127.0.0.1:8080/tools/) · [live](https://universal-verification-methodology.github.io/learning/tools/) |

Lab status snapshot: **12 shipped** · **0 planned** (see [docs/MODULES.md](docs/MODULES.md)).

## Module landings

Full status table: **[docs/MODULES.md](docs/MODULES.md)**. Clusters: 00 intro · 01–05 types/procs · 06–07 interfaces/packages · 08–10 case/inside/checker · 11–12 version/migration · 13 wrap.

| Module | Landing |
|--------|---------|
| 00 — Welcome to SV design | [module00-intro](module00-intro/README.md) |
| 01 — bit vs logic | [module01-bit-vs-logic](module01-bit-vs-logic/README.md) |
| 02 — always_comb / ff / latch | [module02-sv-always-procs](module02-sv-always-procs/README.md) |
| 03 — Typedef / enum / struct | [module03-sv-typedefs](module03-sv-typedefs/README.md) |
| 04 — Multi-dimensional arrays | [module04-multi-dim-arrays](module04-multi-dim-arrays/README.md) |
| 05 — Signed / unsigned width | [module05-signed-width](module05-signed-width/README.md) |
| 06 — Interfaces & modports | [module06-sv-interfaces](module06-sv-interfaces/README.md) |
| 07 — Packages & import | [module07-sv-packages](module07-sv-packages/README.md) |
| 08 — unique / priority case | [module08-sv-case-unique](module08-sv-case-unique/README.md) |
| 09 — inside / wildcards | [module09-sv-inside](module09-sv-inside/README.md) |
| 10 — Checker / bind | [module10-sv-checker](module10-sv-checker/README.md) |
| 11 — IEEE construct → version map | [module11-ieee-version-map](module11-ieee-version-map/README.md) |
| 12 — 1364 → 1800 migration | [module12-sv-migration](module12-sv-migration/README.md) |
| 13 — SV design complete → UVM or protocols | [module13-wrap](module13-wrap/README.md) |

## Browser labs

All primary labs for this course are **shipped**: [bit-vs-logic](https://universal-verification-methodology.github.io/learning/tools/bit-vs-logic/) → [sv-always-procs](https://universal-verification-methodology.github.io/learning/tools/sv-always-procs/) → [sv-typedefs](https://universal-verification-methodology.github.io/learning/tools/sv-typedefs/) → [multi-dim-arrays](https://universal-verification-methodology.github.io/learning/tools/multi-dim-arrays/) → [signed-width](https://universal-verification-methodology.github.io/learning/tools/signed-width/) → [sv-interfaces](https://universal-verification-methodology.github.io/learning/tools/sv-interfaces/) → [sv-packages](https://universal-verification-methodology.github.io/learning/tools/sv-packages/) → [sv-case-unique](https://universal-verification-methodology.github.io/learning/tools/sv-case-unique/) → [sv-inside](https://universal-verification-methodology.github.io/learning/tools/sv-inside/) → [sv-checker](https://universal-verification-methodology.github.io/learning/tools/sv-checker/) → [ieee-version-map](https://universal-verification-methodology.github.io/learning/tools/ieee-version-map/) → [sv-migration](https://universal-verification-methodology.github.io/learning/tools/sv-migration/).

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — see [`LICENSE`](LICENSE).

Path split from [`learn_verilog_systemverilog`](https://github.com/universal-verification-methodology/learn_verilog_systemverilog). Platform tools and the parent monorepo may carry additional notices.
