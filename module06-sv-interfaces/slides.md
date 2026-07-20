---
marp: true
title: Interfaces & modports
paginate: true
---

# Interfaces & modports

When a block talks over several related signals, clock, reset, valid, ready

---

## Bundle once, view by role
- Here is the core idea
- An interface declares the shared signals in one place
- A modport names a role, source or destination
- The producer uses the source modport: it drives valid and data, and receives ready
- The consumer uses the destination modport: it receives valid and data, and drives ready
- Clock and reset are typically inputs on both sides

---

## Browser lab
![Interfaces lab starter](assets/lab-starter.png)

---

## Real SV practice
- In the real SystemVerilog track
- Keep it minimal: clock, reset, valid, ready, and an eight-bit data field
- The point is not a full protocol proof
- You are practicing how to declare the bundle once and pass the correct modport into each
- ```systemverilog // stream_if.sv , bundle + complementary modports interface stream_if

---

## Pitfalls to watch
- Do not connect both ends through the same modport, valid and ready directions will fight
- Do not treat an interface as a replacement for good protocol thinking
- Remember that modports are compile-time views
- This lab is a design sketch, clocking blocks, VIP

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser lab
- In the real SystemVerilog track
- When you are ready

