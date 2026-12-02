# Visualize series plan (Nov 27, 2026)

## Page 1: Raytraced Renderings in SolidWorks Visualize (built)
Review page https://claude.ai/artifact/CfsBttGXm74U2tscFfLrJ4. Canvas zip in `Dropbox\ME1670 Spring 2027\visualize`. Capture log `claude/Visualize_Intro_Capture_Log.md`. Scripts `claude/viz_*.py`. Canvas file-ID swap still pending (Marty uploads images, sends the folder listing).
Visualize project saved by Marty as **visualize demo** in `Dropbox\ME1670 Spring 2027\visualize` (scene, appearances, environment, backplate). Its active camera was left on the connector macro shot (150 mm, DOF on, aperture 25), not the tutorial camera.

## Page 2: Turntables and keyframe animation from assemblies (plan next session)
- Mechanism motion in a SolidWorks motion study (rotary motor on the input shaft drives the gears through the mates). Reinforces mates, avoids per-part keyframing.
- Turntables and camera moves in Visualize (built-in turntable, camera keyframes, no re-import).
- Import catch: Appearance part grouping does not support animations (Import Settings tooltip). Page 2 imports with Component/Part/Body grouping and Animation checked. Teach the contrast: appearance grouping for stills, component grouping for motion.
- To verify on Marty's machine first: motion study comes through on import, which study types Visualize reads (Animation, Basic Motion), and render output (video format, frame rate, passes per frame, render time).

## Page 3: Decals and illuminated materials (plan after page 2)
- Decals: branding and manufacturer warning labels (Project > Appearances > New Decal > Image; position with the move widget).
- Emissive appearances: screens (backlit LCD), indicator lights.
- Emissive plane placed out of frame as a close soft light source for scene highlights (ties to the core-line idea on page 1).
- Subject: a backlit LCD consumer product (Marty).
