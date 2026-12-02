---
status: captures done Nov 30 2026, figures and page build next
---

# QS Coilover: Spring (build spec)

## Part
- File: Spring.SLDPRT (Dropbox, ME1670 Spring 2027 / QS Coilover / Rebuild). Drawing: Spring.SLDDRW (Marty's draft, he will fix any drawing errors himself).
- Wire dia 8.5, ID 64 (OD 72.5), 10 active coils, flats at both ends (2X 140 deg).
- Drawing material note says SAE 9254. Tutorial and quiz mass use library Alloy Steel so the mass is close.
- Lengths (A, uncompressed active coil length): Uncompressed 280, Preloaded 260, Compressed 160. B = A + 8.5 (adds one wire diameter for the flats).
- Configuration names: Uncompressed, Preloaded, Compressed. Use "Preloaded" everywhere, not Pretensioned.

## Feature order (matches Marty's model, verified in SolidWorks Nov 30)
1. Path sketch (Sketch1): one line on the Front Plane from the origin along X, length 280. Only parameter the configurations change (D1@Sketch1).
2. Profile sketch (Sketch3): one circle, dia 8.5, one Smart Dimension of 32 from the origin to the circle. Dimension Leaders tab, Arc Condition is Min (not Center), so 32 runs to the nearest edge. Coil ID 64 is the constraint, circle center ends up 36.25 off the axis.
3. Sweep1 (verified): Sketch Profile, Profile = Sketch3, Path = Sketch1. Options: Profile Orientation = Follow Path, Profile Twist = Specify Twist Value, Twist control = Degrees, Direction 1 = 3600 deg. (NOT "Twist Along Path". Use these names in the tutorial.) 10 turns, pitch 28 at 280.
4. Revolve1 (bottom flat): Sketch7, circle by Convert Entities (of the sweep end edge), axis of revolution Line1 in the same sketch, Blind, 140 deg, Merge result checked.
5. Revolve2 (top flat): Sketch8, same method at the far end, axis Line1, Blind, 140 deg, Merge result checked.
6. Configure Feature (right-click Sketch1 in the tree > Configure Feature) opens the Modify Configurations table, column D1 under Sketch1: Compressed 160, Preloaded 260, Uncompressed "Default" 280. Nothing else changes.
- Plane names: Marty does not care, the relationships are what matter.

## Material
- Alloy Steel set in all three configurations (material is configuration specific). Default config renamed Uncompressed. Plain White scene applied.

## State left on Marty's machine
- Spring.SLDPRT open, Preloaded active (as he left it), FeatureManager tab showing, file UNSAVED (config rename, material, scene changes).

## Open
- Mass per configuration read from SolidWorks for Final Check (about 1072.5 g, overall length is the real check).
- Assembly mating to the Spring Seat and Preload Nut is a separate tutorial.
