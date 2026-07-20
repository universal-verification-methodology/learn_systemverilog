---
marp: true
title: Signed / unsigned width
paginate: true
---

# Signed / unsigned width

In SystemVerilog, the same bit pattern can mean two different numbers

---

## Same bits, different meaning
- Here is the core idea
- Unsigned arithmetic treats every bit as magnitude
- Signed arithmetic uses the top bit as the sign in two's complement
- When you widen a value
- Sign-extension copies the top bit, that preserves a signed reading
- SystemVerilog also gives you dollar-signed and dollar-unsigned casts to force how a value

---

## Browser lab
![Signed width lab starter](assets/lab-starter.png)

---

## Real SV practice
- In the real SystemVerilog track
- Keep it minimal: a four-bit literal, a dollar-signed cast, and a relational test
- The point is not a full ALU
- You are practicing how to state which interpretation you intend before the simulator
- ```systemverilog // signed_width_demo.sv

---

## Pitfalls to watch
- Do not assume Verilog will infer signedness for you
- Do not zero-extend a negative value when you meant sign-extend
- Do not compare signed and unsigned operands casually
- And remember: matching bit width does not mean matching numeric meaning

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser lab
- In the real SystemVerilog track
- When you are ready

