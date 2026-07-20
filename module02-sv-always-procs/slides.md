---
marp: true
title: always_comb / ff / latch
paginate: true
---

# always_comb / ff / latch

SystemVerilog gives you three procedural blocks that state intent more clearly than legacy Verilog always blocks

---

## Three blocks, three intents
- Here is the core idea
- Use `always_comb` when every input change should update the output immediately
- Use `always_ff` when you want a register that updates on a clock edge
- Use `always_latch` only when you deliberately want a latch, and document why
- The big pitfall is writing `always_comb` with an incomplete if statement

---

## Browser lab
![Always procs lab starter](assets/lab-starter.png)

---

## Real SV practice
- In the real SystemVerilog track
- Keep it minimal: a clock, a reset, an input, and an output
- The point is not a full design
- You are practicing how to declare intent in the block header so a reader
- ```systemverilog // always_procs_demo.sv

---

## Pitfalls to watch
- Do not use `always_comb` for registers
- Do not leave an `always_comb` branch incomplete unless you truly want a latch
- Legacy `always @(*)` still works
- And remember

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser lab
- In the real SystemVerilog track
- When you are ready, take the short quiz, then continue to typedef, enum

