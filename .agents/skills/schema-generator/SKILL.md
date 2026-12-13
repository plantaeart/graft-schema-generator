---
name: schema-generator
description: Generate, edit, render, or review deterministic architecture diagrams from declarative JSON schemas into PNG and SVG. Use for system architecture diagrams, component interaction maps, or any `examples/*/schema.json` change.
---

# Schema generator

Source of truth: `examples/<name>/schema.json`. `work/` holds the copied renderer and generated outputs; never edit it.

1. Read `references/schema-format.md` before editing a schema.
2. If components, boundaries, or data flows are still undecided, run the `requirements-grilling` skill first.
3. Edit the schema with explicit absolute coordinates. Route each edge as orthogonal points through empty channels; the validator rejects edges that cross unrelated nodes.
4. Run `just check` after each material layout change. Done when it exits 0: tests pass and `work/ihm-architecture.quality.json` reports `"status": "PASS"`.
   - The justfile renders only `examples/ihm/schema.json`, set by its `example` and `out` variables. Rendering another schema means changing both.
5. Return `work/ihm-architecture.png`, `.svg`, and `.quality.json` only when status is `PASS`. On `FAIL`, fix the reported error types and repeat step 4.
6. Suggest PixiJS only for interactive, high-volume 2D runtime display. Documentation exports stay on the deterministic Python renderer.
