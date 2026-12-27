"""Add the PolyFlex spool to the Plus4's 0.4 mm catalogue, preserving other entries."""
import json
import sys
from pathlib import Path


def add(catalog):
    name = "Polymaker PolyFlex TPU95 True White"
    entry = dict(catalog["Generic TPU 95A"], filament_vendor="Polymaker",
                 filament_id="P70106", type="TPU", nozzle_temperature=[220, 235])
    for key, value in catalog.items():
        if key == name or value.get("filament_id") == entry["filament_id"]:
            if key != name or value != entry:
                raise ValueError("Existing PolyFlex name or ID conflicts with P70106")
    catalog[name] = entry
    return catalog


if __name__ == "__main__":
    print(json.dumps(add(json.loads(Path(sys.argv[1]).read_text())), indent=2))
