"""Render pages with % grid for choosing manual crops: python3 grid.py <out.png> page [page...]"""
import sys, pymupdf
from PIL import Image, ImageDraw
doc=pymupdf.open("/root/.claude/uploads/a60b7d0c-0232-5ccb-afd9-29652aba0483/4bb83b7b-5_6190759340694050997_2.pdf")
ims=[]
for p in map(int, sys.argv[2:]):
    pix=doc[p-1].get_pixmap(dpi=50); im=Image.frombytes("RGB",(pix.width,pix.height),pix.samples)
    d=ImageDraw.Draw(im)
    for i in range(1,20):
        y=im.height*i/20; x=im.width*i/20; c=(255,0,0) if i%2==0 else (255,180,180)
        d.line([(0,y),(im.width,y)],fill=c); d.line([(x,0),(x,im.height)],fill=(0,0,255) if i%2==0 else (180,180,255))
        if i%2==0: d.text((2,y-10),f"{i*5}",fill='red'); d.text((x+2,2),f"{i*5}",fill='blue')
    d.rectangle([0,0,im.width-1,im.height-1],outline='black',width=3); d.text((im.width//2,im.height-12),f"PAGE {p}",fill='black')
    ims.append(im)
w,h=ims[0].size
out=Image.new('RGB',(len(ims)*(w+10),h),'white')
for i,im in enumerate(ims): out.paste(im,(i*(w+10),0))
out.save(sys.argv[1])
