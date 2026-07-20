---
marp: true
title: Packages & import
paginate: true
---

# Packages & import

Large designs repeat the same type names, parameters, and helper functions in many files

---

## Declare once, import or qualify
- Here is the core idea
- A package holds reusable declarations
- A wildcard import brings every name from the package into the enclosing scope as a bare
- A selective import brings only one name
- If you skip import entirely
- Import is scoped to the region where it appears

---

## Browser lab
![Packages lab starter](assets/lab-starter.png)

---

## Real SV practice
- In the real SystemVerilog track
- Keep it minimal
- The point is not a full library
- You are practicing how shared names leave the package and enter module scope cleanly
- ```systemverilog // types_pkg.sv , shared declarations package types_pkg

---

## Pitfalls to watch
- Do not put synthesizable hardware structure inside a package
- Do not assume a wildcard import in one file automatically applies everywhere
- Do not import the wrong package and expect the right WIDTH to appear
- And remember

---

## Your turn
- Complete the checklist for at least one track, preferably both
- In the browser lab, compare wildcard import, selective import
- In the real SystemVerilog track
- When you are ready

