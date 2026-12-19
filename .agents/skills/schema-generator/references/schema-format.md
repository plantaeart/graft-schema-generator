# Schema format

Renderer and validator: `src/schema_generator.py`. Example: `examples/webshop/schema.json`.

## Coordinates

- Absolute canvas units. Origin is bottom-left; y grows upward. For groups and nodes, `x, y` is the bottom-left corner.
- Explicit coordinates only; there is no layout engine. Same input gives the same output.

## Top level

- Required: `canvas` (`width`, `height`), `groups`, `nodes`, `edges`. A missing key fails the load.
- Optional: `title` (default `Schema`), `subtitle` (default empty).
- Rendered at 100 dpi, so the PNG is `canvas.width` by `canvas.height` pixels. The validator reports `dimensions` but does not compare them.

## Groups

- Required: `title`, `x`, `y`, `w`, `h`, `fill`, `stroke`.
- The title is drawn top-centre, inside the group.

## Nodes

- Required: `id`, `title`, `x`, `y`, `w`, `h`, `fill`, `stroke`.
- Optional: `lines` (strings, drawn under the title), `text` (text colour, default `#172033`).
- Overlapping node rectangles fail with `node_overlap`. Touching edges do not.

## Edges

- Required: `id`, `from`, `to`, `points`.
- `points`: ordered `[x, y]` pairs, at least two. The arrowhead points from the second-last point to the last.
- Orthogonal routing is a convention. The validator does not enforce it.
- Optional: `label` (text), `label_pos` (`[x, y]`, label centre), `color` (sets line and label colour; defaults `#53657a` for the line, `#334155` for the label).
- A `label` without `label_pos` crashes the renderer (`KeyError`). Always pair them.
- `from` and `to` are not checked against node ids. They exempt those two nodes from the crossing check.

## Validation

Errors go to the quality JSON. Any error, or `opaque: false`, sets `status` to `FAIL`.

- `node_overlap`: two nodes overlap.
- `edge_crosses_node`: an edge segment passes through an unrelated node.
- `label_over_node`: a `label_pos` lies inside a node.

The validator does not check edge-to-edge crossings, text overflow, or canvas dimensions. See `visual-qa`.
