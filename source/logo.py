"""Draws the Hamrah logo set as SVG with the lettering turned into outlines: python3 logo.py <fontsource folder> <out folder>"""
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F,O=sys.argv[1:]
serif=instantiateVariableFont(TTFont(F+'/newsreader/files/newsreader-latin-standard-normal.woff2'),{'opsz':36,'wght':500})
sans=instantiateVariableFont(TTFont(F+'/figtree/files/figtree-latin-wght-normal.woff2'),{'wght':500})
def word(font,t,x,base,cap,track):
    gs=font.getGlyphSet();cm=font.getBestCmap();b=BoundsPen(gs);gs['H'].draw(b);k=cap/b.bounds[3];p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));first=BoundsPen(gs);gs[cm[ord(t[0])]].draw(first);x-=first.bounds[0]*k
    for c in t:
        g=cm[ord(c)];gs[g].draw(TransformPen(p,(k,0,0,-k,x,base)));b=BoundsPen(gs);gs[g].draw(b);right=x+b.bounds[2]*k;x+=gs[g].width*k+track
    return p.getCommands(),right
def grad(top,mid,low,y1=-2,y2=200): return f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="40" y1="{y1}" x2="104" y2="{y2}"><stop stop-color="{top}"/><stop offset=".5" stop-color="{mid}"/><stop offset="1" stop-color="{low}"/></linearGradient><linearGradient id="b" gradientUnits="userSpaceOnUse" x1="43" y1="0" x2="101" y2="0"><stop stop-color="#C9705F"/><stop offset="1" stop-color="{top}"/></linearGradient>'
G=grad('#F9DC8E','#F3C27E','#CF7463')
def sym(foot=5,h=200): return f'<path d="M40 97C57 118 87 118 104 97V132C87 149 57 149 40 132Z" fill="url(#b)"/><path d="M20 0A24 24 0 1 1 20 48A24 24 0 1 1 20 0ZM-3 81A23 23 0 0 1 43 81V{h-foot}A{foot} {foot} 0 0 1 {43-foot} {h}H{-3+foot}A{foot} {foot} 0 0 1 -3 {h-foot}ZM124 0A24 24 0 1 1 124 48A24 24 0 1 1 124 0ZM101 81A23 23 0 0 1 147 81V{h-foot}A{foot} {foot} 0 0 1 {147-foot} {h}H{101+foot}A{foot} {foot} 0 0 1 101 {h-foot}Z" fill="url(#g)"/>'
def write(n,vb,body,defs=G,size=''): open(f'{O}/{n}','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{size}><defs>{defs}</defs>{body}</svg>')
a,r1=word(serif,'HAMRAH',330,150,108,17)
b,r2=word(sans,'PARTNERS',332,226,44,30)
W=round(max(r1,r2)+2)
def logo(tile,ink): return f'{tile}<g transform="translate(50.8 32) scale(1.08)">{sym()}</g><path d="{a}{b}" fill="{ink}"/>'
sz=f' width="{W}" height="280"'
write('logo-on-dark.svg',f'0 0 {W} 280',logo('<rect width="280" height="280" rx="60" fill="#FFE9DC" fill-opacity=".09"/>','#FFF8F0'),size=sz)
write('logo.svg',f'0 0 {W} 280',logo('<rect width="280" height="280" rx="60" fill="#3A0F2E"/>','#2B0E22'),size=sz)
write('icon.svg','0 0 280 280',f'<rect width="280" height="280" rx="60" fill="#3A0F2E"/><g transform="translate(43.6 22) scale(1.18)">{sym()}</g>')
write('icon-square.svg','0 0 280 280',f'<rect width="280" height="280" fill="#3A0F2E"/><g transform="translate(58 42) scale(.98)" transform-origin="0 0">{sym()}</g>'.replace('translate(58 42) scale(.98)','translate(69.4 42) scale(.98)'))
write('partners.svg','-4 0 152 190',sym(5,200),defs=grad('#FFD968','#FBCB6C','#D97C66'),size=' width="152" height="190"')
print(W)
