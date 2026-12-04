"""Nov 29, 2026: Preload Nut frames re-shot for the Ø51 bore (PreloadNut-Tutorial.SLDPRT, windowed SolidWorks, Plain White).
Sources are native 1920x1080 Greenshot captures in Rebuild/claude."""
from shots2 import shot
G = '/mnt/user-data/uploads/QS Coilover/Rebuild/claude/2026-11-29 '
S = {k: f'{G}{v}-Greenshot.png' for k, v in dict(bore_sk='22_07_53', hub_sk='22_10_53', thread_pm='22_11_39',
     mass_final='22_12_07', mass_fillet2='22_13_33', mass_pattern='22_14_08', mass_chamfer='22_14_37').items()}
SK = (484, 268, 1704, 957); SKS = 852 / 1220
shot('nut_f2_01_sketch', S['bore_sk'], SK, [('c', 1, 1073, 553, 176, 0, -1), ('r', 2, 1309, 934, 1390, 957, 't')], scale=SKS)
shot('nut_f3_02_sketch', S['hub_sk'], SK, [('c', 1, 1060.5, 553, 220.5, 0.7, -0.7), ('c', 2, 1060.5, 553, 175.5, -0.7, 0.7),
                                          ('r', 3, 1360, 414, 1438, 458, 'br')], scale=SKS)
TP = (262, 296, 1712, 883)
shot('nut_f9_01_thread', S['thread_pm'], TP, [('r', 1, 294, 418, 458, 440, 'r'), ('r', 2, 294, 500, 414, 524, 'r'),
     ('r', 3, 294, 594, 458, 650, 'r'), ('r', 4, 266, 732, 458, 754, 'r'), ('r', 5, 266, 782, 458, 804, 'r')], scale=912 / 1450)
MS = (1368, 160, 1873, 650)
for k in ('mass_chamfer', 'mass_pattern', 'mass_fillet2', 'mass_final'):
    shot('nut_' + k, S[k], MS, [("r", 1, 1408, 451, 1578, 478, "tl"), ("r", 2, 1408, 479, 1663, 506, "bl")], scale=0.85)
