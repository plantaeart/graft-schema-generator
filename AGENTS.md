# graft-schema-generator

What this repo does: it turns a declarative JSON schema (explicit coordinates and orthogonal routes) into opaque PNG and SVG architecture diagrams, then rejects unreadable layouts: node overlaps, edges crossing nodes, labels over nodes, transparent PNGs. The same input always gives the same output.

The skills in `.agents/skills/` hold the how-to: `schema-generator` (workflow and schema contract), `visual-qa` (geometry and raster gate), `grilling` (settle the components and flows first), `writing-for-agents` (writing skills). `afe-*` skills cover shipping and verifying a change.

- Source of truth: `examples/<name>/schema.json`. Renderer and validator: `src/schema_generator.py`. `work/` is generated and ignored: never edit it.
- `just check` runs the tests and validates the example; it must exit 0 before you hand over.
- Third-party skills are installed from skills.sh or the sanctuary repo; never edit an installed copy.
