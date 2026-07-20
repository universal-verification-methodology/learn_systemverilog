# Module 11 — IEEE construct → version map

**Module id:** module11-ieee-version-map  
**Lab:** ieee-version-map  
**Tracks:** A · B

## Slide 1 — IEEE construct → version map

Verilog and SystemVerilog did not arrive all at once. Classic Verilog lives under IEEE 1364; SystemVerilog extensions live under IEEE 1800. When you read older IP, vendor docs, or a colleague’s snippet, it helps to know which era a construct belongs to. This module is literacy—not LRM legalese. You will map common constructs to 1364-1995, 1364-2001, or 1800 so you know what your tools must support.

## Slide 2 — Three eras, one timeline

Think in three buckets. Verilog-1995 gives you wire and reg, always at explicit sensitivity, and non-ANSI ports. Verilog-2001 adds ANSI ports, generate blocks, signed types, and always star for combo. SystemVerilog 1800 adds logic and bit, always_ff, always_comb, and always_latch, plus interfaces, packages, typedefs, unique case, SVA, and more. Most of this course lives in the 1800 bucket—but you will still see 1364 in the wild, and simulators often accept a mix. The map tells you when a feature is new, not every revision nuance.

## Slide 3 — Browser lab

![IEEE version map lab starter](assets/lab-starter.png)

In the browser lab track, open the IEEE version map lab and load the starter. You will see a timeline, a construct list tagged V95, V01, and SV, and filters to show one era at a time. Click logic and read that it arrives with IEEE 1800. Compare with wire and reg from 1995, then select always_ff and always_comb. Try the 1800-only filter and skim what this course has been teaching. The lab is the reference chart; your job is to connect names to standard numbers.

## Slide 4 — Real SV practice

In the real SystemVerilog track, write a tiny file that uses one 1800 construct you rely on daily—logic plus always_ff is enough—and add a comment naming its IEEE standard. Then add one line that would be classic 1364, such as wire, to show the contrast. You are not migrating a design here. You are practicing how to label what you write.

```systemverilog
// era_map_demo.sv — label the standard for each style
module era_map_demo (
  input  logic clk,   // IEEE 1800 — logic
  input  logic d,
  output logic q
);
  wire legacy_net;    // IEEE 1364 — wire still valid in SV

  always_ff @(posedge clk)  // IEEE 1800 — always_ff
    q <= d;
endmodule
```

## Slide 5 — Pitfalls to watch

Do not assume every tool default is 1800—some flows still gate features by language switch. Do not treat this map as a legal spec; later 1800 revisions refine details we lump into one SV bucket. And do not confuse 1364-2005 with 1800: SystemVerilog is its own standard number. When something fails to compile, check both the construct and the tool’s supported language mode.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser lab, filter 1800 only and name three constructs from this course. In the real SystemVerilog track, write a tiny sketch with a comment per construct naming 1364 versus 1800. When you are ready, take the short quiz, then continue to 1364-to-1800 migration in the next module.
