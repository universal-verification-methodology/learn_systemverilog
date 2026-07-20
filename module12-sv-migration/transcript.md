# Module 12 — 1364 → 1800 migration

**Module id:** module12-sv-migration  
**Lab:** sv-migration  
**Tracks:** A · B

## Slide 1 — 1364 → 1800 migration

Real projects rarely flip every file to SystemVerilog overnight. You inherit Verilog-2001 RTL, you add new blocks in 1800 style, and your tools must accept both during the transition. This module is a practical migration checklist—not a big-bang rewrite. You will compare classic 1364 idioms with their 1800 replacements and know when to reach for each.

## Slide 2 — Side-by-side idioms

The highest-value swaps are usually straightforward. Wire and reg become logic for most RTL signals. Always at posedge becomes always_ff for sequential intent. Always star becomes always_comb for combinational intent. Non-ANSI ports become ANSI ports with directions in the list. Localparams and typedefs replace magic numbers. Interfaces and packages organize ports and shared types once blocks grow. You do not need every file perfect on day one—pick the idioms that buy clarity and fewer tool warnings first.

## Slide 3 — Browser lab

![SV migration lab starter](assets/lab-starter.png)

In the browser lab track, open the migration lab and load the starter. You will see 1364-style and 1800-style panes side by side, a checklist of idioms, and buttons to jump to wire-reg-to-logic, always_ff, and always_comb examples. Walk the list, mark items done, and quiz yourself on the SV form. The lab shows the before and after; your job is to recognize which idiom you are looking at and name the 1800 replacement.

## Slide 4 — Real SV practice

In the real SystemVerilog track, take one small legacy-style fragment and rewrite it in 1800 style. Start with logic plus always_ff—enough to show you can migrate without changing behavior. Add a comment noting what changed and why.

```systemverilog
// migrate_demo.sv — 1364-style → 1800-style
module migrate_demo (
  input  logic clk,
  input  logic rst_n,
  input  logic d,
  output logic q
);
  // was: reg q; always @(posedge clk or negedge rst_n)
  always_ff @(posedge clk or negedge rst_n)
    if (!rst_n) q <= '0;
    else        q <= d;
endmodule
```

## Slide 5 — Pitfalls to watch

Do not replace every wire with logic blindly—multi-driver nets may still need wire. Do not rename always blocks without checking sensitivity and reset style. Do not mix 1364 and 1800 in one file without knowing your tool’s language switch. And migration is about readability and intent, not showing off every SV feature at once. Incremental, reviewable steps beat a risky wholesale paste.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser lab, finish the wire-reg-to-logic and always_ff items and explain one pitfall from the table. In the real SystemVerilog track, migrate a tiny always block and label the 1800 constructs you chose. When you are ready, take the short quiz, then continue to the course wrap in the next module.
