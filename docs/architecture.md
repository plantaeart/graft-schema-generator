# Architecture

`examples/*/schema.json` is the source of truth. `src/crepo_schema.py` validates and renders it. `just bootstrap` copies the exact renderer into ignored `work/render_schema.py`, satisfying the requirement that execution occurs from the disposable work area while preserving the reviewed implementation in source control.

The IHM example separates SvelteKit design/runtime editors, C++ resource/runtime services, PostgreSQL persistent resources, and live simulation data. PixiJS can replace the Svelte DOM renderer for high-volume canvas visualization without changing the resource/service/database boundaries.
