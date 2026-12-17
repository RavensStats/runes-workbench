"""The writing system the workbench names signs in, chosen with the SCRIPT setting.

`linear_a` (the default) is the Linear A catalogue built from the sign reader and Unicode.
The rune scripts take their catalogue from the inventories in research/runes/scripts/*.yaml:
one entry per rune, with its ID (e.g. `yf_fe`), name, transliteration and Unicode forms.
"""

import os
from functools import lru_cache
from pathlib import Path

import yaml  # PyYAML, installed with ultralytics

LINEAR_A = "linear_a"
INVENTORIES = Path(__file__).resolve().parents[2] / "research" / "runes" / "scripts"
# SCRIPT value -> inventory file in INVENTORIES
RUNE_SCRIPTS = {
    "elder_futhark": "elder_futhark",
    "younger_futhark": "younger_futhark",
    "medieval_runes": "medieval",
}
SCRIPTS = (LINEAR_A, *RUNE_SCRIPTS)


def active_script() -> str:
    """The SCRIPT setting; an unknown value is refused rather than silently read as Linear A."""
    script = os.getenv("SCRIPT", "").strip().lower() or LINEAR_A
    if script not in SCRIPTS:
        raise ValueError(f"SCRIPT={script!r} is not one of {', '.join(SCRIPTS)}.")
    return script


@lru_cache(maxsize=len(RUNE_SCRIPTS))
def rune_inventory(script: str) -> tuple[dict, ...]:
    """The runes of a rune script, in inventory order: id, name, translit, chars (one per form)."""
    data = yaml.safe_load((INVENTORIES / f"{RUNE_SCRIPTS[script]}.yaml").read_text("utf-8"))
    return tuple(
        {
            "id": sign["id"],
            "name": sign["name"],
            "translit": sign["translit"],
            "chars": [form["char"] for form in sign["forms"]],
        }
        for sign in data["signs"]
    )
