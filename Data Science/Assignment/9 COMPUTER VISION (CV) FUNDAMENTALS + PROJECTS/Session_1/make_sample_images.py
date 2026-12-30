"""Generate synthetic illustrations, not actual photographs."""
import cv2
import numpy as np
from pathlib import Path
root = Path(__file__).resolve().parent
rng = np.random.default_rng(42)
desk = np.full((480,640,3),(100,155,195),np.uint8)
cv2.rectangle(desk,(80,70),(360,310),(220,235,245),-1)
for y in range(100,300,22): cv2.line(desk,(100,y),(340,y),(150,160,170),1)
cv2.rectangle(desk,(390,100),(570,250),(35,45,55),-1)
cv2.rectangle(desk,(405,115),(555,235),(200,120,40),-1)
cv2.line(desk,(100,350),(330,390),(20,40,220),12)
cv2.circle(desk,(510,365),45,(40,80,180),-1)
cv2.imwrite(str(root/'desk.jpg'),desk)
room = np.full((480,640,3),(180,200,220),np.uint8)
cv2.fillPoly(room,[np.array([[0,330],[640,330],[640,480],[0,480]])],(100,140,170))
cv2.line(room,(320,0),(320,330),(130,150,170),3)
cv2.rectangle(room,(60,70),(240,230),(220,180,110),-1)
cv2.rectangle(room,(370,250),(570,390),(80,110,140),-1)
for state, factors in [('on',[.85,.95,1.05]),('off',[.12,.19,.25])]:
    for i,f in enumerate(factors,1):
        img=np.clip(room.astype(float)*f+rng.normal(0,2,room.shape),0,255).astype(np.uint8)
        cv2.imwrite(str(root/f'room_{state}_{i}.jpg'),img)
