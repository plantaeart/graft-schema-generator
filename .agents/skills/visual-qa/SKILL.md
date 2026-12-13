---
name: visual-qa
description: Gate architecture-diagram renders on automated geometry and raster checks: node overlaps, edges crossing nodes, label collisions, transparent PNG output, and reproducible hashes. Use when validating or reviewing a rendered schema.
---

# Visual QA

Gate: `just validate` exits 0 and `work/ihm-architecture.quality.json` has `"status": "PASS"`. Anything else fails. Visual inspection supplements the gate; it never replaces it.

1. Run `just validate`. Read `work/ihm-architecture.quality.json`.
2. Fail on any error of type `node_overlap`, `edge_crosses_node`, or `label_over_node`, or on `"opaque": false`.
3. Confirm `dimensions` equals the schema's `canvas.width` and `canvas.height`. The validator does not compare them.
4. Open the PNG and inspect text size and fit, group hierarchy, whitespace, and route readability. The validator misses edge-to-edge crossings, and edges ending inside an unrelated node, so check for both here. Report visual findings with the JSON result; the gate status comes from steps 2 and 3.
5. When reproducibility matters (release, CI, or a user request), run `just hash` twice and confirm the three sha256 values match across runs.
6. Keep `work/ihm-architecture.quality.json` as the QA record, and cite its errors in the result.
