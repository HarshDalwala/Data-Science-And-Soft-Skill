"""Generate reproducible synthetic fixtures for CV testing (not photographs)."""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
rng = np.random.default_rng(42)
H, W = 650, 900

def base_dish():
    y, x = np.indices((H,W))
    bg = np.zeros((H,W,3), dtype=float)
    texture = 5*np.sin(x/8) + 3*np.sin(x/29) + rng.normal(0,1.7,(H,W))
    bg[:] = [102, 139, 166]
    bg += texture[...,None]
    return np.clip(bg,0,255).astype(np.uint8)

def save(name, array):
    assert cv2.imwrite(str(HERE / name),array)

# High texture: plate filled with thousands of individually drawn rice grains.
biryani = base_dish()
cv2.ellipse(biryani,(450,336),(310,270),0,0,360,(60,67,75),-1)
cv2.ellipse(biryani,(450,318),(315,266),0,0,360,(238,238,236),-1)
cv2.ellipse(biryani,(450,318),(260,216),0,0,360,(100,157,210),-1)
for _ in range(8500):
    xx,yy = rng.integers(190,711),rng.integers(102,535)
    if ((xx-450)/255)**2+((yy-318)/211)**2>1: continue
    colors = [(172,217,244),(90,157,232),(185,220,236),(45,99,171),(72,129,192)]
    col=colors[int(rng.integers(len(colors)))]
    angle=float(rng.uniform(0,180))
    cv2.ellipse(biryani,(int(xx),int(yy)),(int(rng.integers(3,8)),int(rng.integers(1,3))),angle,0,360,col,-1,cv2.LINE_AA)
for xx,yy in [(350,240),(515,400),(400,370),(550,200),(270,330)]:
    cv2.circle(biryani,(xx,yy),25,(49,100,156),-1,cv2.LINE_AA)
    for _ in range(50):
        a,b=rng.integers(-16,17,2)
        cv2.line(biryani,(xx+int(a),yy+int(b)),(xx+int(a)+4,yy+int(b)+3),(83,151,210),1,cv2.LINE_AA)
for _ in range(65):
    xx,yy=rng.integers(-180,181),rng.integers(-165,166)
    if (xx/180)**2+(yy/165)**2<=1:
        cv2.ellipse(biryani,(450+int(xx),318+int(yy)),(7,3),float(rng.uniform(0,180)),0,360,(44,118,51),-1,cv2.LINE_AA)
save("food_biryani.jpg",biryani)

# Low texture: smooth soup with a gentle gradient and a simple bowl outline.
soup=base_dish()
cv2.ellipse(soup,(450,333),(285,246),0,0,360,(65,69,75),-1)
cv2.ellipse(soup,(450,315),(280,244),0,0,360,(235,235,235),-1)
y,x=np.indices((H,W))
rad=((x-450)/230)**2+((y-315)/192)**2
mask=rad<=1
soup[mask]=np.stack([70+25*rad[mask],130+30*rad[mask],205+25*rad[mask]],axis=-1).astype(np.uint8)
save("food_soup.jpg", soup)

print("Created two synthetic food input images.")
