#!/bin/sh
# Static Roboto (Regular, Bold, Italic, BoldItalic only) from the system variable font, then point fontconfig at it.
pip install --break-system-packages -q fonttools cairosvg pillow cadquery
mkdir -p ~/.fonts/roboto
python3 - <<'P'
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import os
d='/usr/share/fonts/truetype/google-fonts/ofl/roboto/'
for src,it in (('Roboto[wdth,wght].ttf',''),('Roboto-Italic[wdth,wght].ttf','Italic')):
    for w,n in ((400,'Regular' if not it else 'Italic'),(700,'Bold' if not it else 'BoldItalic')):
        f=TTFont(d+src); inst=instantiateVariableFont(f,{'wght':w,'wdth':100},updateFontNames=True)
        inst.save(os.path.expanduser(f'~/.fonts/roboto/Roboto-{n}.ttf'))
P
cp "$(dirname "$0")/fonts.conf" ~/fonts.conf
FONTCONFIG_FILE=~/fonts.conf fc-cache -f >/dev/null
echo "fonts ready"
