# Architecture

`examples/*/schema.json` is the source of truth. `src/schema_generator.py` validates and renders it. `just bootstrap` copies the exact renderer into the ignored `work/render_schema.py`, so execution happens in the disposable work area while the reviewed implementation stays in source control.

The `webshop` example shows the three layers a schema usually has: clients, services and data. PixiJS can replace the static renderer for high-volume interactive display without changing those boundaries.
