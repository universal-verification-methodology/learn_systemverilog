# Module 04 — Multi-dimensional arrays

**Module id:** module04-multi-dim-arrays  
**Lab:** multi-dim-arrays  
**Tracks:** A · B

## Slide 1 — Multi-dimensional arrays

SystemVerilog arrays can be more than a simple list of bits. The language distinguishes packed dimensions, which sit before the name and form one contiguous vector, from unpacked dimensions, which sit after the name and create separate elements. That distinction shows up everywhere in memory modeling, bus slicing, and port declarations. This module is about reading array declarations correctly and knowing when you have one bit vector versus a grid of separate values.

## Slide 2 — Packed before, unpacked after

Here is the core idea. Packed dimensions before the identifier concatenate into one vector—two words of four bits each become eight contiguous bits. Unpacked dimensions after the identifier make a grid of separate elements—you can index rows and columns, but you cannot assign the whole array to one flat vector. The mixed form is the classic memory pattern: a packed width for each word, and an unpacked depth for the address range. Read the declaration left to right: packed ranges bind to the name on the left; unpacked ranges index storage on the right.

## Slide 3 — Browser lab

![Multi-dim arrays lab starter](assets/lab-starter.png)

In the browser lab track, open the multi-dimensional arrays lab and load the starter. You will see the challenge area, a mode picker for packed, unpacked, and mixed layouts, and a visual grid that shows how bits are grouped. Start with the packed preset and notice one contiguous vector. Switch to unpacked and see separate cells instead of one bus. Then try the mixed memory preset—two four-bit words indexed by address. The lab guides the details; your job is to connect each declaration form to what you can legally assign and index.

## Slide 4 — Real SV practice

In the real SystemVerilog track, write a tiny sketch that declares one packed two-dimensional array and one mixed memory array. Keep it minimal: a packed grid for a wide bus slice, and a word-wide memory with an address dimension. The point is not a full RAM design. You are practicing how to read which dimension is packed and which is unpacked before you write indexing logic.

```systemverilog
// multi_dim_demo.sv — packed grid + mixed memory
module multi_dim_demo;
  logic [1:0][3:0] packed_grid;  // 8 contiguous bits
  logic [3:0]      mem [1:0];    // 2 words, 4 bits each

  assign packed_grid = 8'hA5;
  // mem is unpacked depth — no whole-array assign to one vector
endmodule
```

## Slide 5 — Pitfalls to watch

Do not treat packed and unpacked dimensions as interchangeable—they bind to the name in different places and mean different things. Do not try to assign an unpacked array wholesale to a single vector; only packed forms concatenate that way. Watch index order on packed arrays: the leftmost packed index is the most significant group. And when you model memory, the usual pattern is packed width plus unpacked depth—get that shape right before you write read and write logic.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser lab, compare packed, unpacked, and mixed presets and explain which ones form one vector. In the real SystemVerilog track, write a tiny `.sv` sketch with both a packed grid and a mixed memory declaration. When you are ready, take the short quiz, then continue to signed and unsigned width rules in the next module.
