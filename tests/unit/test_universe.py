from mue.core.universe import Universe


def test_universe_has_unique_id_and_registries():
    first = Universe("A")
    second = Universe("B")
    assert first.id != second.id
    assert len(first.datasets) == 0
