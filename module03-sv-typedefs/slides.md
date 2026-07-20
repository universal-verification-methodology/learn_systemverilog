---
marp: true
title: Typedef / enum / struct
paginate: true
---

# Typedef / enum / struct

SystemVerilog lets you name types and group related fields so your RTL reads like the design you have in mind

---

## Name types, label states, pack fields
- Here is the core idea
- Use `typedef` when you want a reusable type alias
- Use `enum` when a signal represents a small set of named states, such as idle, load, run
- Use a packed `struct` when several fields should travel as one vector, valid, opcode
- An unpacked struct keeps separate members and cannot be assigned as one flat vector
- The distinction matters for ports, assignments, and synthesis

---

## Browser lab
![Typedef lab starter](assets/lab-starter.png)

---

## Real SV practice
- In the real SystemVerilog track
- Keep it minimal
- The point is not a full FSM
- You are practicing how to name types once and reuse them everywhere the design needs that
- ```systemverilog // typedef_demo.sv

---

## Pitfalls to watch
- Do not confuse `typedef` with declaring a variable, typedef only names a type
- Do not assume an unpacked struct can be assigned like a single vector
- Watch enum base width: if your largest value needs more bits, widen the base type
- And remember packed struct member order

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser lab
- In the real SystemVerilog track
- When you are ready

