"""Bri, 27 Nov: sequins are cut into single pieces so they can drift apart on scroll."""
import json, os
from PIL import Image
import numpy as np
from scipy import ndimage
ROOT='/home/claude/ophi-site/assets/press/'
def pieces(name):
    cache=ROOT+name+'.json'
    if os.path.exists(cache): return json.load(open(cache))
    im=Image.open(ROOT+name+'.webp').convert('RGBA'); a=np.array(im); W,H=im.size
    lab,n=ndimage.label(ndimage.binary_dilation(a[:,:,3]>20,iterations=1)); out=[]; k=0
    for i,s in enumerate(ndimage.find_objects(lab)):
        w=s[1].stop-s[1].start; h=s[0].stop-s[0].start
        if w*h<120: continue
        b=a.copy(); b[lab!=i+1,3]=0; f=f'{name}-{k}.webp'
        Image.fromarray(b).crop((s[1].start,s[0].start,s[1].stop,s[0].stop)).save(ROOT+f,'WEBP',quality=90)
        out.append([f,round(s[1].start/W*100,2),round(s[0].start/H*100,2),round(w/W*100,2)]); k+=1
    d={'ar':f'{W}/{H}','p':out}; json.dump(d,open(cache,'w')); return d
def spill(name,style,cls='',extra=''):
    d=pieces(name)
    return (f'<div class="deco spill {cls}" aria-hidden="true"{extra} style="aspect-ratio:{d["ar"]};{style}">'+
            ''.join(f'<img src="/assets/press/{f}" alt="" style="left:{x}%;top:{y}%;width:{w}%">' for f,x,y,w in d['p'])+'</div>')
if __name__=='__main__':
    for n in ['sequins-silver','sequins-silver-black','sequins-red-pink','sequins-coral-lilac']: print(n,len(pieces(n)['p']))
