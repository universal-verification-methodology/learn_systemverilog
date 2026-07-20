# Module 10 — Checker / bind

**Module id:** module10-sv-checker  
**Lab:** sv-checker  
**Tracks:** A · B

## Slide 1 — Checker / bind

Design RTL and verification checks serve different jobs. A module describes hardware you synthesize. A checker describes properties you want to hold—assertions about request and acknowledge timing, for example. The bind directive lets you attach a checker to a target instance without editing the design-under-test source. This module is about keeping checks reusable and separate from the RTL you ship.

## Slide 2 — Checkers attach, they are not the DUT

Here is the core idea. A checker is a reusable verification unit: it can contain assert, assume, and cover properties, but it is not a replacement for a synthesizable module. Bind connects a checker instance to an existing module instance by name, wiring clocks and signals through ports. That means you can add or remove checks in a verification layer instead of sprinkling assertions through every RTL file. Inline asserts in the DUT are fine for tiny local checks, but bind scales better when the same property should ride along with many instances.

## Slide 3 — Browser lab

![Checker bind lab starter](assets/lab-starter.png)

In the browser lab track, open the checker-bind lab and load the starter. You will see the challenge area, view pickers for the DUT, checker, bind attach, and misuse examples, and a topology sketch that shows what connects to what. Start with the bind attach view and read how req_ack_chk hooks onto the fifo instance. Compare that with inline asserts mixed into the DUT source, then look at the misuse preset that treats a checker like the design. The lab guides the details; your job is to see checker as verification layer, not synthesizable RTL.

## Slide 4 — Real SV practice

In the real SystemVerilog track, write a tiny checker with one assert property and a bind statement that attaches it to a module instance. Keep it minimal: clock, reset, request, acknowledge, and a property that ack follows req within a few cycles. The point is not a full formal proof. You are practicing how to declare the checker once and bind it without opening the DUT file.

```systemverilog
// req_ack_chk.sv — checker + bind sketch
checker req_ack_chk (
  input logic clk, rst_n,
  input logic req, ack
);
  assert property (@(posedge clk) disable iff (!rst_n)
    req |-> ##[0:2] ack);
endchecker

bind fifo req_ack_chk chk_i (
  .clk(clk), .rst_n(rst_n), .req(req), .ack(ack)
);
```

## Slide 5 — Pitfalls to watch

Do not instantiate a checker where you meant a synthesizable module—the roles are different. Do not assume bind magically finds signals; you still connect ports explicitly. Inline asserts are convenient for one-off checks, but they can clutter RTL if every module grows its own verification section. And remember: this course teaches design constructs; full UVM and formal flows live elsewhere. Here the goal is literacy—know what checker and bind are for.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser lab, compare bind attach with inline asserts and explain the misuse example. In the real SystemVerilog track, write a tiny checker and bind statement for a simple req-ack property. When you are ready, take the short quiz, then continue to the IEEE construct version map in the next module.
