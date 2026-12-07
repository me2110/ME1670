"""A1 Yoke follow-up: tolerance stack-up between the yoke and the V-block. Writes body.html; wrap with ../ykp/wrap.py."""
from layout import nat
NAVY = '#003057'; RED = '#b3261e'; GRN = '#03893d'; BLUE = '#1f5fbf'; GRAY = '#5b6470'
th = 'style="border: 1px solid #c9d2dc; padding: 6px 10px; text-align: left; background-color: #e8edf3;"'
td = 'style="border: 1px solid #c9d2dc; padding: 6px 10px;"'
tdr = 'style="border: 1px solid #c9d2dc; padding: 6px 10px; text-align: right;"'
def note(kind, inner):
    bg, bc = {'tip': ('#E8F0FB', BLUE), 'hint': ('#FBEAE8', RED), 'check': ('#eef7f1', GRN)}[kind]
    return f'<div style="padding: 6px 12px; margin: 10px 0 16px 0; background-color: {bg}; border-left: 5px solid {bc};">{inner}</div>'
def fig(src, alt): return f'<p style="margin: 0 0 6px 0;">{nat(src, alt, False, 2)}</p>'
def table(head, rows, right=()):
    h = ''.join(f'<th {th}>{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td {tdr if i in right else td}>{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 14px;"><tbody><tr>{h}</tr>{b}</tbody></table>'
def neg(t): return f'<strong style="color: {RED};">{t}</strong>'
def pos(t): return f'<strong style="color: {GRN};">{t}</strong>'
SYM = lambda c, col='currentColor': f'<span style="display: inline-block; width: 1.3em; height: 1.3em; line-height: 1.25em; border: 1.5px solid {col}; border-radius: 50%; text-align: center; font-size: 0.85em; font-weight: bold;">{c}</span>'
DAT = lambda c: f'<span style="display: inline-block; width: 1.35em; height: 1.35em; line-height: 1.3em; border: 1.5px solid #1a1a1a; text-align: center; font-weight: bold;">{c}</span>'
L = lambda k: f'<strong style="color: {NAVY};">{k}</strong>'
out = []
F = fig
out.append('<p>In the V-Block Assembly lesson the yoke slides onto the block and Interference Detection finds nothing. That is only true for perfect parts. Both drawings carry the title block tolerance, ±0.1, on every dimension. This page checks whether every yoke and every V-block made within tolerance still assemble. They don\'t. You\'ll see why, one dimension at a time, and then fix the yoke.</p>')

out.append('<h2>Part 1: Tolerance and Clearance</h2>')
out.append('<p>These two words get mixed up constantly. They answer different questions.</p>')
out.append(F('stk2_tolerance.png', 'A V-block drawn 100 times actual on its width. A solid outline at the nominal 60 wide, dashed outlines at 59.9 and 60.1, and an orange tolerance zone between them on each side face. Dimensions below: 60.1 largest allowed, 60 nominal, 59.9 smallest allowed. Width 60 plus or minus 0.1 means anything from 59.9 to 60.1, total tolerance 0.2.'))
out.append('<p><strong>Tolerance</strong> is the acceptable variability of one dimension on one part. The number on the drawing is the <strong>nominal</strong>, here 60. Nobody can make a block exactly 60.000 wide, so the drawing also gives the <strong>limits</strong>: the upper limit 60.1 and the lower limit 59.9. The band between them is the <strong>tolerance zone</strong>, and its width, 0.2, is the total tolerance. A part with every dimension in its zone is <strong>within tolerance</strong> and passes inspection.</p>')
out.append(F('stk2_clearance.png', 'Three yokes on three V-blocks. Left, a narrow block with green gaps beside both legs: clearance plus 0.2, assembles. Center, faces touching: line to line, 0, just assembles. Right, a wide block overlapping both legs in red: interference minus 0.2, won\'t assemble.'))
out.append('<p>A <strong>fit</strong> is how two mating parts go together. One part provides a space, an <strong>internal feature</strong> such as the gap between the yoke legs. The other provides what fills it, an <strong>external feature</strong> such as the block width. <strong>Clearance</strong> is the space minus what fills it. Three terms cover every result:</p>')
out.append('<ul><li><strong>Clearance</strong>, positive: a gap between the faces. The parts assemble.</li><li><strong>Line to line</strong>, zero: the faces touch with no gap. The parts just assemble.</li><li><strong>Interference</strong>, negative: the parts would overlap. They won\'t assemble.</li></ul>')
out.append(F('stk2_eats.png', 'A number line from 59.8 to 60.2. A blue bar for the yoke space from 59.9 to 60.1 and a gray bar for the block width from 59.9 to 60.1, both centered on nominal 60. Worst case MMC, the tightest pair: smallest space 59.9 minus largest block 60.1 is minus 0.2. Worst case LMC, the loosest pair: 60.1 minus 59.9 is plus 0.2.'))
out.append('<p>Put them together and you see the problem. Both parts say 60, so the drawings promise line to line. But each part can land anywhere in its own tolerance zone. When the yoke comes out small and the block comes out big, they interfere, even though both are within tolerance. Tolerance eats clearance.</p>')
out.append('<p>The two extremes have names, based on how much material is left on each part:</p>')
out.append(table(['Term', 'Meaning', 'External feature (block width, yoke foot)', 'Internal feature (slot height, gap between the yoke legs)'], [
    ['<strong>MMC</strong> ' + SYM('M') + ', maximum material condition', 'The limit that leaves the most material on the part', 'Upper limit: 60.1', 'Lower limit: 11.9'],
    ['<strong>LMC</strong> ' + SYM('L') + ', least material condition', 'The limit that leaves the least material on the part', 'Lower limit: 59.9', 'Upper limit: 12.1']]))
out.append('<p>ASME Y14.5, the standard for engineering drawings, gives each condition a symbol: ' + SYM('M') + ' for MMC and ' + SYM('L') + ' for LMC. On a drawing they appear as modifiers in a feature control frame, which you\'ll meet with GD&amp;T. On this page they mark the two worst cases.</p>')
out.append(note('tip', '<strong>The rule for the rest of the page.</strong> <strong>Worst case MMC</strong> ' + SYM('M') + ' puts both parts at MMC: every space as small as allowed and everything that fills it as big as allowed. It gives the tightest the fit can be, the minimum clearance. <strong>Worst case LMC</strong> ' + SYM('L') + ' does the opposite and gives the loosest, the maximum clearance.'))

out.append('<h2>Part 2: The Four Fits</h2>')
out.append(F('stk_overview.png', 'Front view of the yoke on the V-block, with the lower right corner zoomed. The yoke legs straddle the block, the feet sit in the block side slots, and the yoke shoulders sit over the block top face. At nominal every fit is line to line.'))
out.append('<p>The yoke slides on along the length of the block, so only the front view matters. Zoom in on the right foot and four pairs of faces meet:</p>')
out.append(F('stk2_fits.png', 'Close-up of the right foot at nominal. Fit 4: shoulder above the block top face. Fit 1: leg inner face beside the block side. Fit 2: foot tip beside the slot floor. Fit 3: foot bottom above the slot bottom. All four are 0, line to line, at nominal.'))
out.append(F('stk_chains.png', 'The yoke and the V-block drawn apart with the drawing dimensions that set each fit, every dimension plus or minus 0.1. Yoke: 60 between the legs (fit 1), 48 between the foot tips (fit 2), 2X 12 feet (fits 3 and 4), 36 from the bottom to the horizontal centerline where the shoulders sit (fit 4). Block: width 60 (fits 1 and 2), 2X 6 slot depth (fit 2), 2X 12 slot height (fits 3 and 4), height 60 and 24 from the bottom to the slot (fit 4).'))
out.append('<p>Only dimensions that appear on a drawing can vary. The dimensions that together set one fit form a <strong>dimension chain</strong>, and adding up their tolerances is a <strong>tolerance stack-up</strong>. Each fit has its own chain:</p>')
out.append(table(['Fit', 'Space', 'What fills it', 'Dimensions in the chain'], [
    [L('1'), 'Yoke: 60 between the legs', 'Block: width 60', '2'],
    [L('2'), 'Yoke: 48 between the foot tips', 'Block: 60 − 6 − 6 = 48 between the slot floors', '4'],
    [L('3'), 'Block: slot height 12', 'Yoke: foot height 12', '2'],
    [L('4'), 'Yoke: 36 − 12 = 24 from foot top to shoulder', 'Block: 60 − 24 − 12 = 24 from slot top to top face', '5']]))
out.append('<h2>Find the Implied Datums</h2>')
out.append('<p>Before changing any dimension you need to know which end of it moves. Drawings use two kinds. A <strong>size dimension</strong> says how big a feature is, like the 12 slot height. A <strong>location dimension</strong> says where a feature is, measured from a reference face, like the 24 from the block bottom to the slot. That reference is a <strong>datum</strong>. When a location dimension changes, the datum holds still and the far end moves.</p><p>Y14.5 marks a datum with a <strong>datum feature symbol</strong>: a capital letter in a box, joined by a leader to a triangle that sits on the face. ' + DAT('A') + ' names datum A. Neither of our drawings has these symbols. You find the datums from the dimensions instead: the faces the dimensions are measured from are the part\'s <strong>implied datums</strong>. The figure adds the symbols they would get, A for the bottom faces and B for the left faces.</p>')
out.append(F('stk2_datums.png', 'The V-block and the yoke with each controlling dimension drawn from its start, a dot, to its end, an arrow. Datum faces in teal. Block: the bottom face, where the 60 height and the 24 start, and the left face, where the 60 width and the 30 to the centerline start; each 2X 6 starts at its own side face; the 12 starts at the slot bottom. Yoke: the bottom faces of the feet, where the 36 and the 2X 12 start, and the left leg inner face, where the 60 and the 30 to the hole axis start; the 48 has arrows at both ends because it is a size centered on the centerline.'))
out.append(table(['Part', 'Direction', 'Implied datum', 'How you know'], [
    ['V-block', 'Up and down', DAT('A') + ' Bottom face', 'The 60 height and the 24 to the slot are both measured from it. The 12 is measured from the slot bottom, which the 24 already located.'],
    ['V-block', 'Side to side', DAT('B') + ' Left face', 'The 60 width and the 30 to the centerline are measured from it. Each 2X 6 is measured from its own side face.'],
    ['Yoke', 'Up and down', DAT('A') + ' Bottom face (the foot bottoms)', 'The 36 to the centerline and the 2X 12 feet are measured from it.'],
    ['Yoke', 'Side to side', DAT('B') + ' Left leg inner face', 'The 60 between the legs and the 30 to the hole axis are measured from it. The 48 is a size dimension centered on the centerline, so it has no datum face of its own: both tips move.']]))
out.append(note('tip', '<strong>How the parts sit in every close-up.</strong> The block holds still on its datums, A and B. The yoke is pushed left until its datum B, the left leg inner face, touches block datum B, and pulled up until its feet touch the slot tops, as when the thumbscrew is tightened. The choice of datums never changes a fit\'s total. It only decides which side the clearance shows up on.'))
out.append('<p>Now take the dimensions one at a time. In each figure only one number changes, everything else stays at nominal, and you can watch which faces move and which fits feel it.</p>')

out.append('<h2>Fit 1: The Legs Around the Block</h2>')
out.append(F('stk2_dim_G.png', 'Yoke 60 between the legs, plus or minus 0.1, three front views. The left leg inner face, its datum, in teal, holds still. At 59.9 the right leg face moves in and overlaps the block side: fit 1 minus 0.1. At 60, line to line: fit 1 at 0. At 60.1 the leg moves out and leaves a gap: fit 1 plus 0.1.'))
out.append('<p>The yoke 60 is measured from the left leg, so the right leg moves. It is an internal feature: smaller squeezes the block, bigger lets it go.</p>')
out.append(F('stk2_dim_W.png', 'Block width 60, plus or minus 0.1, three front views. The left face, its datum, in teal, holds still. At 59.9 the right face and the right slot floor move in: fit 1 plus 0.1 and fit 2 plus 0.1. At 60.1 both move out and overlap the right leg and foot tip: fit 1 minus 0.1 and fit 2 minus 0.1.'))
out.append('<p>The block width is the external feature that fills it, so it works the other way. The width is measured from the left face, so the right face moves. Look closely: the right slot floor moves with it, because that slot\'s 6 is measured from the right face. That is why block width shows up again in the dimension chain for fit 2.</p>')
out.append(F('stk2_sum_A.png', 'Fit 1 tolerance stack-up: yoke 60 plus or minus 0.1, block width 60 plus or minus 0.1. Total from minus 0.2 to plus 0.2.'))

out.append('<h2>Fit 2: The Foot Tips Against the Slot Floors</h2>')
out.append(F('stk2_dim_tips.png', 'Yoke 48 between the foot tips, plus or minus 0.1. It is centered on the yoke centerline, so both tips move half the change. At 47.9 the foot tip pushes into the slot floor: fit 2 minus 0.1. At 48.1 the tip pulls back from the floor: fit 2 plus 0.1.'))
out.append(F('stk2_dim_d.png', 'One block slot depth 6, plus or minus 0.1, measured from the right side face. The left slot stays at nominal. At 5.9 the slot is shallower, the floor moves out and hits the foot tip: fit 2 minus 0.1. At 6.1 the slot is deeper and the floor moves away: fit 2 plus 0.1.'))
out.append('<p>A shallow slot leaves more block material, so 5.9 is the slot depth at MMC and it tightens fit 2. There is a slot on each side, and each one has its own ±0.1. Add the block width from fit 1 and fit 2 has four dimensions in its chain.</p>')
out.append(F('stk2_sum_B.png', 'Fit 2 tolerance stack-up: yoke 48, block width 60, block slot depth 6 left, block slot depth 6 right, each plus or minus 0.1. Total from minus 0.4 to plus 0.4.'))

out.append('<h2>Fit 3: The Foot in the Slot</h2>')
out.append(F('stk2_dim_f.png', 'Yoke foot height 12, plus or minus 0.1, measured from the yoke bottom. In the assembly the foot top stays on the slot top, so the yoke shifts. At 11.9 the foot is shorter and its bottom rises, leaving a gap at the slot bottom: fit 3 plus 0.1, and the shoulder rises above the block top: fit 4 plus 0.1. At 12.1 the foot bottom digs into the slot bottom and the shoulder drops into the block top: fit 3 minus 0.1 and fit 4 minus 0.1.'))
out.append('<p>On the yoke drawing the 12 is measured from the bottom datum, so on the part the foot top moves. In the assembly the foot top is held against the slot top, so the yoke rides down instead, and the whole yoke above the foot comes with it. One yoke number, two fits.</p>')
out.append(F('stk2_dim_slot_h.png', 'Block slot height 12, plus or minus 0.1. It is measured from the slot bottom, which stays put. At 11.9 the slot top drops, pulling the yoke down: the foot bottom hits the slot bottom, fit 3 minus 0.1, and the shoulder hits the block top, fit 4 minus 0.1. At 12.1 the slot top rises and both open up: fit 3 plus 0.1 and fit 4 plus 0.1.'))
out.append('<p>Here the slot changes size. Its bottom stays where the 24 locates it, and only its top moves. The yoke rides on the slot top, so the slot height moves the whole yoke up and down against the block top.</p>')
out.append(F('stk2_sum_C.png', 'Fit 3 tolerance stack-up: yoke foot height 12 and block slot height 12, each plus or minus 0.1. Total from minus 0.2 to plus 0.2.'))

out.append('<h2>Fit 4: The Shoulders Over the Block Top</h2>')
out.append(F('stk2_dim_S.png', 'Yoke 36 from foot bottom to shoulder, plus or minus 0.1, measured from the yoke bottom, in teal. At 35.9 the shoulder sits lower and hits the block top: fit 4 minus 0.1. At 36.1 it sits higher: fit 4 plus 0.1.'))
out.append(F('stk2_dim_H.png', 'Block height 60, plus or minus 0.1, measured from the block bottom, in teal. At 59.9 the top face drops away from the shoulder: fit 4 plus 0.1. At 60.1 the top face rises into the shoulder: fit 4 minus 0.1.'))
out.append(F('stk2_dim_loc.png', 'Block slot location 24, plus or minus 0.1, from the block bottom, in teal, to the slot bottom. At 23.9 the whole slot moves down and the yoke goes down with it, so the shoulder hits the block top: fit 4 minus 0.1. At 24.1 the slot and the yoke move up: fit 4 plus 0.1.'))
out.append('<p>Compare this with the slot height figure. The 24 is a location dimension: it moves the whole slot up and down without changing its size, so it only affects fit 4. The 12 is a size dimension: it changes the slot itself, so it affects fits 3 and 4. Both move the slot top, and the slot top is what the yoke hangs from.</p>')
out.append(F('stk2_sum_D.png', 'Fit 4 tolerance stack-up: yoke 36, yoke foot height 12, block height 60, block slot location 24, block slot height 12, each plus or minus 0.1. Total from minus 0.5 to plus 0.5.'))
out.append(note('hint', '<strong>Fit 4 has the longest dimension chain.</strong> Five dimensions, two on the yoke and three on the block. The longer the chain, the bigger the stack-up. Good drawings keep the chain short for fits that matter, by measuring from the datums that matter to the fit.'))

out.append('<h2>All at Once: Worst Case MMC ' + SYM('M') + ' and LMC ' + SYM('L') + '</h2>')
out.append('<p>Now put every dimension at once at its worst case. Sizes go to MMC or LMC. A location dimension like the 24 doesn\'t add or remove material, so take whichever limit tightens the fit for worst case MMC and the other for worst case LMC.</p>')
out.append(table(['Fit', 'Worst case MMC ' + SYM('M'), 'Worst case LMC ' + SYM('L')], [
    [L('1'), neg('59.9 − 60.1 = −0.2'), pos('60.1 − 59.9 = +0.2')],
    [L('2'), neg('47.9 − (60.1 − 5.9 − 5.9) = 47.9 − 48.3 = −0.4'), pos('48.1 − (59.9 − 6.1 − 6.1) = 48.1 − 47.7 = +0.4')],
    [L('3'), neg('11.9 − 12.1 = −0.2'), pos('12.1 − 11.9 = +0.2')],
    [L('4'), neg('(35.9 − 12.1) − (60.1 − 23.9 − 11.9) = 23.8 − 24.3 = −0.5'), pos('(36.1 − 11.9) − (59.9 − 24.1 − 12.1) = 24.2 − 23.7 = +0.5')]]))
out.append(F('stk2_worst.png', 'The close-up with every dimension at once, drawn 15 times actual. Left, both parts at worst case MMC: red overlaps, fit 4 minus 0.5, fit 1 minus 0.2, fit 3 minus 0.2, fit 2 minus 0.4. Right, both parts at worst case LMC: green gaps, fit 4 plus 0.5, fit 1 plus 0.2, fit 3 plus 0.2, fit 2 plus 0.4.'))
out.append('<p>Every fit interferes at worst case MMC, and each by exactly the total from its stack-up. Modeling mating parts to identical nominals only works when nothing is ever made.</p>')

out.append('<h2>Fix the Nominals</h2>')
out.append('<p>The block drawing stays as it is. The yoke is ours to change. Each fit needs its whole clearance range moved up until worst case MMC lands on 0, line to line, which means changing a yoke nominal by the fit\'s stack-up total:</p>')
out.append(F('stk2_shift.png', 'Four ranges on a clearance number line, old and new. Fit 1 shifts 0.2 to run 0 to plus 0.4: yoke 60 to 60.2. Fit 2 shifts 0.4 to run 0 to plus 0.8: yoke 48 to 48.4. Fit 3 shifts 0.2 to run 0 to plus 0.4: foot 12 to 11.8. Fit 4 shifts 0.5 to run 0 to plus 1.0: the shorter foot gives 0.2, then 36 to 36.3 gives the other 0.3.'))
out.append('<ul><li>Fits 1 and 2: the yoke internal features get bigger.</li><li>Fit 3: the foot is an external feature that goes into the slot, so it gets smaller.</li><li>Fit 4: the shorter foot already lifts the shoulder 0.2. The 36 grows 0.3 for the rest.</li></ul>')
out.append(table(['Fit', 'Yoke dimension', 'Old', 'New', 'Worst case MMC', 'Worst case LMC'], [
    [L('1'), 'between the legs', '60', '<strong>60.2</strong>', '60.1 − 60.1 = 0', pos('60.3 − 59.9 = +0.4')],
    [L('2'), 'between the foot tips', '48', '<strong>48.4</strong>', '48.3 − 48.3 = 0', pos('48.5 − 47.7 = +0.8')],
    [L('3'), 'foot height', '12', '<strong>11.8</strong>', '11.9 − 11.9 = 0', pos('12.1 − 11.7 = +0.4')],
    [L('4'), 'foot bottom to shoulder', '36', '<strong>36.3</strong>', '(36.2 − 11.9) − 24.3 = 0', pos('(36.4 − 11.7) − 23.7 = +1.0')]]))
out.append(F('stk2_fixed.png', 'The close-up with the yoke at the new nominals, drawn 15 times actual. Left, worst case MMC: all four fits are 0, line to line. Right, worst case LMC: fit 4 plus 1.0, fit 1 plus 0.4, fit 3 plus 0.4, fit 2 plus 0.8.'))
out.append('<p>Now every pair within tolerance assembles. The price is a larger maximum clearance: at worst case LMC, up to 1.0 at the shoulders. The width of each range never changed. Only tighter tolerances or a shorter dimension chain can shrink it.</p>')
out.append(note('check', '<strong>Line to line still means touching.</strong> The worst case pair just assembles. Parts you print need a small clearance on top of this, which is what the yoke\'s As Built configuration adds.'))

out.append('<h2>What Changes in the Yoke Model</h2>')
out.append(table(['Fit', 'Feature', 'Change'], [
    [L('1'), 'Cut-Extrude2, the slot', 'Center rectangle 60 → 60.2 wide.'],
    [L('2'), 'Boss-Extrude3 and Mirror1, the feet', 'Foot width 16 → 15.8, so the tips sit 48.4 apart.'],
    [L('3, 4'), 'Boss-Extrude3, the feet', 'Foot height 12 → 11.8.'],
    [L('4'), 'Boss-Extrude2, the base', 'Corner rectangle 36 → 36.3 tall. The top still hangs from the origin, so the legs grow down and the shoulders stay on the centerline.']]))
out.append('<p>The ring, the bore, the tab and the hole don\'t touch the block, so they stay as they are. The drawing changes to match: 60.2 between the legs, 48.4 between the foot tips, 2X 11.8 feet, 36.3 to the centerline, 80.3 overall height, and 30.1 from datum B, the left leg inner face, to the hole axis. Next you\'ll make these changes in the yoke.</p>')

body = '\n'.join(out)
assert '—' not in body and '–' not in body
open('body.html', 'w').write(body)
print(len(body))
