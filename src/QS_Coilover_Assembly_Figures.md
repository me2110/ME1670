---
status: figures built Nov 30 2026, SolidWorks captures and page build next
---

# QS Coilover: Assembly figure set (CadQuery)

Companion to `claude/QS_Coilover_Assembly_PagePlan.md`. All figures come from a STEP export of Marty's assembly (`Rebuild/claude/QS_Coilover_Assembly_export.step`, Spring in the Preloaded configuration). Code is in `claude/asm_figs_cadquery_bundle.py` (one file, sections marked `# ===== name =====`). Renderer is a numba z-buffer with Lambert shading and ink edges from the id, depth and normal buffers, so it also draws the half section. Roboto Regular and Bold.

## Colors
Cylinder blue (31,120,200), Nut red (220,30,30), Rod gray (176,172,166), Rod End pale blue (170,180,215), Spring Seat charcoal (70,72,78), Spring cream (240,236,226). Ghost parts pale gray (222,226,232). Balloons are the BOM item numbers 1 Cylinder, 2 Rod, 3 Rod End, 4 Spring Seat, 5 Preload Nut, 6 Spring.

## Files (all in the zip, PNG only)
- `asm_full` full assembly.
- `hdr_1_cyl` to `hdr_6_spring` part headers, one part colored, balloon, others pale gray and see-through where hidden. Shown at half size (about 930 wide).
- `asm_pic_01` to `asm_pic_14` Result pictures for the feature boxes. Step 9 also has `asm_pic_09_zoom`. Newest part colored, earlier parts pale gray.
- `asm_pic_15_compressed`, `_preloaded`, `_uncompressed` Final Check, overall length dimensions 298, 398, 418.
- `asm_phase_place`, `_rod`, `_nut`, `_spring` (ends with the Done row, 6 parts, 2454.7 g from SolidWorks), `_final` stacked sheets for The Build and the Final Check.
- `QS_Coilover_Assembly_figs_alt_text.md` alt text for every figure.
- `QS_Coilover_Part_Headers.html` header block to paste into each part page.

## Notes
- Part pages get the header at the top above the intro paragraph. Image is new, so it goes in the page's Canvas folder and through `canvas_swap.py`.
- Step 9 is a true half section, the one exception to "never cut the solid open". Nut positions in steps 8 to 11 are 15 + 3n mm so the thread teeth interleave.
- The Compressed and Uncompressed springs are regenerated in CadQuery (helix tube, 140 degree flats, rotated 73 degrees to match the exported flats). Volume at 260 is 140073 mm3 against 139332 in SolidWorks (0.5 percent), bounding box matches. The Preloaded row in the Final Check also uses the regenerated spring so all three rows match. Replace with SolidWorks captures when the capture session runs.
- Overall length is the axial extent, eye of the cylinder to the end of the rod end. Preloaded 398 matches the SolidWorks bounding box. Rod, Rod End and Spring Seat shift by (spring length minus 260), the Cylinder and Nut stay.
- Rerun order for a changed model. Export the assembly STEP, run `cache.py`, then `headers.py`, `stage.py`, `step9.py`, `final_cfg.py`, `compose.py`.
