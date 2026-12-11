"""Dec 10 (Marty): the build plan as one step, one stage per sub-step. Each plan figure is a stack of equal rows split by
a grey rule, so a row is cut out as its own image. Exec'd from a tutorial's fix file with S, IMG and FIGALT in scope:
    split_plan(S, IMG, FIGALT, [(image name, row height), ...], [(card html, alt), ...], prefix)
The rows are taken in order across the images. Every old plan step (any step whose figure is one of the images) is
replaced by the new sub-steps, which start a step titled "The build plan"."""
from PIL import Image as _PImg


def split_plan(S, IMG, FIGALT, images, rows, prefix, sec='Build plan', pre=None):
    crops = []
    for name, h in images:
        im = _PImg.open(f'{IMG}/{name}.png').convert('RGB')
        n = round(im.height / h)
        for k in range(n):
            y0 = k * h + (3 if k else 0)   # skip the rule at the top of every row but the first
            y1 = min(im.height, (k + 1) * h - 2)
            crops.append(im.crop((0, y0, im.width, y1)))
    assert len(crops) == len(rows), (prefix, len(crops), len(rows))
    names = {n for n, _ in images}
    idx = [k for k, s in enumerate(S) if s.get('f') in names]
    assert idx and idx == list(range(idx[0], idx[-1] + 1)), (prefix, idx)
    new = []
    for k, (im, (html, alt)) in enumerate(zip(crops, rows)):
        key = f'{prefix}_plan_s{k + 1}'
        im.save(f'{IMG}/{key}.png', optimize=True)
        FIGALT[key] = alt
        new.append(dict(sec=sec, f=key, kind='ex', html=''))   # the row is labeled on the figure; card text would repeat it (Marty, Dec 10)
    new[0].update(gt='The build plan', g_new=True)
    for d in new[1:]: d['g_join'] = True
    S[idx[0]:idx[-1] + 1] = new
    return new
