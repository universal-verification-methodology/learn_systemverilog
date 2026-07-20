# Module 02 — always_comb / ff / latch

**Module id:** module02-sv-always-procs  
**Lab:** sv-always-procs  
**Tracks:** A · B

## Slide 1 — always_comb / ff / latch

SystemVerilog gives you three procedural blocks that state intent more clearly than legacy Verilog always blocks. `always_comb` is for combinational logic. `always_ff` is for edge-triggered registers. `always_latch` is for intentional level-sensitive storage. This module is about picking the right block for the job, and spotting when an incomplete assignment turns combo logic into an accidental latch.

## Slide 2 — Three blocks, three intents

Here is the core idea. Use `always_comb` when every input change should update the output immediately, with no stored state between cycles. Use `always_ff` when you want a register that updates on a clock edge. Use `always_latch` only when you deliberately want a latch—and document why. The big pitfall is writing `always_comb` with an incomplete if statement: if you forget the else branch, tools infer a latch, and that is usually not what you wanted.

## Slide 3 — Browser lab

![Always procs lab starter](assets/lab-starter.png)

In the browser lab track, open the always-procs lab and load the starter. You will see the challenge area, a picker for the block type, and the generated code preview with intent checks. Start with the full `always_comb` preset, then switch to the incomplete-combo preset and read the latch warning. Compare that with the `always_ff` preset for a register template. The lab guides the details; your job is to connect each block name to the hardware behavior it implies.

## Slide 4 — Real SV practice

In the real SystemVerilog track, write a tiny sketch that shows one combinational mux in `always_comb` and one register in `always_ff`. Keep it minimal: a clock, a reset, an input, and an output. The point is not a full design. You are practicing how to declare intent in the block header so a reader—and a synthesis tool—knows what kind of hardware you mean.

```systemverilog
// always_procs_demo.sv — combo mux + registered output
module always_procs_demo (
  input  logic clk,
  input  logic rst_n,
  input  logic sel,
  input  logic a,
  input  logic b,
  output logic y
);
  logic next_y;

  always_comb begin
    if (sel) next_y = a;
    else     next_y = b;
  end

  always_ff @(posedge clk or negedge rst_n) begin
    if (!rst_n) y <= 1'b0;
    else        y <= next_y;
  end
endmodule
```

## Slide 5 — Pitfalls to watch

Do not use `always_comb` for registers, and do not use `always_ff` for pure combinational logic. Do not leave an `always_comb` branch incomplete unless you truly want a latch—and then use `always_latch` on purpose. Legacy `always @(*)` still works, but `always_comb` is clearer because it states combo intent and tools can check for latch hazards. And remember: blocking assignment in combo, nonblocking in sequential—that habit keeps simulation and synthesis aligned.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser lab, compare the full `always_comb` preset with the incomplete one and explain the latch warning. In the real SystemVerilog track, write a tiny `.sv` sketch with `always_comb` and `always_ff`. When you are ready, take the short quiz, then continue to typedef, enum, and struct in the next module.
