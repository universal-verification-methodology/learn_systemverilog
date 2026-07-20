---
marp: true
title: Checker / bind
paginate: true
---

# Checker / bind

Design RTL and verification checks serve different jobs

---

## Checkers attach, they are not the DUT
- Here is the core idea
- A checker is a reusable verification unit
- Bind connects a checker instance to an existing module instance by name
- That means you can add or remove checks in a verification layer instead of sprinkling
- Inline asserts in the DUT are fine for tiny local checks

---

## Browser lab
![Checker bind lab starter](assets/lab-starter.png)

---

## Real SV practice
- In the real SystemVerilog track
- Keep it minimal
- The point is not a full formal proof
- You are practicing how to declare the checker once and bind it without opening the DUT
- ```systemverilog // req_ack_chk.sv

---

## Pitfalls to watch
- Do not instantiate a checker where you meant a synthesizable module
- Do not assume bind magically finds signals; you still connect ports explicitly
- Inline asserts are convenient for one-off checks
- And remember
- Here the goal is literacy, know what checker and bind are for

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser lab, compare bind attach with inline asserts and explain the misuse example
- In the real SystemVerilog track
- When you are ready

