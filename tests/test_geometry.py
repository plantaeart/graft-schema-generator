from schema_generator import load, validate_geometry


def node(i, x, y):
    return {"id": i, "title": i, "x": x, "y": y, "w": 100, "h": 50}


def schema(nodes, edges=()):
    return {"canvas": {}, "groups": [], "nodes": nodes, "edges": list(edges)}


def test_example_schema_has_no_geometry_errors():
    assert validate_geometry(load("examples/webshop/schema.json")) == []


def test_overlapping_nodes_are_reported():
    errors = validate_geometry(schema([node("a", 0, 0), node("b", 50, 20)]))
    assert errors == [{"type": "node_overlap", "a": "a", "b": "b"}]


def test_edge_through_an_unrelated_node_is_reported():
    edge = {"id": "e", "from": "a", "to": "c", "points": [[50, 25], [450, 25]]}
    nodes = [node("a", 0, 0), node("b", 200, 0), node("c", 400, 0)]
    assert validate_geometry(schema(nodes, [edge])) == [
        {"type": "edge_crosses_node", "edge": "e", "node": "b"}
    ]


def test_label_inside_a_node_is_reported():
    edge = {"id": "e", "from": "a", "to": "b", "points": [[50, 25], [250, 25]], "label_pos": [250, 25]}
    nodes = [node("a", 0, 0), node("b", 200, 0)]
    assert [e["type"] for e in validate_geometry(schema(nodes, [edge]))] == ["label_over_node"]


def test_missing_top_level_key_fails_to_load(tmp_path):
    path = tmp_path / "s.json"
    path.write_text('{"canvas": {}, "groups": [], "nodes": []}')
    try:
        load(path)
    except ValueError as err:
        assert "edges" in str(err)
    else:
        raise AssertionError("load accepted a schema without edges")
