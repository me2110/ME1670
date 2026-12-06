# Tutorial callout kit

`kit.py` draws the numbered markers, purple entered-text pills and zoomed insets on SOLIDWORKS screenshots for the A1 tutorial pages (V-Block, Yoke). Each page's `shots.py` imports `shot` from it. It is the master copy: copy it into a page's build folder rather than editing a page's copy.

Rules the pages follow:

- Typed entries always get a purple pill on top of the field (`t`).
- Small buttons or decorations get a zoomed inset (`z`) in open graphics space, never over the sketch or the part.
- An inset can come from a later capture when the earlier one shows the wrong state, or from a separate close-up image.
