# Module 00: Welcome to SV design

**Kind:** `intro` · Dual-track course welcome

← Start · [Course README](../README.md) · [bit vs logic →](../module01-bit-vs-logic/README.md)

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
3. Or use the live site: https://universal-verification-methodology.github.io/learning/tools/

## How to move through modules

1. Read the module **README** (outcomes).
2. Pick a track (or both).
3. Check off **CHECKLIST.md**.
4. Optional: skim `outline.yaml` / `transcript.md` for upcoming slides & clips.

## Media

| Artifact | Path |
|----------|------|
| Transcript | [transcript.md](transcript.md) |
| Outline | [outline.yaml](outline.yaml) |
| Slides (Markdown) | [slides.md](slides.md) |
| Slides (PPTX) | [slides.pptx](slides.pptx) |
| Tools snapshot | [assets/tools-index.png](assets/tools-index.png) |
| Slides (PDF) | [slides.pdf](slides.pdf) |
| Video | [video.mp4](video.mp4) |
| Audio | [audio/full.mp3](audio/full.mp3) |
| Quiz | [quiz.json](quiz.json) |

## Next

→ [Module 01: bit vs logic](../module01-bit-vs-logic/README.md)
