import json
import pytest
import lotereya_data as ld


@pytest.mark.parametrize("data", [
    {"tickets": [], "tirage": {}},
    {"tickets": [1, 2, 3], "tirage": {}},
    {"tickets": [1, 2, 3, 7], "tirage": {7: 100}},
    {"tickets": [1, 2, 3, 7, 15, 42], "tirage": {7: 100, 15: 500, 42: 50}},
    {"tickets": [], "tirage": {50: 1000}},
])
def test_save_then_load(tmp_path, data):
    path = tmp_path / "lottery.json"
    ld.save_lottery(data, path)
    loaded = ld.load_lottery(path)
    assert loaded == data


def test_load_missing_file(tmp_path):
    path = tmp_path / "does_not_exist.json"
    data = ld.load_lottery(path)
    assert data["tickets"] == []
    assert data["tirage"] == ld.DEFAULT_TIRAGE


def test_load_invalid_json(tmp_path):
    path = tmp_path / "broken.json"
    path.write_text("{это не json", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        ld.load_lottery(path)