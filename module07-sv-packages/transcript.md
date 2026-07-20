# Module 07 — Packages & import

**Module id:** module07-sv-packages  
**Lab:** sv-packages  
**Tracks:** A · B

## Slide 1 — Packages & import

Large designs repeat the same type names, parameters, and helper functions in many files. SystemVerilog packages let you declare those shared items once and reuse them across modules. An import then brings package names into your current scope—or you can refer to them explicitly with the package scope operator. This module is about organizing reusable declarations without scattering copies through every module.

## Slide 2 — Declare once, import or qualify

Here is the core idea. A package holds reusable declarations: parameters, typedefs, functions, and constants—not RTL structure like always blocks or module instances. A wildcard import brings every name from the package into the enclosing scope as a bare identifier. A selective import brings only one name. If you skip import entirely, you can still use package-name double-colon item-name anywhere you need it. Import is scoped to the region where it appears, usually at the top of a module or compilation unit.

## Slide 3 — Browser lab

![Packages lab starter](assets/lab-starter.png)

In the browser lab track, open the packages lab and load the starter. You will see the challenge area, an import-mode picker, and a scope table that shows which bare names are visible in the module. Start with wildcard import and notice that WIDTH, byte_t, and helper functions resolve without a prefix. Then try selective import and see that only the imported name is bare-visible. Switch to package-scope-only mode and read how double-colon qualification works without any import. The lab guides the details; your job is to connect each import style to what the compiler can see.

## Slide 4 — Real SV practice

In the real SystemVerilog track, write a tiny package with one parameter and one typedef, then use it from a module with a selective import. Keep it minimal: a types package, one imported WIDTH parameter, and one signal declaration that uses it. The point is not a full library. You are practicing how shared names leave the package and enter module scope cleanly.

```systemverilog
// types_pkg.sv — shared declarations
package types_pkg;
  parameter int WIDTH = 8;
  typedef logic [WIDTH-1:0] byte_t;
endpackage

module pkg_demo;
  import types_pkg::WIDTH;
  logic [WIDTH-1:0] data;
endmodule
```

## Slide 5 — Pitfalls to watch

Do not put synthesizable hardware structure inside a package—packages share declarations, they do not replace modules. Do not assume a wildcard import in one file automatically applies everywhere; import scope is local. Do not import the wrong package and expect the right WIDTH to appear—qualify with the correct package name when in doubt. And remember: explicit package-scope syntax is often clearer in large projects than importing everything.

## Slide 6 — Your turn

Complete the checklist for at least one track—preferably both. In the browser lab, compare wildcard import, selective import, and package-scope-only access. In the real SystemVerilog track, write a tiny package and import at least one name into a module. When you are ready, take the short quiz, then continue to unique and priority case in the next module.
