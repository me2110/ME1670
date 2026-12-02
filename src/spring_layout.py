import re,os
from PIL import Image
NAVY='#003057'; LINE='#c9d2dc'; PANEL='#f5f7fa'; GRAY='#5b6470'
NOTE={'tip':('#E8F0FB','#1f5fbf'),'help':('#FDF6D8','#DDBD1D'),'hint':('#FBEAE8','#b3261e'),'check':('#eef7f1','#03893d')}
def img(src,alt,w=None,border=True):
    wh=f' width="{w}"' if w else ''
    b=' border: 1px solid #d0d0d0;' if border else ''
    return f'<img src="images/{src}" alt="{alt}"{wh} style="max-width: 100%; height: auto;{b}" />'
def nat(src,alt,border=True,div=1):
    w=Image.open(f'images/{src}').size[0]//div; return img(src,alt,w,border)
def badge(k): return f'<img src="images/badge_{k}.png" alt="{k}" width="22" height="22" style="vertical-align: middle; margin-right: 6px;" />'
def pill(sign):
    if not sign: return ''
    t,bg={'+':('+ Add','#03893d'),'-':('− Cut','#b3261e'),'o':('Looks only',GRAY)}[sign]
    return f'<span style="background-color: {bg}; color: #ffffff; font-size: 13px; font-weight: bold; padding: 3px 10px; margin-left: 10px; vertical-align: middle;">{t}</span>'
def val(t): return f'<span style="background-color: #6A3D9A; color: #ffffff; font-weight: bold; padding: 1px 8px;">{t}</span>'
def ico(name,alt=''):
    return f'<img src="images/swi_{name}.png" alt="{alt}" width="20" height="20" style="vertical-align: middle; margin-right: 4px;" />'
def band(name,rng=''):
    r=f' <span style="color: {GRAY}; font-size: 14px;">· {rng}</span>' if rng else ''
    return f'<p style="margin: 34px 0 10px 0; padding: 6px 14px; background-color: #e8edf3; border-left: 6px solid {NAVY}; font-size: 18px;"><strong style="color: {NAVY};">{name}</strong>{r}</p>'
CAP=f'style="margin: 0 0 6px 0; font-size: 12px; font-weight: bold; color: {GRAY};"'
class Box:
    def __init__(s,title,crumb='',sign=None):
        s.rows=[f'<tr><td colspan="2" style="background-color: {NAVY}; color: #ffffff; padding: 10px 14px; border: none;">'+(f'<span style="font-size: 12px; color: #c9d6e6;">{crumb}</span><br />' if crumb else '')+f'<span style="font-size: 22px; font-weight: bold; vertical-align: middle;">{title}</span>{pill(sign)}</td></tr>']
    def pair(s,result,drawing,line):
        wide=bool(re.search(r'width="(\d+)"',drawing or '')) and int(re.search(r'width="(\d+)"',drawing).group(1))>600
        if wide and result: s.pair(result,'',''); result=''
        cells=''
        if result: cells+=f'<td style="padding: 12px 14px; vertical-align: top; border: none;"><p {CAP}>RESULT</p>{result}</td>'
        if drawing: cells+=f'<td style="padding: 12px 14px; vertical-align: top; border: none;"><p {CAP}>DRAWING</p>{drawing}</td>'
        if cells: s.rows.append(f'<tr><td colspan="2" style="padding: 0; border: none; background-color: {PANEL};"><table style="width: 100%; border-collapse: collapse;"><tbody><tr>{cells}</tr></tbody></table></td></tr>')
        if line: s.rows.append(f'<tr><td colspan="2" style="padding: 10px 14px; border: none; background-color: {PANEL}; border-top: 1px solid {LINE};"><p style="margin: 0;">{line}</p></td></tr>')
        return s
    def step(s,label,lines,pic='',nb=None):
        nb=len(lines) if nb is None else nb
        num=f'<td style="width: 44px; padding: 12px 0 0 14px; vertical-align: top; border: none; border-top: 1px solid {LINE};"><span style="font-size: 18px; font-weight: bold; color: {NAVY};">{label}</span></td>'
        body=f'<div style="margin-bottom: 8px;">{pic}</div>' if pic else ''
        body+=''.join(f'<p style="margin: 0 0 6px 0;">{badge(i+1) if (pic and i<nb) else ""}{t}</p>' for i,t in enumerate(lines))
        s.rows.append(f'<tr>{num}<td style="padding: 12px 14px 8px 8px; vertical-align: top; border: none; border-top: 1px solid {LINE};">{body}</td></tr>')
        return s
    def note(s,kind,inner):
        bg,bc=NOTE[kind]
        s.rows.append(f'<tr><td style="border: none;"></td><td style="padding: 0 14px 10px 8px; border: none;"><div style="padding: 6px 12px; background-color: {bg}; border-left: 5px solid {bc};">{inner}</div></td></tr>')
        return s
    def full(s,inner):
        s.rows.append(f'<tr><td colspan="2" style="padding: 10px 14px; border: none; border-top: 1px solid {LINE};">{inner}</td></tr>'); return s
    def html(s): return f'<table style="width: 100%; border-collapse: collapse; border: 1px solid {LINE}; margin-bottom: 28px;"><tbody>'+'\n'.join(s.rows)+'</tbody></table>'
def make_badges(n=6):
    from PIL import ImageDraw,ImageFont
    f0='/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
    for k in range(1,n+1):
        S=176; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
        d.ellipse((8,8,S-8,S-8),fill=(179,38,30),outline=(255,255,255),width=14)
        f=ImageFont.truetype(f0,int(S*.52)); f.set_variation_by_name('Bold'); b=d.textbbox((0,0),str(k),font=f)
        d.text(((S-(b[2]-b[0]))/2-b[0],(S-(b[3]-b[1]))/2-b[1]),str(k),font=f,fill='white')
        im.resize((44,44),Image.LANCZOS).save(f'images/badge_{k}.png')
