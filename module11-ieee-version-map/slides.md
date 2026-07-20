---
marp: true
title: IEEE construct → version map
paginate: true
---

# IEEE construct → version map

Verilog and SystemVerilog did not arrive all at once

---

## Three eras, one timeline
- Think in three buckets
- Verilog-1995 gives you wire and reg, always at explicit sensitivity, and non-ANSI ports
- Verilog-2001 adds ANSI ports, generate blocks, signed types, and always star for combo
- SystemVerilog 1800 adds logic and bit, always_ff, always_comb
- Most of this course lives in the 1800 bucket, but you will still see 1364 in the wild
- The map tells you when a feature is new, not every revision nuance

---

## Browser lab
![IEEE version map lab starter](assets/lab-starter.png)

---

## Real SV practice
- Add a comment naming its IEEE standard
- Then add one line that would be classic 1364, such as wire, to show the contrast
- You are not migrating a design here
- You are practicing how to label what you write
- ```systemverilog // era_map_demo.sv

---

## Pitfalls to watch
- Do not assume every tool default is 1800
- Do not treat this map as a legal spec
- And do not confuse 1364-2005 with 1800: SystemVerilog is its own standard number
- When something fails to compile

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser lab, filter 1800 only and name three constructs from this course
- In the real SystemVerilog track
- When you are ready

