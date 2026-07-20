---
marp: true
title: 1364 → 1800 migration
paginate: true
---

# 1364 → 1800 migration

Real projects rarely flip every file to SystemVerilog overnight

---

## Side-by-side idioms
- The highest-value swaps are usually straightforward
- Wire and reg become logic for most RTL signals
- Always at posedge becomes always_ff for sequential intent
- Always star becomes always_comb for combinational intent
- Non-ANSI ports become ANSI ports with directions in the list
- Localparams and typedefs replace magic numbers

---

## Browser lab
![SV migration lab starter](assets/lab-starter.png)

---

## Real SV practice
- In the real SystemVerilog track
- Start with logic plus always_ff, enough to show you can migrate without changing behavior
- Add a comment noting what changed and why
- ```systemverilog // migrate_demo.sv

---

## Pitfalls to watch
- Do not replace every wire with logic blindly, multi-driver nets may still need wire
- Do not rename always blocks without checking sensitivity and reset style
- Do not mix 1364 and 1800 in one file without knowing your tool’s language switch
- And migration is about readability and intent, not showing off every SV feature at once
- Incremental, reviewable steps beat a risky wholesale paste

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser lab
- In the real SystemVerilog track
- When you are ready

