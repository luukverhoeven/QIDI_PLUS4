# External TPU spools on the Plus4

The Plus4 interface draws seven material buttons over the original filament row. Keep the existing TFT and use the updated control, canvas and layout modules together. The original QIDI layout is unchanged.

| Button | Load command | Saved number | Reported ID | Nozzle range |
| --- | --- | --- | --- | --- |
| TPU | `LOAD_FILAMENT TYPE=TPU TEMP=230` | 50 | QFU01 | 200–250 °C |
| PolyFlex | `LOAD_FILAMENT TYPE=POLYFLEX95 TEMP=225` | 51 | P70106 | 220–235 °C |

Load commands heat the nozzle and feed filament. Selecting a button alone does neither. The macro saves the external spool after M604. Unload leaves the registration intact.

## Reinstall after an update

1. On an idle printer with heaters off, back up the three configuration files below and the installed screen modules. Check that the vendor has not reassigned material 51.
2. Run `python3 tools/add_polyflex.py filament-0.4.json > filament-new.json` on a copy of the printer catalogue. Review and install the output as `~/printer_data/config/filament-0.4.json`. Keep the original file until verification passes.
3. Copy `tools/plus4_polyflex.py` to `~/klipper/klippy/extras/` before enabling the updated `gcode_macro.cfg`. Merge the changes in that file and `officiall_filas_list.cfg` into the printer configuration. QIDI's controller needs the extra to translate number 51 to P70106. A catalogue entry alone may fall back to PLA.
4. Restart Klipper and wait for ready. Install the three UI modules in `~/plus4-screen/plus4screen/ui/` and restart the plus4-screen service.
5. For an already loaded PolyFlex spool, `SAVE_VARIABLE VARIABLE=filament_slot16 VALUE=51` sets metadata without heating. Verify Moonraker's `multi_color_controller.extra.filament_info` against the table and refresh the external spool in QIDI Studio. Verify the mapping before sending a job.

For rollback while idle, select a stock material number corresponding to the installed spool (50 for generic TPU), restore the saved configurations and screen modules, and restart both services. Remove the extra only after the configuration no longer references it. A vendor update may replace the catalogue or remove the extra.
