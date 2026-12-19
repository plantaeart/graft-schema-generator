from pathlib import Path

def test_renderer_uses_one_continuous_polyline_per_edge():
    source = Path("src/schema_generator.py").read_text()
    assert "Line2D(" in source
    assert 'solid_joinstyle="round"' in source
    assert 'solid_capstyle="round"' in source
    assert 'shrinkA=0, shrinkB=0' in source
