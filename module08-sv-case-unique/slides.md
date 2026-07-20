---
marp: true
title: unique / priority case
paginate: true
---

# unique / priority case

A plain case statement picks the first matching branch and says nothing about whether your decode is complete or whether

---

## Plain, unique, and priority
- Here is the core idea
- Plain case silently takes the first match; overlapping items can hide bugs
- Unique case expects every selector value to hit exactly one branch, or a default
- Priority case allows ordered overlap on purpose
- Think of unique as a one-hot decoder contract

---

## Browser lab
![Case unique lab starter](assets/lab-starter.png)

---

## Real SV practice
- In the real SystemVerilog track
- Keep it minimal: one input, one output, and a default only if you truly need it
- The point is not a full FSM
- You are practicing how to declare that exactly one branch should match for every legal
- Y = 3'd1; 2'b01: y = 3'd2; 2'b10: y = 3'd4; 2'b11: y = 3'd7; endcase endmodule ```

---

## Pitfalls to watch
- Do not sprinkle unique on a case that intentionally overlaps, use priority instead
- Do not forget a default or full item set when you promise unique coverage
- Plain case is fine for quick sketches
- And remember unique-zero and priority-zero variants

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser lab, compare clean unique, overlapping unique
- In the real SystemVerilog track
- When you are ready

