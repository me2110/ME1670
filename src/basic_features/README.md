# Seven Basic Features explainer

`index.html` is the master copy of the interactive explainer (Dec 11, 2026): extrude, revolve, fillet, chamfer, shell, loft and sweep. Each feature shows its plane and sketch rules (NEVER tags on the don'ts), swings to isometric, builds the solid, then shows third-angle orthographic views with numbered callouts. Play through runs every feature in turn. Full screen button and F key, as in the click-through players.

- One self-contained page. three.js 0.160.0 loads from cdn.jsdelivr.net.
- Published to the Pages repo at `basic-features/` by `src/clickthrough/publish_site.py` (both modes), and listed on the landing page from `site.json` `tools` with the thumbnail `thumbs/basic-features.png` (made by `make_thumb.py`, kept in the Pages repo, not here).
- Canvas: step `s24_basic_features_explainer.py` puts it in an iframe at the top of Identifying the Seven Basic Features. The still strips stay below it as the static and screen reader version.
- Hash links open one feature: `#extrude`, `#revolve`, `#fillet`, `#chamfer`, `#shell`, `#loft`, `#sweep`.
- Style follows `src/ME1670_Teaching_App_Style_Guide.md`.
