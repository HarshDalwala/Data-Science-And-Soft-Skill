from PIL import Image, ImageDraw
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parent
for i,(w,h) in enumerate([(800,600),(720,900),(900,650)],1):
 im=Image.new('RGB',(w,h),(232,229,222)); d=ImageDraw.Draw(im); x=w//2;y=h//2
 d.ellipse((x-220,y+100,x+220,y+160),fill=(190,187,180))
 if i==1:
  d.rounded_rectangle((x-190,y-130,x+190,y+130),radius=55,fill=(145,153,161),outline=(75,82,90),width=5)
  for k in range(10): d.rounded_rectangle((x-180+k*3,y-125+k*3,x+180-k*3,y+100-k*3),radius=45,outline=(180+k*5,185+k*4,190+k*3),width=3)
  d.rectangle((x-20,y-145,x+20,y-105),fill=(70,75,80))
 elif i==2:
  d.ellipse((x+60,y-90,x+190,y+90),fill=(32,95,145));d.ellipse((x+85,y-65,x+165,y+65),fill=(232,229,222));d.rounded_rectangle((x-125,y-150,x+110,y+145),radius=35,fill=(40,125,185));d.ellipse((x-125,y-165,x+110,y-100),fill=(20,65,100))
 else:
  d.polygon([(x-210,y-130),(x+150,y-170),(x+210,y+115),(x-150,y+155)],fill=(240,235,210));d.polygon([(x-210,y-145),(x+150,y-185),(x+205,y+90),(x-155,y+130)],fill=(155,48,52));d.text((x-100,y-40),'COMPUTER VISION',fill='white')
 a=np.asarray(im).astype(float); a+=np.random.default_rng(i).normal(0,2,a.shape);Image.fromarray(np.clip(a,0,255).astype('uint8')).save(p/f'item{i}.jpg',quality=95)
