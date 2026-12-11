#!/bin/sh
# Build a Spring 2027 package from the frozen baseline export (Dec 2, 2026).
# Usage: sh build.sh <baseline .imscc> <figure dir> <out .imscc>
#   figure dir: PNGs the steps need: pm_spline_define.png and pm_spline_handles.png (dd_figkit/figs_spline.py),
#   and the Individual Project figures (individual_project/figs.py),
#   and Multiview_-_Bracket_Orthographic_accessible.pdf (s12, Marty's Dec 4 bracket template),
#   and pm_global_link.png (s15, dd_figkit/figs_vars.py), pm_one_region.png (s16, dd_figkit/figs_regions.py),
#   and rectangular_hole_pattern.png, bolt_circle_pattern.png (s18, drawing_bp/figs_hole_patterns.py)
#   and a1_vblock_figures.zip plus VBlock_, Yoke_ and Thumbscrew_Multiview.pdf (s17, src/a1_vblock/pages)
#   and qsasm_a08_menu/dialog/zip.png, qsasm_a05_axes2.png, qsasm_asm_edge_face.png (s19, asm_page_bundle.py)
#   and asm_edge_face.png (s20, dd_figkit/figs_edge.py)
#   and mates_screw.png (s22, mates_intro/cards_d.py)
#   (s21, s23 and s24 point pages at players and the basic features explainer hosted on Pages (site.json); they need no figures here)
# Steps run in number order on a fresh unzipped copy of the baseline; nothing touches the baseline itself.
set -e
BASE="$1"; FIGS="$2"; OUT="$(realpath -m "$3")"
HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="$(mktemp -d)"; REF="$(mktemp -d)"
unzip -q "$BASE" -d "$WORK"; unzip -q "$BASE" -d "$REF"
python3 "$HERE/steps/s01_pm_splines.py" "$WORK" "$FIGS"
for s in "$HERE"/steps/s0[2-9]_*.py "$HERE"/steps/s[1-8][0-9]_*.py; do
  [ -f "$s" ] && python3 "$s" "$WORK" "$FIGS"
done
python3 "$HERE/patch_mastery.py" "$WORK" "$OUT" --no-zip
python3 "$HERE/steps/s90_mastery_visibility.py" "$WORK"
python3 "$HERE/verify.py" "$WORK" "$REF"
rm -f "$OUT"
(cd "$WORK" && zip -q -X "$OUT" imsmanifest.xml && zip -q -X -r "$OUT" . -x imsmanifest.xml)
python3 "$HERE/inventory.py" "$WORK" "${OUT%.imscc}_inventory.csv" 2>/dev/null
echo "built $OUT ($(du -m "$OUT" | cut -f1) MB); work folder $WORK"
