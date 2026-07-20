# Module 06 — Interfaces & modports

**Module id:** module06-sv-interfaces  
**Lab:** sv-interfaces  
**Tracks:** A · B

## Slide 1 — Interfaces & modports

When a block talks over several related signals—clock, reset, valid, ready, and data—it is easy for port lists to sprawl. SystemVerilog interfaces let you bundle those signals once and pass the bundle as a single connection. Modports then give each role its own view with the right directions. This module is about grouping a bus cleanly and wiring producer and consumer modules without direction mistakes.

## Slide 2 — Bundle once, view by role

Here is the core idea. An interface declares the shared signals in one place. A modport names a role—source or destination—and assigns input or output direction to each member for that role. The producer uses the source modport: it drives valid and data, and receives ready. The consumer uses the destination modport: it receives valid and data, and drives ready. Clock and reset are typically inputs on both sides. If both modules connect through the same modport, directions collide and the connection is wrong.

## Slide 3 — Browser lab

![Interfaces lab starter](assets/lab-starter.png)

In the browser lab track, open the interfaces lab and load the starter. You will see the challenge area, a view picker for the bundle, source modport, and destination modport, and a connection diagram that checks whether directions complement. Start with the interface bundle, then switch to the source and destination views and read which signals are inputs versus outputs on each side. Try the connect preset and confirm producer uses source while consumer uses destination. The lab guides the details; your job is to see how one bundle supports two consistent role views.

## Slide 4 — Real SV practice

In the real SystemVerilog track, write a tiny sketch that declares a stream interface with source and destination modports, then connect a producer and consumer through complementary modports. Keep it minimal: clock, reset, valid, ready, and an eight-bit data field. The point is not a full protocol proof. You are practicing how to declare the bundle once and pass the correct modport into each module port.

```systemverilog
// stream_if.sv — bundle + complementary modports
interface stream_if;
  logic       clk, rst_n;
  logic       valid, ready;
  logic [7:0] data;

  modport src (
    input  clk, rst_n, ready,
    output valid, data
  );
  modport dst (
    input  clk, rst_n, valid, data,
    output ready
  );
endinterface
```

## Slide 5 — Pitfalls to watch

Do not connect both ends through the same modport—valid and ready directions will fight. Do not treat an interface as a replacement for good protocol thinking; it organizes wires, it does not prove correctness. Remember that modports are compile-time views: they document intent and catch direction errors early. This lab is a design sketch—clocking blocks, VIP, and virtual interfaces belong in verification courses, not here.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser lab, explain why source and destination modports are complementary, then spot the misuse when both ends use source. In the real SystemVerilog track, write a tiny `.sv` interface with two modports and connect two module instances. When you are ready, take the short quiz, then continue to packages and import in the next module.
