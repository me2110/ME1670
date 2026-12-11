"""QS Coilover: Spring click-through (rebuilt Dec 11, 2026 from Marty's 08:35 to 08:56 Greenshot session).
Every click is a sub-step on its own full-window plate. Screen plates: Dropbox QS Coilover/Rebuild/claude,
2026-12-11 HH_MM_SS-Greenshot.png (1920 x 1080, dark theme), cropped to the top 1920 x 1040 as scr_HHMMSS.
Explainers from spring_ct_figs.py. Capture map: Rebuild/claude/Spring_capture_map.md and
src/clickthrough/capture_maps/Spring.md."""
from tutkit import S, FIGALT, ex, act, panel, I, OK, box, ring

PM_OK = ring(15, 232, 12)              # PropertyManager green check
FEAT_TAB = box(4, 119, 56, 136)
SKETCH_TAB = box(62, 119, 112, 136)
EXIT = box(4, 36, 52, 84)
SMART = box(58, 36, 110, 84)
LINE = box(120, 37, 142, 59)
LINE_ARROW = box(143, 40, 156, 56)
CIRCLE = box(160, 37, 183, 59)
CONVERT = box(318, 36, 362, 84)
REVOLVE = box(74, 36, 124, 84)
SWEEP = box(132, 40, 248, 58)
FULLY = box(1500, 1014, 1592, 1031)


def T(title):
    """Open a numbered step with this title on the next sub-step."""
    return dict(gt=title, g_new=True)


# Build plan
for k, alt in enumerate([
        "Stage 1, add: sweep the coils. A circle swept along a blue path line while it twists 10 turns.",
        "Stage 2, add: revolve the bottom flat, a green 140 degree arc that seats on the Spring Seat.",
        "Stage 3, add: revolve the top flat, the same 140 degree arc at the far end.",
        "Stage 4: three configurations that change only the path length, Uncompressed 280, Preloaded 260 and Compressed 160."], 1):
    ex("Build plan", f"sp_plan_s{k}", "", **(T('The build plan') if k == 1 else {'g_join': True}))
    FIGALT[f"sp_plan_s{k}"] = alt

# Read the drawing
D = "Read the drawing"
ex(D, "sp_dwg_full", "This is the <strong>coil spring</strong>. It sits between the Spring Seat and the Preload Nut and carries the load. As a model it is one sweep for the active coils, two short revolves for the flats at each end, and a table of three lengths. Read the drawing first.", **T('Read the drawing'))
for t, h in [
        ((91, 55, 500, 255), "<strong>Notes</strong>: millimeters, SAE 9254 spring steel, 10 active coils, lengths from the table, wound right hand."),
        ((1282, 73, 2300, 855), "<strong>Isometric view</strong>: the finished spring, ten coils with a flat at each end."),
        ((209, 491, 1409, 927), "<strong>Section C-C</strong> cuts the spring down its axis, so each pass of the wire shows as a small circle."),
        ((400, 422, 500, 465), "<strong>Ø8.5</strong>: the wire diameter."),
        ((2154, 1118, 2240, 1164), "<strong>Ø64</strong>: the inside diameter of the coils."),
        ((1609, 1131, 1745, 1176), "<strong>2X 140°</strong>: a flat 140° arc at each end. Seen from either end, the two flats line up."),
        ((227, 973, 1400, 1073), "<strong>A</strong> is the path length along the axis. <strong>B</strong> is the overall length, A plus one wire diameter."),
        ((113, 1585, 1523, 1727), "The <strong>length table</strong> gives A and B for each configuration: Uncompressed, Preloaded and Compressed.")]:
    act(D, "sp_dwg_full", "look", box(*t), h, fit=1, nocur=1)

# Set up the part
P = "Set up the part"
act(P, "scr_083512", "hover", box(2, 6, 118, 30), "Point at the <strong>SOLIDWORKS</strong> logo. The menus (File, View, Tools) slide out.", **T('Start a new part'))
act(P, "scr_083519", "hover", box(198, 6, 220, 30), f"Point at {I('standard__new')}<strong>New</strong> on the toolbar.")
act(P, "scr_083525", "click", box(198, 6, 220, 30), f"Click {I('standard__new')}<strong>New</strong>.")
act(P, "scr_083528", "click", box(676, 346, 792, 506), "Click <strong>Part</strong>.")
act(P, "scr_083528", "click", box(1028, 724, 1098, 742), "Click <strong>OK</strong>.")
act(P, "scr_083545", "click", box(1806, 1015, 1862, 1033), "Click the units at the bottom right of the status bar.", **T('Check the units'))
act(P, "scr_083545", "click", box(1700, 930, 1900, 948), "Pick <strong>MMGS (millimeter, gram, second)</strong>.")
act(P, "scr_083551", "rclick", box(48, 306, 180, 324), "Right-click <strong>Material &lt;not specified&gt;</strong> in the tree.", key="Right-click", kp=[300, 250],
    **T('Set the material to Alloy Steel'))
act(P, "scr_083551", "click", box(150, 318, 366, 338), f"Click {I('standard__edit_material')}<strong>Edit Material</strong>.")
act(P, "scr_083602", "click", box(640, 675, 720, 691), "Pick <strong>Alloy Steel</strong> in the list.",
    info="The drawing says SAE 9254. Alloy Steel (7700 kg/m³) is close enough for mass. Set it now, before the configurations, so all three share it.")
act(P, "scr_083602", "click", box(1162, 784, 1210, 802), "Click <strong>Apply</strong>.")
act(P, "scr_083607", "click", box(1228, 784, 1274, 802), "Click <strong>Close</strong>. The tree now reads Alloy Steel.")
act(P, "scr_083607", "click", box(286, 6, 308, 30), f"Click {I('standard__save')}<strong>Save</strong>.", **T('Save the part'))
act(P, "scr_083633", "type", box(456, 734, 1550, 750), "File name: type <strong>Spring</strong>. Save it with your other coilover parts.", key="Type Spring", kp=[700, 700], g_join=True)
act(P, "scr_083633", "click", box(1362, 894, 1434, 910), "Click <strong>Save</strong>.", g_join=True)

# Feature 1
F = "Feature 1 of 4: Sweep the Coils"
ex(F, "sp_feat1", f"<strong>Feature 1 of 4. Sweep the coils.</strong> <span class=\"add\">+ Add</span> {I('features__sweep')}Swept Boss/Base. A circle swept along a straight line while it twists makes a helix.")
FIGALT["sp_feat1"] = "Result: ten gray coils swept along a blue path line. Drawing: the Ø8.5 wire and the Ø64 inside diameter highlighted."
act(F, "scr_083700", "click", box(48, 328, 112, 346), "Click <strong>Front Plane</strong> in the tree.", **T('Sketch the path line'))
act(F, "scr_083712", "click", ring(756, 500, 12), "Click the blue frame of <strong>Front Plane</strong> in the graphics area. A context toolbar pops up.",
    pro="SolidWorks offers the commands that fit what you just clicked. Click a plane and its context toolbar offers Sketch, another way to start a sketch besides the Sketch tab.")
act(F, "scr_083712", "click", ring(955, 242, 14), f"Click {I('sketch__sketch_or_exit_sketch')}<strong>Sketch</strong> on that toolbar.")
act(F, "scr_083725", "click", LINE, f"Click {I('sketch__line')}<strong>Line</strong>.")
act(F, "scr_083727", "click", ring(1020, 520, 14), "Click the <strong>origin</strong> to start the path.")
act(F, "scr_083737", "type", box(1308, 583, 1353, 601), "Move right along X until the line snaps <strong>Horizontal</strong>. Type <strong>280</strong> in the box and press Enter.",
    key="Type 280, Enter", kp=[1420, 520])
act(F, "scr_083748", "look", FULLY, "<strong>Fully Defined</strong>. The 280 dimension went on with the line. This line is the path, Sketch1.")
act(F, "scr_083748", "click", EXIT, f"Click {I('sketch__sketch_or_exit_sketch')}<strong>Exit Sketch</strong>.")
act(F, "scr_083853", "click", box(48, 328, 112, 346), "Click <strong>Front Plane</strong> again for the profile.", **T('Sketch the profile circle'))
act(F, "scr_083855", "click", ring(114, 307, 14), f"Click {I('sketch__sketch_or_exit_sketch')}<strong>Sketch</strong>.")
act(F, "scr_083920", "click", CIRCLE, f"Click {I('sketch__circle')}<strong>Circle</strong>.")
act(F, "scr_083920", "click", ring(832, 438, 14), "Click <strong>above the origin</strong>, a little off to the side, for the center.")
act(F, "scr_083941", "click", ring(872, 438, 12), "Move out and click to finish the circle. Any size works.")
act(F, "scr_083944", "click", SMART, f"Click {I('relations_and_menus__smart_dimension')}<strong>Smart Dimension</strong>.", **T('Dimension the wire 8.5'))
act(F, "scr_083944", "click", ring(872, 438, 12), "Click the <strong>circle</strong>.")
act(F, "scr_083952", "click", box(646, 398, 746, 478), "Move left and click to place the dimension.", p=[716, 438])
act(F, "scr_084004", "type", box(552, 456, 700, 472), "Type <strong>8.5</strong>.", key="Type 8.5", kp=[640, 520])
act(F, "scr_084007", "click", ring(564, 416, 11), "Click the green check in the Modify box.")
act(F, "scr_084014", "click", LINE, f"Click {I('sketch__line')}<strong>Line</strong>.", **T('Tie the center above the origin'))
act(F, "scr_084014", "click", ring(834, 756, 14), "Click the <strong>origin</strong>.")
act(F, "scr_084021", "click", ring(832, 440, 12), "Click the <strong>center</strong> of the circle. The line snaps <strong>Vertical</strong>.")
act(F, "scr_084021", "type", box(700, 400, 960, 780), "Press <strong>Esc</strong> twice to end the Line tool.", key="Esc, Esc", kp=[1060, 600], nocur=1)
act(F, "scr_084028", "click", ring(834, 660, 12), "Click the <strong>line</strong>. The Line PropertyManager opens.", g_join=True)
act(F, "scr_084028", "click", box(36, 540, 140, 556), "Check <strong>For construction</strong>. The line turns into a dashed centerline, a helper that is not part of the profile.",
    hint="The vertical construction line holds the center straight above the origin. That replaces a Vertical relation, and you can see it.")
act(F, "scr_084037", "drag", ring(832, 510, 12), "Drag the center down. It only slides up and down the construction line.", key="Drag", arc=[832, 440, 832, 510, 0.6], kp=[960, 470])
act(F, "scr_084038", "drag", ring(832, 376, 12), "Drag it back up. One position is still free, so the next dimension sets it.", key="Drag", arc=[832, 510, 832, 376, 0.6], kp=[960, 440])
act(F, "scr_084433", "click", SMART, f"Click {I('relations_and_menus__smart_dimension')}<strong>Smart Dimension</strong>.", **T('Dimension the offset from the origin'))
act(F, "scr_084433", "click", ring(876, 354, 12), "Click the <strong>circle</strong>.")
act(F, "scr_084438", "click", ring(826, 792, 14), "Click the <strong>origin</strong>.")
act(F, "scr_084438", "click", box(900, 540, 1010, 660), "Move right and click to place the dimension.", p=[950, 600])
act(F, "scr_084449", "click", PM_OK, f"Click the green check {OK} to keep it for now.")
act(F, "scr_084641", "click", box(934, 560, 958, 640), "Click the dimension again.", **T('Measure to the near edge'))
act(F, "scr_084643", "click", box(48, 260, 92, 277), "Open the <strong>Leaders</strong> tab.")
act(F, "scr_084649", "click", box(90, 803, 128, 819), "Pick <strong>Min</strong> under <strong>Arc Condition</strong>.")
act(F, "scr_084651", "look", box(934, 580, 958, 670), "The dimension now runs to the <strong>nearest edge</strong> of the circle, not its center.",
    hint="Min measures to the nearest edge. Then 32 is half the Ø64 inside diameter, so the coil ID is tied to the wire. Change the wire and the ID stays 64.")
act(F, "scr_084653", "click", PM_OK, f"Click the green check {OK}.")
act(F, "scr_084653", "click", box(934, 580, 958, 670), "Double-click the dimension.", key="Double-click", kp=[1060, 560], **T('Set the offset to 32'))
act(F, "scr_084703", "type", box(884, 648, 1000, 664), "Type <strong>32</strong>.", key="Type 32", kp=[1060, 720])
act(F, "scr_084703", "click", ring(897, 608, 11), "Click the green check in the Modify box.")
act(F, "scr_084707", "look", FULLY, "<strong>Fully Defined</strong>. This circle is the profile, Sketch2.")
act(F, "scr_084707", "click", EXIT, f"Click {I('sketch__sketch_or_exit_sketch')}<strong>Exit Sketch</strong>.")
act(F, "scr_084718", "click", FEAT_TAB, "Click the <strong>Features</strong> tab.", **T('Start the sweep'))
act(F, "scr_084723", "click", SWEEP, f"Click {I('features__sweep')}<strong>Swept Boss/Base</strong>.")
act(F, "scr_084730", "click", ring(876, 354, 12), "Profile: click the <strong>circle</strong>.")
act(F, "scr_084735", "click", ring(1100, 780, 12), "Path: click the <strong>line</strong>.")
act(F, "scr_084739", "click", box(6, 425, 220, 441), "Open <strong>Options</strong>.")
act(F, "scr_084743", "click", box(40, 509, 210, 525), "Profile Twist: open the list.")
ex(F, "scr_084743", "Pick <strong>Specify Twist Value</strong>. Twist control stays <strong>Degrees</strong>.")
act(F, "scr_084748", "type", box(40, 568, 200, 584), "Direction 1: type <strong>3600</strong>.", key="Type 3600", kp=[330, 600], **T('Twist it 3600° and finish'),
    hint="3600° is exactly 10 turns, so both flats end up lined up. Any other value leaves them offset.")
act(F, "scr_084756", "look", box(1000, 180, 1910, 1030), "The yellow preview twists into coils.")
act(F, "scr_084803", "click", PM_OK, f"Click the green check {OK}.",
    tip="Sweep fails or looks flat? Check that the profile does not touch the path (32 mm off) and that Profile Twist is <strong>Specify Twist Value</strong>.")
act(F, "scr_084812", "look", box(340, 370, 1740, 810), "Ten coils, Sweep1. The ends are cut square, so the spring would not sit flat yet.")

# Feature 2
F = "Feature 2 of 4: Revolve the Bottom Flat"
ex(F, "sp_feat2", f"<strong>Feature 2 of 4. Revolve the bottom flat.</strong> <span class=\"add\">+ Add</span> {I('features__revolved_boss_base')}Revolved Boss/Base. A 140° arc of the wire. This flat seats on the Spring Seat.")
FIGALT["sp_feat2"] = "Result: the first 140 degrees of wire at the start of the coil, in green. Drawing: the end view with 2X 140 degrees highlighted."
act(F, "scr_084829", "click", box(48, 349, 112, 367), "Click <strong>Front Plane</strong> in the tree.", **T('Convert the start edge'))
act(F, "scr_084844", "click", ring(131, 328, 14), f"Click {I('sketch__sketch_or_exit_sketch')}<strong>Sketch</strong>.")
act(F, "scr_084854", "wheel", box(800, 420, 1500, 760), "Turn the view so you can see the round end at the start of the coil.", key="Wheel drag",
    arc=[1300, 700, 1000, 520, 0.3])
act(F, "scr_084902", "click", ring(1366, 496, 22), "Click the <strong>round edge</strong> at the start of the coil.")
act(F, "scr_084902", "click", CONVERT, f"Click {I('sketch__convert_entities')}<strong>Convert Entities</strong>.",
    pro="Convert the edge instead of drawing a new circle, so the flat always matches the sweep profile.")
act(F, "scr_084913", "click", PM_OK, f"Click the green check {OK}.")
act(F, "scr_084935", "click", LINE, f"Click {I('sketch__line')}<strong>Line</strong>.", **T('Draw the axis of revolution'))
act(F, "scr_084935", "click", box(36, 450, 140, 466), "Check <strong>For construction</strong>, so the line is a centerline.")
act(F, "scr_084935", "click", ring(522, 638, 14), "Click the <strong>origin</strong>.")
act(F, "scr_084945", "click", ring(324, 638, 12), "Move left along X and click. The centerline lies on the axis of the coil.")
act(F, "scr_084946", "click", ring(380, 638, 12), "Click the free end of the centerline.")
act(F, "scr_084947", "drag", ring(300, 638, 12), "Drag it. Its length does not matter, only that it lies on the axis.", key="Drag", arc=[380, 638, 300, 638, 0.8], kp=[340, 560])
act(F, "scr_084956", "click", FEAT_TAB, "Click the <strong>Features</strong> tab.", **T('Revolve the bottom flat 140°'))
act(F, "scr_084956", "click", REVOLVE, f"Click {I('features__revolved_boss_base')}<strong>Revolved Boss/Base</strong>.")
act(F, "scr_085015", "click", ring(757, 638, 12), "Axis of Revolution: click the <strong>centerline</strong>.")
act(F, "scr_085027", "type", box(40, 379, 195, 395), "Direction 1, Blind: type <strong>140</strong>. Keep <strong>Merge result</strong> checked.", key="Type 140", kp=[330, 420])
act(F, "scr_085027", "click", PM_OK, f"Click the green check {OK}.")
act(F, "scr_085030", "look", box(640, 540, 790, 830), "The bottom flat, Revolve1.")

# Feature 3
F = "Feature 3 of 4: Revolve the Top Flat"
ex(F, "sp_feat3", f"<strong>Feature 3 of 4. Revolve the top flat.</strong> <span class=\"add\">+ Add</span> {I('features__revolved_boss_base')}Revolved Boss/Base. The same method at the far end. It seats on the Preload Nut, and the two flats line up in the end view.")
FIGALT["sp_feat3"] = "Result: the 140 degree flat at the far end of the coil, in green. Drawing: the end view with 2X 140 degrees highlighted."
act(F, "scr_085040", "look", ring(1136, 258, 34), "The far end of the coil gets the same 140° flat.", **T('Convert the far end edge'))
act(F, "scr_085047", "click", box(48, 349, 112, 367), "Click <strong>Front Plane</strong> in the tree.", g_join=True)
act(F, "scr_085050", "click", ring(119, 329, 14), f"Click {I('sketch__sketch_or_exit_sketch')}<strong>Sketch</strong>.")
act(F, "scr_085056", "click", box(1500, 760, 1700, 880), "Click an empty spot to clear the plane selection.")
act(F, "scr_085100", "click", CONVERT, f"Click {I('sketch__convert_entities')}<strong>Convert Entities</strong>.")
act(F, "scr_085115", "click", ring(1638, 378, 22), "Click the <strong>round edge</strong> at the far end of the coil.")
act(F, "scr_085118", "click", PM_OK, f"Click the green check {OK}.")
act(F, "scr_085151", "click", LINE_ARROW, "Open the <strong>Line</strong> flyout.", **T('Draw the axis of revolution'))
act(F, "scr_085151", "click", box(124, 88, 284, 108), f"Pick {I('sketch__centerline')}<strong>Centerline</strong>.")
act(F, "scr_085153", "click", ring(446, 536, 14), "Click the <strong>origin</strong>.")
act(F, "scr_085202", "click", ring(1570, 548, 12), "Move right along X, past the end of the coil, and click.")
act(F, "scr_085203", "drag", ring(1690, 548, 12), "Drag the free end if you like. Only the direction matters.", key="Drag", arc=[1570, 548, 1690, 548, 0.8], kp=[1630, 470])
act(F, "scr_085208", "click", FEAT_TAB, "Click the <strong>Features</strong> tab.", **T('Revolve the top flat 140°'))
act(F, "scr_085208", "click", REVOLVE, f"Click {I('features__revolved_boss_base')}<strong>Revolved Boss/Base</strong>.")
act(F, "scr_085216", "look", box(40, 285, 212, 301), "Axis of Revolution already reads <strong>Line2</strong>, the only centerline in the sketch.")
act(F, "scr_085216", "type", box(40, 379, 195, 395), "Direction 1, Blind: type <strong>140</strong>.", key="Type 140", kp=[330, 420])
act(F, "scr_092937", "look", box(1480, 370, 1660, 750), "The yellow preview wraps 140° of wire at the far end.")
act(F, "scr_092937", "click", PM_OK, f"Click the green check {OK}.")
act(F, "scr_085226", "type", box(700, 240, 1900, 1030), "Press <strong>F</strong> to fit the whole spring in the window.", key="F", kp=[1300, 200], nocur=1, **T('Fit and check the spring'))
act(F, "scr_085258", "look", box(320, 240, 1880, 840), "Both flats are on. The spring is done in one length, 280.")

# Feature 4
F = "Feature 4 of 4: Make the Configurations"
ex(F, "sp_feat4", "<strong>Feature 4 of 4. Make the configurations.</strong> Configure Feature. Each configuration changes only the path length. The twist stays 3600°, so the pitch changes and the coil count stays 10.",
   info="<strong>Configurations</strong> are the last stage of a parametric model. A configuration table stores named sets of values for chosen parameters, such as a dimension. Each row rebuilds the same feature tree with its own values, so one file holds every version of the part.")
FIGALT["sp_feat4"] = "Result: the same spring in three lengths, Uncompressed 280, Preloaded 260 and Compressed 160. Drawing: the A and B dimensions and the length table with the A row highlighted."
act(F, "scr_093538", "click", ring(11, 447, 9), "Find the expand arrow beside <strong>Sweep1</strong> and click it.", **T('Open Configure Feature on the path'))
act(F, "scr_093546", "rclick", box(70, 481, 118, 499), "Right-click <strong>Sketch1</strong>, the path.", key="Right-click", kp=[300, 430])
act(F, "scr_093549", "click", box(130, 594, 262, 610), "Click <strong>Configure Feature</strong>.")
act(F, "scr_093633", "look", box(250, 136, 970, 350), "The <strong>Modify Configurations</strong> box appears. It lists Default and an empty Sketch1 column.")
act(F, "scr_093646", "click", box(70, 481, 118, 499), "Double-click <strong>Sketch1</strong> in the FeatureManager tree. Its dimension shows on the model.", key="Double-click", kp=[300, 430], **T('Add the path length to the table'))
act(F, "scr_093659", "click", box(1018, 578, 1062, 620), "Double-click <strong>D1</strong>, the 280 mm dimension, in the graphics area.", key="Double-click", kp=[1160, 540])
act(F, "scr_093711", "look", box(250, 200, 560, 260), "D1 is now a column under <strong>Sketch1</strong>, with 280 for Default.")
act(F, "scr_093711", "click", box(252, 239, 414, 255), "Click <strong>&lt; Creates a new configuration &gt;</strong>.", **T('Add Compressed and Preloaded'))
act(F, "scr_093711", "type", box(252, 239, 414, 255), "Type <strong>Compressed</strong> and press Enter.", key="Type Compressed, Enter", kp=[620, 300])
act(F, "scr_093719", "type", box(252, 255, 414, 271), "Type <strong>Preloaded</strong> and press Enter. New rows copy 280.", key="Type Preloaded, Enter", kp=[620, 320])
act(F, "scr_093733", "rclick", box(252, 223, 414, 239), "Right-click <strong>Default</strong>.", key="Right-click", kp=[620, 200], **T('Rename Default to Uncompressed'))
act(F, "scr_093736", "click", box(356, 230, 540, 247), "Click <strong>Rename Configuration</strong>.")
act(F, "scr_093736", "type", box(252, 223, 414, 239), "Type <strong>Uncompressed</strong> and press Enter.", key="Type Uncompressed, Enter", kp=[620, 200])
act(F, "scr_093753", "click", box(480, 239, 548, 253), "Double-click the 280 under D1 in the <strong>Compressed</strong> row.", key="Double-click", kp=[660, 220], **T('Set the lengths'))
act(F, "scr_093753", "type", box(480, 239, 548, 253), "Type <strong>160</strong> and press Enter.", key="Type 160, Enter", kp=[660, 220])
act(F, "scr_093802", "type", box(480, 255, 548, 269), "In the <strong>Preloaded</strong> row, type <strong>260</strong> and press Enter. Uncompressed keeps 280.", key="Type 260, Enter", kp=[660, 300])
act(F, "scr_093816", "type", box(476, 344, 592, 360), "Type <strong>Spring Lengths</strong> as the name of the table.", key="Type Spring Lengths", kp=[560, 410], **T('Name and save the table'))
act(F, "scr_093820", "click", box(444, 340, 466, 364), "Click <strong>Save table view</strong>.",
    hint="The table must be named and saved with Save table view. If you skip it, the table is gone when the dialog closes.")
act(F, "scr_093820", "click", box(764, 344, 800, 360), "Click <strong>OK</strong>.")
act(F, "scr_093845", "click", box(88, 164, 116, 190), "Find the <strong>ConfigurationManager</strong> tab at the top of the FeatureManager tree and click it.", **T('Step through the configurations'))
act(F, "scr_093852", "click", box(70, 276, 236, 292), "Find <strong>Compressed</strong> and double-click it.", key="Double-click", kp=[330, 250])
act(F, "scr_093857", "look", box(640, 280, 1900, 780), "The <strong>Compressed</strong> spring, 160 mm path. Same ten coils, shorter pitch.")
act(F, "scr_093857", "click", box(70, 300, 230, 316), "Double-click <strong>Preloaded</strong>.", key="Double-click", kp=[330, 280])
act(F, "scr_093902", "look", box(640, 260, 1900, 800), "The <strong>Preloaded</strong> spring, 260 mm path.")
act(F, "scr_093902", "click", box(70, 322, 230, 338), "Double-click <strong>Uncompressed</strong>.", key="Double-click", kp=[330, 300])
act(F, "scr_093909", "look", box(640, 260, 1900, 800), "The <strong>Uncompressed</strong> spring, 280 mm path.")
act(F, "scr_093909", "click", ring(34, 264, 9), "Find <strong>Tables</strong> in the ConfigurationManager and expand it.", **T('Find the saved table'))
act(F, "scr_093917", "look", box(68, 300, 178, 316), "<strong>Spring Lengths</strong> is saved under Tables. Double-click it to change the lengths later.")

# Final check
C = "Final check"
panel(C, f"Open {I('tools__mass_properties')}<strong>Mass Properties</strong> in each configuration. Then {I('tools__measure')}<strong>Measure</strong> the overall length end to end: the path plus the wire diameter, 8.5.",
      ["Configuration", "Path A (mm)", "Overall B (mm)", "Mass"],
      [["Uncompressed", "280", "288.5", "1072.50 g"], ["Preloaded", "260", "268.5", "1072.50 g"], ["Compressed", "160", "168.5", "1072.51 g"]],
      check="Alloy Steel, MMGS. The mass barely changes between configurations, so the overall length is the check that tells them apart. It should match B in the drawing table.",
      **T('Check the mass and length'))
ex(C, "scr_093902", f"Double-click <strong>Preloaded</strong> again and {I('standard__save')}<strong>Save</strong>. The assembly uses this configuration.", **T('Save on Preloaded'))

panel("Another way", "There is no one right way. Each option has a trade-off.", ["Instead of", "Why we did not"], [
    ["Global variable and equation", "Link the length to a global variable (Tools &gt; Equations). Fine for one value, but the table keeps all three sizes together."],
    ["Helix and Spiral curve", "Gives exact pitch and revolutions, then sweep along it. More inputs, and the flats still need variable pitch."],
    ["Vertical relation for the center", "Works, but the construction line shows the tie on the screen, and you can drag the circle to see what is still free."],
    ["Flats as sweeps along an arc", "Works, but a Revolve is one sketch and one angle."],
    ["Flats drawn from scratch", "Works, but the circle will not follow the sweep profile the way Convert Entities does."]], **T('Other ways to build it'))

FIGALT["sp_dwg_full"] = ("Drawing of the coil spring, millimeters. Notes: SAE 9254, 10 active coils, lengths per table, wound right hand. "
    "Section C-C shows the wire, Ø8.5. End view: Ø64 inside diameter, flats 2X 140 degrees, flats aligned. "
    "Front view with path length A and overall length B. Table: A 280, 260, 160 and B 288.5, 268.5, 168.5 for Uncompressed, Preloaded and Compressed. Isometric view at top right.")
