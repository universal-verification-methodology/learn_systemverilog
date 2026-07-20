# Module 05 — Signed / unsigned width

**Module id:** module05-signed-width  
**Lab:** signed-width  
**Tracks:** A · B

## Slide 1 — Signed / unsigned width

In SystemVerilog, the same bit pattern can mean two different numbers. Four ones in a four-bit value is fifteen if you read it unsigned, but minus one if you read it as two's-complement signed. Width rules and cast choices decide which interpretation applies in an expression. This module is about reading bits correctly, extending them safely, and avoiding surprise compares.

## Slide 2 — Same bits, different meaning

Here is the core idea. Unsigned arithmetic treats every bit as magnitude. Signed arithmetic uses the top bit as the sign in two's complement. When you widen a value, zero-extension fills with zeros—that preserves an unsigned reading. Sign-extension copies the top bit—that preserves a signed reading. SystemVerilog also gives you dollar-signed and dollar-unsigned casts to force how a value participates in a comparison or arithmetic operation. If you mix signed and unsigned operands without thinking, relational results can surprise you.

## Slide 3 — Browser lab

![Signed width lab starter](assets/lab-starter.png)

In the browser lab track, open the signed-width lab and load the starter. You will see the challenge area, controls for bit width and cast mode, and panels that show unsigned reading, signed reading, and extension results side by side. Start with four-bit all-ones and notice unsigned fifteen versus signed minus one. Then try zero-extend versus sign-extend to a wider width, and run a compare preset to see how casts change the outcome. The lab guides the details; your job is to connect the bit pattern to the number the tool reports.

## Slide 4 — Real SV practice

In the real SystemVerilog track, write a tiny sketch that declares one signed and one unsigned value with the same bit pattern, then compares them with and without an explicit cast. Keep it minimal: a four-bit literal, a dollar-signed cast, and a relational test. The point is not a full ALU. You are practicing how to state which interpretation you intend before the simulator evaluates the expression.

```systemverilog
// signed_width_demo.sv — same bits, two readings
module signed_width_demo;
  logic [3:0]       u = 4'b1111;
  logic signed [3:0] s = 4'b1111;

  logic cmp_u, cmp_s;
  assign cmp_u = (u < 4'd1);           // unsigned compare
  assign cmp_s = ($signed(u) < 4'd1); // force signed compare
endmodule
```

## Slide 5 — Pitfalls to watch

Do not assume Verilog will infer signedness for you—declare `signed` on the type or use an explicit cast when you need two's-complement behavior. Do not zero-extend a negative value when you meant sign-extend; the widened result will look like a large positive number. Do not compare signed and unsigned operands casually; widen and cast deliberately so both sides share one interpretation. And remember: matching bit width does not mean matching numeric meaning.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser lab, explain why four-bit all-ones is fifteen unsigned but minus one signed, then compare zero-extend and sign-extend. In the real SystemVerilog track, write a tiny `.sv` sketch with an explicit signed cast on a compare. When you are ready, take the short quiz, then continue to interfaces and modports in the next module.
