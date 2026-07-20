# Module 09 — inside / wildcards

**Module id:** module09-sv-inside  
**Lab:** sv-inside  
**Tracks:** A · B

## Slide 1 — inside / wildcards

Comparing a value against several legal codes or a bit pattern with don't-cares can get noisy fast. SystemVerilog gives you two concise forms. The inside operator tests set membership, including ranges. Wildcard equality uses question-mark compares so X and Z on the right-hand side can mean "don't care." This module is about writing readable membership tests and pattern matches without a long chain of logical ORs.

## Slide 2 — Sets and don't-care compares

Here is the core idea. An inside expression is true when the left-hand value matches any item in the set—individual values, comma-separated lists, or inclusive ranges in square brackets. For example, eight inside zero, one, and the range eight through ten is a compact legal-value test. Wildcard equality uses double-equals question-mark or not-equals question-mark. On the right-hand side, question marks and X or Z bits are ignored when deciding if the pattern matches. Ordinary equality does not give you that flexibility.

## Slide 3 — Browser lab

![Inside lab starter](assets/lab-starter.png)

In the browser lab track, open the inside lab and load the starter. You will see the challenge area, a mode picker for inside versus wildcard compare, and result panels that show hit or miss. Start with the inside hit preset where eight is tested against a set that includes the range eight through ten. Then try the inside miss preset and see why two fails. Switch to wildcard mode and compare a value against a pattern with question marks in the bit positions you do not care about. The lab guides the details; your job is to connect each operator to the membership or pattern question it answers.

## Slide 4 — Real SV practice

In the real SystemVerilog track, write a tiny sketch that uses inside for a legal opcode set and one wildcard compare for a masked pattern. Keep it minimal: one four-bit value, one inside set with a range, and one question-mark compare. The point is not a full decoder. You are practicing how to express "is this value in the allowed set" and "does this pattern match with don't-cares" in readable SystemVerilog.

```systemverilog
// inside_demo.sv — set membership + wildcard pattern
module inside_demo;
  logic [3:0] a = 4'd8;
  logic [3:0] b = 4'b1010;
  logic hit, wild;

  assign hit  = a inside {4'd0, 4'd1, [8:10]};
  assign wild = (b ==? 4'b1?0?);
endmodule
```

## Slide 5 — Pitfalls to watch

Do not confuse inside with case—inside is an expression for membership, not a branching statement. Do not put wildcards on the left of question-mark equality; the LRM puts don't-care behavior on the right-hand pattern. Ranges inside a set are inclusive on both ends, so off-by-one mistakes still happen if you misread the bounds. And remember: if you need strict four-state matching with no don't-cares, ordinary equality is still the right tool.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser lab, explain the inside hit and miss presets, then try one wildcard pattern match. In the real SystemVerilog track, write a tiny sketch with inside and one question-mark compare. When you are ready, take the short quiz, then continue to checker and bind in the next module.
