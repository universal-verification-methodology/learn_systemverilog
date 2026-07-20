---
marp: true
title: Multi-dimensional arrays
paginate: true
---

# Multi-dimensional arrays

SystemVerilog arrays can be more than a simple list of bits

---

## Packed before, unpacked after
- Here is the core idea
- Packed dimensions before the identifier concatenate into one vector
- Unpacked dimensions after the identifier make a grid of separate elements
- The mixed form is the classic memory pattern
- Read the declaration left to right

---

## Browser lab
![Multi-dim arrays lab starter](assets/lab-starter.png)

---

## Real SV practice
- In the real SystemVerilog track
- Keep it minimal
- The point is not a full RAM design
- You are practicing how to read which dimension is packed and which is unpacked before you
- ```systemverilog // multi_dim_demo.sv , packed grid + mixed memory module multi_dim_demo

---

## Pitfalls to watch
- Do not treat packed and unpacked dimensions as interchangeable
- Do not try to assign an unpacked array wholesale to a single vector
- Watch index order on packed arrays
- And when you model memory

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser lab, compare packed, unpacked
- In the real SystemVerilog track
- When you are ready

