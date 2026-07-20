# Module 00 — Welcome to SV design

**Module id:** module00-intro  
**Lab:** none (intro)  
**Tracks:** A · B (course setup)

## Slide 1 — Welcome to SV design

If you work with digital design and verification, you will eventually write SystemVerilog that others have to trust. This short clip welcomes you to the learn SystemVerilog path for design constructs, based on IEEE 1800—and it also shows how this course is meant to be used.

## Slide 2 — Why IEEE 1800 design matters

SystemVerilog design features are meant to improve how you express RTL: clarity, correctness, and maintainability. Even when you use a simulator or write a Makefile script, the details of your design syntax and your intent show up in compile results, warnings, and readability. Getting comfortable with the design-level constructs taught here pays off in every later lab.

## Slide 3 — Two tracks, one idea

Every module in this course offers two ways to practice. Track A is the real SystemVerilog experience: you write in your local editor, and you can optionally run a simulator. Track B is the browser lab track on the learning platform, where you get quick feedback without installing tools. You may do either track, or both—the usual rhythm is browser first for intuition, then Track A for muscle memory.

## Slide 4 — Set up the real SV track

For Track A, choose an editor that can comfortably edit `.sv` and `.v` files. If you want an extra self-check, you can also install a simulator that supports SystemVerilog design features, such as Icarus, Verilator, or the course-supported HDL simulator. Then open the learn SystemVerilog course materials in your workspace so you can refer back to the examples when you practice.

## Slide 5 — Set up the browser lab track

![SystemVerilog tools index](assets/tools-index.png)

For Track B, serve the learning platform locally with a simple web server from the monorepo root. Then open the tools index in your browser—you will see the full shelf of SystemVerilog labs this course uses. If you prefer not to run a local server, use the published tools site instead. Either way, your only job in the intro is to confirm you can reach the labs. The next module will point you at the first specific exercise.

## Slide 6 — How to move through modules

For each module, read the module README to see what you should be able to explain and practice. Pick a track—or do both—then complete the CHECKLIST. When you finish this intro, continue to the bit vs logic module, and start learning the design constructs you will use everywhere next.
