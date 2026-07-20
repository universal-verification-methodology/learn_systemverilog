# Module 08 — unique / priority case

**Module id:** module08-sv-case-unique  
**Lab:** sv-case-unique  
**Tracks:** A · B

## Slide 1 — unique / priority case

A plain case statement picks the first matching branch and says nothing about whether your decode is complete or whether branches overlap. SystemVerilog adds qualifiers that state your intent. A unique case promises mutually exclusive items and full coverage. A priority case promises ordered selection is intentional. This module is about writing case statements that match the hardware story you mean—and catching overlap or holes early.

## Slide 2 — Plain, unique, and priority

Here is the core idea. Plain case silently takes the first match; overlapping items can hide bugs. Unique case expects every selector value to hit exactly one branch, or a default—and tools warn if items overlap or if a value falls through. Priority case allows ordered overlap on purpose, but still expects every value to match something unless you use the zero-suffix form. Think of unique as a one-hot decoder contract, and priority as an if-else chain written with case syntax.

## Slide 3 — Browser lab

![Case unique lab starter](assets/lab-starter.png)

In the browser lab track, open the case-unique lab and load the starter. You will see the challenge area, a qualifier picker for plain, unique, and priority case, and item rows you can edit to create overlap or gaps. Start with the clean unique preset and confirm no warnings for any selector value. Then try the overlap preset and read the unique violation message. Switch to incomplete and priority presets to see how warnings differ. The lab guides the details; your job is to connect each qualifier to what the tool expects about overlap and coverage.

## Slide 4 — Real SV practice

In the real SystemVerilog track, write a tiny unique case over a two-bit selector with four non-overlapping branches. Keep it minimal: one input, one output, and a default only if you truly need it. The point is not a full FSM. You are practicing how to declare that exactly one branch should match for every legal selector value.

```systemverilog
// case_unique_demo.sv — mutually exclusive decode
module case_unique_demo (
  input  logic [1:0] sel,
  output logic [2:0] y
);
  unique case (sel)
    2'b00: y = 3'd1;
    2'b01: y = 3'd2;
    2'b10: y = 3'd4;
    2'b11: y = 3'd7;
  endcase
endmodule
```

## Slide 5 — Pitfalls to watch

Do not sprinkle unique on a case that intentionally overlaps—use priority instead. Do not forget a default or full item set when you promise unique coverage; a hole is a violation. Plain case is fine for quick sketches, but it will not warn when two items match or when nothing matches. And remember unique-zero and priority-zero variants: they relax the incomplete warning while keeping the overlap rules you chose.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser lab, compare clean unique, overlapping unique, and priority-with-overlap presets. In the real SystemVerilog track, write a tiny unique case decode and explain why the branches are mutually exclusive. When you are ready, take the short quiz, then continue to inside and wildcards in the next module.
