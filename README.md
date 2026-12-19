# graft-schema-generator

A deterministic architecture-schema generator that turns a declarative JSON specification into opaque PNG and SVG files, then rejects unreadable layouts.

## Use it in AFE

Add this repository as a Graft in AFE (git URL). It brings capabilities only: skills a chat loads to generate, render and check architecture diagrams. It has no UI and asks for no key or sign-in.

## Toolchain

- **Nix flake** pins Python, Matplotlib, Pillow, pytest, just, jq, Git, and Node.js.
- **direnv + nix-direnv** load the development shell automatically.
- **just** exposes stable commands.
- **work/** is ignored and contains generated render scripts, images, SVGs, and QA reports.
- **PixiJS** is an optional future runtime for interactive 2D display. Deterministic exports remain server-side Python renders.

## Quick start

```sh
nix develop
just check
```

With direnv:

```sh
direnv allow
just render
```

Outputs:

- `work/webshop.png`
- `work/webshop.svg`
- `work/webshop.quality.json`

## Determinism

The JSON schema carries explicit coordinates and orthogonal routes. The renderer uses a fixed white canvas and stable dimensions. Each edge is rendered as one continuous polyline with rounded joins and a terminal arrowhead, eliminating segment gaps at corners. The validator blocks node overlaps, edge/node crossings, label/node collisions, and transparent PNG exports.

Run `just hash` twice in the same pinned Nix environment to verify stable artifacts.

## Skills

- `.agents/skills/schema-generator`: generation workflow and schema contract.
- `.agents/skills/visual-qa`: geometry and raster QA.
- `.agents/skills/grilling`: structured design questioning, from Matt Pocock's MIT-licensed `grilling` skill.
- `.agents/skills/writing-for-agents`: how to write skills and prompts agents follow.

## PixiJS decision

Use PixiJS only when the product needs pan/zoom, selection, animated live state, or thousands of interactive display objects. Keep image export on the deterministic renderer so CI and documentation do not depend on GPU/WebGL behavior.
