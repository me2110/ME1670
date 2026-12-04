"""Step-By-Step Raytraced Renderings in SolidWorks Visualize (reshoot, Nov 27 2026).
Same table layout as the coilover pages. Writes page/index.html, page/body.html, page/images/, alt_text.md."""
from PIL import Image, ImageDraw, ImageFont
import os, shutil, re
I = 'images/'; PG = 'page/'; os.makedirs(PG+I, exist_ok=True)
FB = os.path.expanduser('~/.fonts/roboto/Roboto-Bold.ttf'); FR = os.path.expanduser('~/.fonts/roboto/Roboto-Regular.ttf')
PENDING = []; ALTS = []
TD = 'style="border: none; padding: 8px; vertical-align: top;"'

def ph(name, w, h, label):
    im = Image.new('RGB', (w, h), (236, 238, 241)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w-1, h-1), outline=(176, 182, 190), width=3)
    d.text((24, 24), 'SCREENSHOT PENDING', font=ImageFont.truetype(FB, 22), fill=(120, 126, 136))
    y = 64
    for line in label.split('\n'):
        d.text((24, y), line, font=ImageFont.truetype(FR, 17), fill=(90, 96, 106)); y += 26
    im.save(PG+I+name+'.png')

def need(n, label=''):
    src = 'fig/'+n+'.png'
    if os.path.exists(src): shutil.copy(src, PG+I+n+'.png')
    else: ph(n, 1100, 520, label); PENDING.append(n)

def img(n, alt, w=None):
    W, H = Image.open(f'{PG}{I}{n}.png').size
    if w: H = round(H * w / W); W = w
    return f'<img src="{I}{n}.png" alt="{alt}" width="{W}" height="{H}" style="max-width: 100%; height: auto; border: 1px solid #d0d0d0;" />'

out = []
def h2(t): out.append(f'<h2>{t}</h2>')
def p(t): out.append(f'<p>{t}</p>')
def card(n, alt, items, label=''):
    need(n, label); ALTS.append((n, alt))
    W, _ = Image.open(f'{PG}{I}{n}.png').size
    lst = '<ol style="margin: 0; padding-left: 22px;">'+''.join(f'<li style="margin-bottom: 8px;">{s}</li>' for s in items)+'</ol>'
    if W > 600:
        out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 18px;"><tbody><tr><td {TD}>{img(n, alt)}</td></tr><tr><td {TD}>{lst}</td></tr></tbody></table>')
    else:
        out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 18px;"><tbody><tr><td {TD} width="{W+16}">{img(n, alt)}</td><td {TD}>{lst}</td></tr></tbody></table>')
def fig(n, alt, w):
    need(n); ALTS.append((n, alt)); out.append(f'<p>{img(n, alt, w)}</p>')
def pair(a, alt_a, cap_a, b, alt_b, cap_b):
    need(a); need(b); ALTS.append((a, alt_a)); ALTS.append((b, alt_b))
    cell = lambda n, alt, cap: f'<td {TD} width="50%">{img(n, alt, 460)}<p style="margin: 6px 0 0 0;">{cap}</p></td>'
    out.append(f'<table style="width: 100%; border-collapse: collapse; margin-bottom: 18px;"><tbody><tr>{cell(a, alt_a, cap_a)}{cell(b, alt_b, cap_b)}</tr></tbody></table>')
def help_(items):
    out.append('<div style="border-left: 5px solid #DDBD1D; padding: 6px 12px; background-color: #FDF6D8; margin-bottom: 14px;"><p style="margin: 0 0 4px 0;"><strong>In case it didn\'t work</strong></p><ul style="margin: 0; padding-left: 20px;">'
               + ''.join(f'<li>{x}</li>' for x in items)+'</ul></div>')
def tip(t):
    out.append(f'<p style="border-left: 5px solid #1f5fbf; padding: 6px 12px; background-color: #E8F0FB;"><strong style="color: #1f5fbf;">Pro tip</strong> {t}</p>')
def hint(title, t):
    out.append(f'<div style="border-left: 6px solid #b3261e; padding: 8px 14px; background-color: #FBEAE8; margin-bottom: 18px;"><p style="margin: 0;"><strong style="color: #b3261e;">{title}</strong> {t}</p></div>')

# ------------------------------------------------------------ intro
need('viz_final_render'); ALTS.append(('viz_final_render', 'Finished render of the servomotor and gearbox: satin cast aluminum reducer, black motor with cream connectors, and steel miter gears in sharp focus in front, with the motor end softly blurred against a gray studio backdrop.'))
p('A raytraced render shows what a part will look like when it is made: real materials, real light, and a real camera. You will take a SolidWorks assembly, give it realistic appearances, and render it in SolidWorks Visualize. This is the result.')
out.append(f'<p>{img("viz_final_render", ALTS[-1][1])}</p>')

# ------------------------------------------------------------ planning
h2('Plan the Render')
p('A render is a design decision, not a button. Make four choices before you open Visualize.')
p('<strong>1. Model the real thing.</strong> A block that shows only the general massing, what I call SolidWorks cake, looks fake no matter how good the lighting is. Model what the made part will have: gaps and parting lines where shells meet, fillets on every edge you would touch, and the details of use, like charging ports, buttons, fasteners and the manufacturer\'s warning label.')
fig('viz_plan_1_model', 'Two isometric drawings of a handheld product. Left, marked with a red minus, SolidWorks cake: a plain sharp-edged block with a square block for a button. Right, marked with a green plus, real-world detail, with labels for the button and grille, fillets, the parting line gap, the charging port, and a yellow warning label.', 940)
p('<strong>2. Choose appearances that explain the product.</strong> Each surface should say how it was made and how it is used. A glossy shell shows off the form with crisp highlights, a matte base reads as grip, a clear window shows what is inside, and rubber feet say where it sits. Use transparency and gloss against matte on purpose.')
fig('viz_plan_2_appearance', 'The same product twice. Left, all one default gray, where the parts blur together. Right, a dark glossy upper shell with a highlight streak, a light matte base, a glowing clear window on the side, and small rubber feet, each labeled.', 940)
p('<strong>3. Pick a scene that flatters it.</strong> Real reflections sell a render. Large soft lights write long highlights across glossy faces and leave a dark core line where a rounded edge turns away from the light. A contact shadow sets the product on the floor.')
fig('viz_plan_3_scene', 'Lighting compared. Left, flat even light: the product shows no highlights or shadow and looks flat. Right, a studio scene with a softbox: a bright highlight on the top, a dark core line on the rounded front corner, and a soft contact shadow on the floor, each labeled.', 940)
p('<strong>4. Place the camera on purpose, every time.</strong> The camera changes how light falls on the product, where the viewer stands in relation to it, and what they look at first.')
fig('viz_plan_4_camera', 'The product with three cameras aimed at it. High, in blue: overview, the layout of controls for a technical read. Eye level, in green: in use, how a user meets the product. Low, in red: heroic, the product feels big and important. A note says to frame tight on what matters and use depth of field to soften the rest.', 940)
p('The rest of this page walks through each choice in SolidWorks and Visualize with a motor and gearbox, then compares finished shots.')
p('Green arrows show a drag: press on the dot, hold, and let go at the arrowhead. Purple labels name the mouse action when a plain click is not enough.')

# ------------------------------------------------------------ SolidWorks
h2('1. Realistic Appearances in SolidWorks')
card('viz_sw01_blocking', 'The motor assembly in SolidWorks in placeholder colors: green reducer, blue motor, yellow band, blue gears. 1, the Appearances list in the DisplayManager, with eight high gloss plastic colors.',
     ['While you design, <strong>blocking colors</strong> (one flat color per material) keep the parts easy to tell apart. The DisplayManager tab lists them.',
      'Before you render, replace each one with a realistic appearance for the material you chose for that part. Visualize imports the appearances you set in SolidWorks, so this work carries over.'])
card('viz_sw02_assy_drop', 'Applying an appearance in the assembly. 1, Metal then Aluminum in the Appearances task pane. 2, the cast aluminum swatch. A green arrow labeled Drag runs from the swatch to the reducer. 3, the Component button on the small toolbar that pops up.',
     ['Task pane, <strong>Appearances, Scenes, and Decals</strong>: open <strong>Metal &gt; Aluminum</strong>.',
      'Drag <strong>cast aluminum</strong> onto the reducer and let go.',
      'A small toolbar pops up. Click the level to apply it to. <strong>Component</strong> paints the whole reducer.'])
hint('Which level wins?', 'A face appearance beats a feature, a feature beats a body, a body beats a part, and the part file sits under the assembly. If a drop seems to do nothing, a higher level is covering it.')
p('Apply the rest the same way, clicking <strong>Body</strong> so only that body changes: <strong>Painted &gt; Powder Coat &gt; dark powdercoat</strong> on the finned motor housing, and <strong>Plastic &gt; Low Gloss &gt; cream low gloss plastic</strong> on each connector.')
card('viz_sw03_open_part', 'The context toolbar over the miter gear. 1, the gear. 2, the Open Part button, with its tooltip naming the gear part file.',
     ['You can also set an appearance in the part file itself. Every assembly that uses the part then shows it. Click the <strong>gear</strong>.',
      'Click <strong>Open Part</strong> on the toolbar that pops up. Answer <strong>No</strong> if FeatureWorks asks to recognize features.'])
card('viz_sw04_part_drop', 'Inside the gear part file. 1, Metal then Steel in the task pane. 2, the machined steel swatch. A green arrow labeled Drag runs from the swatch to the lower gear. 3, the Body button on the pop-up toolbar.',
     ['<strong>Metal &gt; Steel</strong>.', 'Drag <strong>machined steel</strong> onto a gear.', 'Click <strong>Body</strong>. Repeat for the other gear and the shaft.'])
card('viz_sw05_part_steel', 'The two miter gears and shaft, all in machined steel.', ['Every body is steel. <strong>Ctrl+S</strong> and close the part.'])
card('viz_sw06_assy_done', 'The full motor assembly in realistic appearances: aluminum reducer, black motor, cream connectors, steel gears.',
     ['Back in the assembly the gears are steel. Save with <strong>Ctrl+S</strong> and pick <strong>Save All</strong> when asked.'])

# ------------------------------------------------------------ Import
h2('2. Import into Visualize')
p('Open <strong>SOLIDWORKS Visualize</strong>, then <strong>File &gt; Open</strong>. Set the file type to <strong>SOLIDWORKS Documents</strong> and open the assembly.')
card('viz_v01_grouping', 'Visualize Import Settings. 1, the Part Grouping dropdown, open. 2, the Appearance option, with a tooltip explaining that geometry sharing an appearance becomes one Visualize part.',
     ['<strong>Part Grouping</strong>: open the dropdown.', 'Pick <strong>Appearance</strong>. Everything with the same appearance becomes one part, so one drag changes it everywhere.'])
card('viz_v02_grouping_set', 'Import Settings set. 1, Part Grouping reads Appearance. 2, Monitor File is grayed out. 3, OK.',
     ['Part Grouping reads <strong>Appearance</strong>.', '<strong>Monitor File</strong> turns off. It would reload the model on every SolidWorks save and wipe your Visualize changes.', '<strong>OK</strong>.'])
card('viz_v03_imported', 'The motor in Visualize, raytracing in Accurate mode. The reducer looks coarse and glittery. 1, the Accurate render mode button on the toolbar. 2, the render mode readout, Stellar Accurate GPU.',
     ['<strong>Accurate</strong> mode (orange rings) raytraces. The image sharpens as passes add up.', 'The readout confirms it. Look at the reducer: in a raytrace the SolidWorks cast aluminum looks like crumpled foil, because its bump texture is too coarse at this scale. The next section replaces it.'])

# ------------------------------------------------------------ Materials
h2('3. Replace Appearances in Visualize')
card('viz_v04_library', 'The Visualize library panel. 1, the Local tab. 2, the dropdown set to Appearances. 3, the Metal folder, labeled Double-click.',
     ['Palette tab on the far right, <strong>Local</strong>.', 'Dropdown: <strong>Appearances</strong>.', '<strong>Double-click</strong> a folder to open it. The small arrow at the top left goes back up.'])
card('viz_v05_cast_aluminum', 'The Metal folder of the Visualize library. 1, the Cast Aluminum swatch. A green arrow labeled Drag curves from it over the top of the model and lands on the reducer.', ['Open <strong>Metal</strong>. Drag <strong>Cast Aluminum</strong> around the model and let go on the reducer.'],
     'Frame 11: Metal folder open, motor visible\nArrow from Cast Aluminum swatch to reducer, Drag label')
help_(['Visualize applies the appearance to whatever is under the pointer the moment you let go. Drag around the model, not across it, and let go only on the target.',
       'Wrong part changed? <strong>Ctrl+Z</strong> and drag again.'])
p('Do the same in <strong>Metal &gt; Steel</strong>: drag <strong>Satin Finish Steel</strong> onto each gear.')
card('viz_v06_steel_plastic', 'The Plastic folder of the Visualize library. 1, the Basic Black Plastic swatch. A green arrow labeled Drag runs from it to the end cap at the back of the motor.', ['Back up a level, open <strong>Plastic</strong>, and drag <strong>Basic Black Plastic</strong> onto the end cap behind the connectors.'],
     'Frame 12: Plastic folder open\nArrow from Basic Black Plastic to end cap, Drag label')
card('viz_v07_project_appearances', 'The project Appearances tab after the swaps. 1, the Appearances tab. 2, Cast Aluminum. 3, Satin Finish steel. 4, the new black plastic.',
     ['The <strong>Appearances</strong> tab lists every appearance in the project.', 'The library <strong>Cast Aluminum</strong>.', 'The <strong>Satin Finish</strong> steel.', 'The black plastic (thumbnails take a moment to draw). Click any of these to edit color and roughness below the list.'])

# ------------------------------------------------------------ Scene
h2('4. Light the Scene')
card('viz_v08_environment', 'Applying an environment. 1, the library dropdown set to Environments. 2, the High Contrast Ramp thumbnail. A green arrow labeled Drag runs from it onto the model.',
     ['Library dropdown: <strong>Environments</strong>.', 'Drag <strong>High Contrast</strong> into the viewport. Its hard light strips give the metal crisp highlights.'])
card('viz_v09_rotation', 'Rotating the environment. The reducer now shows a bright band on its top and a darker front face. 1, the Rotation value, 176.3. A green two-headed arrow labeled Slide sits on the Rotation slider.',
     ['<strong>Scene</strong> tab (landscape icon), click the active environment. <strong>Slide</strong> Rotation and watch the highlights move. Stop where the faces read clearly, here about <strong>176</strong>. Typing a value doesn\'t always stick, so use the slider.'])
card('viz_v10_backplate', 'Setting a backplate. 1, the Studio Soft Grey 12 backplate, labeled Double-click, now with a green check. 2, the Visible checkbox, checked. The viewport shows a gray studio backdrop.',
     ['Under <strong>Backplates</strong>, <strong>double-click</strong> <strong>Studio Soft Grey 12</strong>. A green check marks the active one.', 'Check <strong>Visible</strong>. The backplate is only the background picture. The environment still does the lighting.'])

# ------------------------------------------------------------ Camera
h2('5. Set the Camera')
card('viz_v11_tele', 'Camera tab, Lens section, with the Perspective slider moved all the way left. A green arrow labeled Slide left points along it. 1, Perspective 7.26. 2, Focal Length 378.62 mm. The motor looks flat, close to an orthographic view.',
     ['<strong>Camera</strong> tab. Under Lens, <strong>slide Perspective left</strong>. The camera backs away as it zooms, so the part stays the same size.', 'Focal length climbs to about <strong>380 mm</strong>. Little perspective: clean and technical, good for a spec sheet.'])
card('viz_v12_wide', 'The Perspective slider moved right. A green arrow labeled Slide right. 1, Perspective 96.01. 2, Focal Length 26.95 mm. The gears loom large in front and the motor shrinks away behind.',
     ['<strong>Slide Perspective right</strong>.', 'About <strong>27 mm</strong>. Strong perspective: dramatic, good for a hero shot. Stop before parts near the lens stretch or leave the frame.'])
card('viz_v13_dof', 'Depth of field. 1, Enable Depth of Field, checked. 2, the Pick button. 3, the gear hub, the picked focus point. 4, the Aperture value. The gears are sharp and the motor blurs behind them.',
     ['Scroll down, check <strong>Enable Depth of Field</strong>. Everything blurs.', 'Click <strong>Pick</strong>.', 'Click the part to focus on, here the <strong>gears</strong>.', '<strong>Aperture</strong> sets how fast the blur falls off. Bigger means blurrier.'])
help_(['Moved the camera and lost focus? Focus is a fixed distance. Click <strong>Pick</strong> again after any camera move.'])

# ------------------------------------------------------------ Render
h2('6. Render')
card('viz_v14_wiz_type', 'Render Wizard, Welcome step. 1, the Image option. 2, the Image Presets dropdown, Full HD. 3, Next.',
     ['<strong>Render Wizard</strong> (camera icon with a wand, right end of the toolbar). Type: <strong>Image</strong>.', 'Preset: <strong>Full HD</strong>.', '<strong>Next</strong>. Keep PNG on the Media step and click Next again.'])
card('viz_v15_wiz_size', 'Render Wizard, Size step. 1, Width 1350 and Height 1080 in pixels. 2, Next.',
     ['Size comes from the camera\'s aspect ratio. Change it here if a page or slide needs a set size.', '<strong>Next</strong>.'])
card('viz_v16_wiz_quality', 'Render Wizard, Quality step. 1, Renderer Selection with Accurate highlighted. 2, Render Passes, 500. 3, the Enable Denoiser button. 4, Next.',
     ['Renderer: <strong>Accurate</strong>.', '<strong>Render Passes</strong>: more passes, less grain, longer wait. 500 is plenty with the denoiser.', '<strong>Denoiser</strong> on.', '<strong>Next</strong>.'])
card('viz_v17_wiz_output', 'Render Wizard, Output step. 1, Job Name, Motor_Render. 2, the button to browse for the output folder. 3, Render.',
     ['Name the job.', 'Pick the output folder.', '<strong>Render</strong>.'])
card('viz_v18_output_viewer', 'The Output Viewer tab. 1, the finished Motor_Render job, 1350 by 1080, with a full green bar. 2, the folder button that opens the saved file.',
     ['The <strong>Output Viewer</strong> shows the job. A full green bar means done.', 'The <strong>folder</strong> button opens the PNG. Switch back to the project tab to keep working.'])

h2('Compare the Shots')
p('Same model, same appearances, same scene. Only the camera changed, and each shot does a different job.')
pair('viz_compare_14mm_dutch', 'A 14 mm wide-angle render tilted about 14 degrees. The steel gears loom large in the foreground, the motor shrinks away behind them, and open gray space fills the right side.',
     '<strong>Drama: 14 mm with a Dutch tilt.</strong> Low and close, with the horizon tilted (Transform tab, Twist). The wide lens stretches the gears toward you. The empty side leaves room for a title, so it works as a presentation intro background or teaser.',
     'viz_compare_120mm_technical', 'A 120 mm render of the whole motor and gearbox from a three-quarter view. Edges stay nearly parallel and the proportions read true.',
     '<strong>Technical: 120 mm overview.</strong> A long lens from farther back flattens the perspective, so lengths and proportions read true, close to the drawing. Use it to explain the product.')
pair('viz_compare_macro_dof', 'A close render of the two cream connectors on the motor end cap, in sharp focus, with the black cooling fins in front blurred by shallow depth of field.',
     '<strong>Detail: shallow depth of field.</strong> 150 mm aimed at the connectors with Look At (Camera Tools), Pick on the connectors, and a wide aperture (25). The fins in front blur the way they would in a real macro photo, so the eye goes straight to the connectors.',
     'viz_compare_crisp_overview', 'A 65 mm render of the full motor and gearbox with everything in sharp focus, connectors visible at the top of the end cap.',
     '<strong>Overview: crisp throughout.</strong> Depth of field off and a normal 65 mm lens. Everything stays sharp, so the viewer can find any feature. Right for a technical presentation or a spec sheet.')

h2('Another Way')
out.append('<table style="border-collapse: collapse;" border="1" cellpadding="6"><thead><tr><th scope="col">Step</th><th scope="col">Option</th><th scope="col">Trade-off</th></tr></thead><tbody>'
 '<tr><td>Appearances</td><td>Set every appearance in Visualize</td><td>Fast, but SolidWorks screenshots and drawings stay in blocking colors.</td></tr>'
 '<tr><td>Import</td><td>Part Grouping: Component/Part/Body with Monitor File on</td><td>Picks up SolidWorks edits live, but each body is its own part and edits in Visualize can be overwritten.</td></tr>'
 '<tr><td>Lighting</td><td>Add lights in the Scene tab</td><td>Exact control of one highlight, but more to set up than turning the environment.</td></tr>'
 '<tr><td>Output</td><td>Tools &gt; Snapshot</td><td>Instant capture of the viewport, but no denoiser and no set size.</td></tr>'
 '</tbody></table>')

body = '\n'.join(out)
assert not re.search('[–—]', body), 'en or em dash in page'
open(PG+'body.html', 'w').write(body)
open(PG+'index.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Step-By-Step Raytraced Renderings in SolidWorks Visualize</title>'
 '<style>body{font-family:Lato,"Helvetica Neue",Arial,sans-serif;max-width:1000px;margin:24px auto;padding:0 16px;color:#2d3b45;line-height:1.5}h2{border-bottom:2px solid #e3e6e9;padding-bottom:4px;margin-top:36px}</style>'
 '</head><body><h1>Step-By-Step Raytraced Renderings in SolidWorks Visualize</h1>\n'+body+'</body></html>')
with open('alt_text.md', 'w') as f:
    f.write('# Visualize Intro alt text\n\n')
    for i, (n, a) in enumerate(ALTS, 1): f.write(f'{i}. `{n}.png`  \n   **Alt:** {a}\n\n')
print(len(ALTS), 'images;', 'pending:', PENDING)
