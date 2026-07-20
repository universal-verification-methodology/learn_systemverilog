---
marp: true
title: bit vs logic
paginate: true
---

# bit vs logic

SystemVerilog gives you two very different signal types that look simple at first glance

---

## Two-state versus four-state
- Here is the core idea
- Use `logic` when you want four-state behavior to remain visible in RTL or in X-aware
- If an uninitialized value or a floating value appears
- `bit` is different
- That can be useful in some testbench situations

---

## Browser lab
![Bit vs logic lab starter](assets/lab-starter.png)

---

## Real SV practice
- In the real SystemVerilog track
- You are not building a full design here
- You are making the type choice explicit so you can discuss what each declaration is
- If a simulator is available, a quick compile is enough
- Even without running a waveform
- // logic can preserve the 4-state value // bit collapses it to a 2-state value ```

---

## Pitfalls to watch
- Do not treat `bit` as a faster spelling of `logic` with no trade-off
- If you use `bit` in the wrong place
- On the other hand
- A good rule of thumb is this

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser lab
- In the real SystemVerilog track
- When you are ready, take the short quiz, then continue to the always-comb, always-ff

