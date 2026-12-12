# Certification-style item banks

Graded CSWA and CSWP style quiz banks built from drawing families. Plan, decisions and status: `ME1670_Cert_ItemBank_Architecture.md`.

- `itembank.py <family.yaml>`: samples valid variants, measures mass in CadQuery, audits feature sensitivity, writes `sweep.csv`.
- `families/<family>/`: `family.yaml` (variables, ranges, tolerance, items), `<family>_model.py` (CadQuery model with `build`, `valid`, optional `volume_cut`), `<family>_drawing.py` (drawkit exam sheets), `sweep.csv` (the answers).

Setup: `pip install --break-system-packages cadquery trimesh manifold3d pyyaml pypdf`, fonts from `src/dd_figkit/setup_fonts.sh`, and any purchased-part STEP files copied in from Dropbox (they stay out of the repo).

Run (Tank): `python3 itembank.py families/tank/family.yaml`, then `FONTCONFIG_FILE=~/fonts.conf python3 families/tank/tank_drawing.py <out>` and `... <out> --variants`.
