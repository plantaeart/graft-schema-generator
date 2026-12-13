from crepo_schema import load, validate_geometry

def test_ihm_schema_has_no_geometry_errors():
    assert validate_geometry(load("examples/ihm/schema.json")) == []
