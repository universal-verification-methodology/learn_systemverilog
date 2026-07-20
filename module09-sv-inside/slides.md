---
marp: true
title: inside / wildcards
paginate: true
---

# inside / wildcards

Comparing a value against several legal codes or a bit pattern with don't-cares can get noisy fast

---

## Sets and don't-care compares
- Here is the core idea
- An inside expression is true when the left-hand value matches any item in the set
- For example, eight inside zero, one
- Wildcard equality uses double-equals question-mark or not-equals question-mark
- On the right-hand side
- Ordinary equality does not give you that flexibility

---

## Browser lab
![Inside lab starter](assets/lab-starter.png)

---

## Real SV practice
- In the real SystemVerilog track
- Keep it minimal
- The point is not a full decoder
- You are practicing how to express "is this value in the allowed set" and "does this
- ```systemverilog // inside_demo.sv , set membership + wildcard pattern module inside_demo
- 4'b1?0?); endmodule ```

---

## Pitfalls to watch
- Do not confuse inside with case
- Do not put wildcards on the left of question-mark equality
- Ranges inside a set are inclusive on both ends
- And remember

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser lab
- In the real SystemVerilog track
- When you are ready

