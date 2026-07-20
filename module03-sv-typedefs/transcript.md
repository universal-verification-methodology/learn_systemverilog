# Module 03 — Typedef / enum / struct

**Module id:** module03-sv-typedefs  
**Lab:** sv-typedefs  
**Tracks:** A · B

## Slide 1 — Typedef / enum / struct

SystemVerilog lets you name types and group related fields so your RTL reads like the design you have in mind. A `typedef` gives a friendly name to an existing type. An `enum` gives readable labels to state values. A `struct` groups fields together—and when it is packed, those fields form one bit vector. This module is about choosing the right construct so your code stays clear and your widths stay honest.

## Slide 2 — Name types, label states, pack fields

Here is the core idea. Use `typedef` when you want a reusable type alias, like naming an eight-bit byte or a bus of four bytes. Use `enum` when a signal represents a small set of named states, such as idle, load, run, and done. Use a packed `struct` when several fields should travel as one vector—valid, opcode, and data in a single packet type. An unpacked struct keeps separate members and cannot be assigned as one flat vector. The distinction matters for ports, assignments, and synthesis.

## Slide 3 — Browser lab

![Typedef lab starter](assets/lab-starter.png)

In the browser lab track, open the typedef lab and load the starter. You will see the challenge area, a mode picker for typedef, enum, packed struct, and unpacked struct, and a code preview with layout notes. Start with the auto enum preset and read how IDLE through DONE map to values on a two-bit base type. Then switch to packed struct and notice how the fields concatenate with the first member at the most significant end. The lab guides the details; your job is to connect each construct to how storage and bit layout actually work.

## Slide 4 — Real SV practice

In the real SystemVerilog track, write a tiny sketch that declares a state enum and a packed packet struct. Keep it minimal: a typedef enum for states, a typedef struct packed for a small bus, and one variable of each type. The point is not a full FSM. You are practicing how to name types once and reuse them everywhere the design needs that shape.

```systemverilog
// typedef_demo.sv — enum state + packed packet
typedef enum logic [1:0] {
  IDLE, LOAD, RUN, DONE
} state_t;

typedef struct packed {
  logic       valid;
  logic [2:0] opcode;
  logic [7:0] data;
} pkt_t;

module typedef_demo;
  state_t st;
  pkt_t   p;
endmodule
```

## Slide 5 — Pitfalls to watch

Do not confuse `typedef` with declaring a variable—typedef only names a type; storage appears when you declare a signal. Do not assume an unpacked struct can be assigned like a single vector; only packed structs concatenate into one bit range. Watch enum base width: if your largest value needs more bits, widen the base type. And remember packed struct member order: the first field listed is the most significant bits in the vector.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser lab, compare auto enum with explicit enum values, then contrast packed and unpacked struct layout. In the real SystemVerilog track, write a tiny `.sv` sketch with a typedef enum and a packed struct. When you are ready, take the short quiz, then continue to multi-dimensional arrays in the next module.
