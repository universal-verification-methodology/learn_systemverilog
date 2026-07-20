# Module 01 — bit vs logic

**Module id:** module01-bit-vs-logic  
**Lab:** bit-vs-logic  
**Tracks:** A · B

## Slide 1 — bit vs logic

SystemVerilog gives you two very different signal types that look simple at first glance. `logic` can hold four states: zero, one, X, and Z. `bit` holds only zero and one. That difference matters because unknown and high-impedance values can stay visible in one case, and disappear in the other. This module is about learning when you want that visibility, and when a clean two-state type is enough.

## Slide 2 — Two-state versus four-state

Here is the core idea. Use `logic` when you want four-state behavior to remain visible in RTL or in X-aware checking. If an uninitialized value or a floating value appears, `logic` can keep that X or Z around long enough for you to notice it. `bit` is different: it is a two-state type, so assigning X or Z into it collapses the value to zero. That can be useful in some testbench situations, but it can also hide a bug if you expected an unknown to stay visible.

## Slide 3 — Browser lab

![Bit vs logic lab starter](assets/lab-starter.png)

In the browser lab track, open the bit-versus-logic lab and load the starter. You will see the challenge area, the controls that choose the target type and driven value, and the result panels that show what was stored and propagated. Start with the preset where `logic` receives X, then compare it with the preset where `bit` receives X. The point of the lab is not to memorize the whole interface. Instead, watch one thing closely: `logic` keeps the unknown visible, while `bit` turns it into a plain zero.

## Slide 4 — Real SV practice

In the real SystemVerilog track, write a tiny sketch that assigns the same source into both a `logic` variable and a `bit` variable. You are not building a full design here. You are making the type choice explicit so you can discuss what each declaration is allowed to represent. If a simulator is available, a quick compile is enough. Even without running a waveform, this small example forces you to say what information should survive the assignment.

```systemverilog
// bit_vs_logic_demo.sv — same source, different storage types
module bit_vs_logic_demo;
  logic src;
  logic keeps_unknown;
  bit   drops_unknown;

  assign keeps_unknown = src;
  assign drops_unknown = src;
endmodule

// Think about src = 1'bx or 1'bz:
// logic can preserve the 4-state value
// bit collapses it to a 2-state value
```

## Slide 5 — Pitfalls to watch

Do not treat `bit` as a faster spelling of `logic` with no trade-off. If you use `bit` in the wrong place, an X bug can quietly disappear before your checker sees it. On the other hand, do not force every variable to be four-state just because SystemVerilog allows it. A good rule of thumb is this: use `logic` for RTL signals and for debugging unknowns, and use `bit` when you intentionally want a clean two-state testbench value.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser lab, compare the `logic` and `bit` presets and explain what happens when X is assigned. In the real SystemVerilog track, write a tiny `.sv` sketch that uses both declarations and explain which one preserves unknown state. When you are ready, take the short quiz, then continue to the always-comb, always-ff, and always-latch module.
