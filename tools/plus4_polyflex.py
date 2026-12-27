"""Register the external PolyFlex spool in QIDI's legacy slot lookup."""
from . import multi_color_controller as controller


def load_config(config):
    forward = controller.LEGACY_RFID_FILAMENT_ID_MAP
    reverse = controller.LEGACY_RFID_FILAMENT_ID_REVERSE_MAP
    if forward.get(51, "P70106") != "P70106" or reverse.get("P70106", 51) != 51:
        raise config.error("PolyFlex slot 51 conflicts with the QIDI material table")
    forward[51] = "P70106"
    reverse["P70106"] = 51
    return {"slot": 51, "filament_id": "P70106"}
