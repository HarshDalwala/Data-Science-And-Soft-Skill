import cv2 as c
import numpy as np
# Synthetic illustrations, not photographs.
for name in ['notebook_page','wall','desk','shelf']:
    a=np.full((700,1000,3),220,np.uint8)
    if name=='notebook_page':
        c.rectangle(a,(120,35),(880,665),(250,250,245),-1)
        for y in range(100,650,35):
            c.line(a,(140,y),(860,y),(220,190,170),1)
            c.putText(a,'Computer vision - filters and edges',(170,y-5),c.FONT_HERSHEY_SIMPLEX,.65,(40,40,40),2)
    elif name=='desk':
        for x,y in [(100,100),(450,300),(700,100)]: c.rectangle(a,(x,y),(x+180,y+140),(50,100,150),-1)
    elif name=='shelf':
        for y in range(30,650,150):
            c.line(a,(0,y+120),(999,y+120),(30,30,30),8)
            for x in range(20,950,65): c.rectangle(a,(x,y),(x+45,y+110),(40,100,160),-1)
    c.imwrite(name+'.jpg',a)
