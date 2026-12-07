"""Contact sheets of extracted figures: python3 contact.py <figs_dir> <out_prefix>"""
import sys
from PIL import Image, ImageDraw
d_, pre = sys.argv[1], sys.argv[2]
rows=[r.split('\t') for r in open(d_+'/figs.tsv').read().splitlines()]
for k in range(0,len(rows),24):
    out=Image.new('RGB',(1800,1600),'white'); d=ImageDraw.Draw(out)
    for i,r in enumerate(rows[k:k+24]):
        im=Image.open(d_+'/'+r[0]); im.thumbnail((290,370))
        x,y=(i%6)*300,(i//6)*400
        out.paste(im,(x,y+14)); d.text((x,y),r[0]+' p'+r[1],fill='red')
    out.save(f'{pre}{k//24}.png')
print(len(rows))
