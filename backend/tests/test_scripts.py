"""The SCRIPT setting: which catalogue the sign picker offers and which names the box editor saves."""

import pytest
from fastapi.testclient import TestClient

from backend.app import scripts
from backend.app.data_controller.correction_data_controller import catalogue_sign
from backend.app.main import app
from backend.tests.test_box_sets import copy, fake, owner, save  # noqa: F401 (fixtures)

# SCRIPT value -> (number of runes, a rune ID, its name, transliteration and first glyph)
RUNES = {
    "elder_futhark": (24, "ef_fehu", "fehu", "f", "ᚠ"),
    "younger_futhark": (16, "yf_fe", "fé", "f", "ᚠ"),
    "medieval_runes": (28, "md_e", "dotted íss", "e", "ᛂ"),
}


def catalogue(client: TestClient) -> dict[str, dict]:
    response = client.get("/corrections/catalogue")
    assert response.status_code == 200
    return {sign["sign"]: sign for sign in response.json()}


@pytest.mark.parametrize("value", ["", "linear_a", "LINEAR_A"])
def test_linear_a_is_the_default_and_unchanged(monkeypatch, value):
    monkeypatch.setenv("SCRIPT", value)
    assert scripts.active_script() == "linear_a"
    with TestClient(app) as client:
        signs = catalogue(client)
    assert signs["AB81"]["glyph"] == "\U00010642"
    assert signs["AB81"]["script"] == "linear_a" and signs["AB81"]["forms"] == []
    assert len(signs) >= 300 and not any(sign.startswith(("ef_", "yf_", "md_")) for sign in signs)
    assert catalogue_sign("ab081") == "AB81" and catalogue_sign("yf_fe") is None


def test_an_unknown_script_is_refused(monkeypatch):
    monkeypatch.setenv("SCRIPT", "klingon")
    with pytest.raises(ValueError, match="klingon"):
        scripts.active_script()


@pytest.mark.parametrize("script", list(RUNES))
def test_a_rune_script_offers_its_runes(monkeypatch, script):
    monkeypatch.setenv("SCRIPT", script)
    count, rune, name, translit, char = RUNES[script]
    with TestClient(app) as client:
        signs = catalogue(client)
    inventory = scripts.rune_inventory(script)
    assert list(signs) == [r["id"] for r in inventory]
    assert len(signs) == count
    assert "AB81" not in signs
    entry = signs[rune]
    assert entry["script"] == script and entry["reading"] == translit
    assert entry["glyph"] == entry["forms"][0] and entry["preview_url"] is None
    assert (entry["name"], entry["glyph"]) == (name, char)
    assert catalogue_sign(rune.upper()) == rune and catalogue_sign("AB81") is None


def test_younger_futhark_lists_both_forms_of_a_rune(monkeypatch):
    monkeypatch.setenv("SCRIPT", "younger_futhark")
    with TestClient(app) as client:
        assert catalogue(client)["yf_oss"]["forms"] == ["ᚬ", "ᚭ"]


@pytest.mark.parametrize("script", list(RUNES))
def test_the_box_editor_saves_a_rune_name_and_refuses_others(
    monkeypatch, owner, copy, fake, script
):  # noqa: F811
    monkeypatch.setenv("SCRIPT", script)
    _count, rune, name, translit, char = RUNES[script]
    body = save(owner, copy, {"op": "update", "box_id": 2, "sign": rune.upper()}).json()
    assert body["boxes"][1]["sign"] == rune  # stored as the inventory spells it
    sign = next(s for s in body["reading"]["signs"] if s["id"] == 2)
    assert (sign["label"], sign["reading"], sign["glyph"]) == (name, translit, char)

    refused = save(owner, copy | {"version": 1}, {"op": "update", "box_id": 1, "sign": "AB81"})
    assert (refused.status_code, refused.json()["detail"]) == (
        422,
        "AB81 is not a sign in the catalogue.",
    )
    assert fake.boxes[1]["sign"] == "AB81"  # unchanged
