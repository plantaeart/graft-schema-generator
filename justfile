set shell := ["bash", "-euo", "pipefail", "-c"]

example := "examples/ihm/schema.json"
out := "work/ihm-architecture"

bootstrap:
    mkdir -p work
    cp src/crepo_schema.py work/render_schema.py

render: bootstrap
    PYTHONPATH=src python work/render_schema.py render {{example}} --output {{out}}

validate: render
    PYTHONPATH=src python work/render_schema.py validate {{example}} --output {{out}}

test:
    PYTHONPATH=src pytest -q

check: test validate

clean:
    rm -rf work/*
    touch work/.gitkeep

hash: render
    sha256sum {{out}}.png {{out}}.svg {{out}}.quality.json
