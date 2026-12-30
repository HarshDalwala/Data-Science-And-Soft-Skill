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

# Make a simulated packaging image in which rotating clockwise gives a mirrored
# label in the lower-right quadrant; the specified crop/flip brings it upright.
upright = Image.new("RGB",(900,650),(184,177,166))
d = ImageDraw.Draw(upright)
d.rounded_rectangle((85,52,815,597),radius=45,fill=(205,169,115),outline=(125,94,53),width=5)
d.rounded_rectangle((120,95,780,165),radius=15,fill=(39,91,76))
d.text((165,113),"CLOUD KITCHEN  |  MEAL PACK",fill="white",font=ImageFont.load_default(size=32))
label = Image.new("RGB",(370,260),(250,248,240));ld=ImageDraw.Draw(label)
font=ImageFont.load_default(size=23);small=ImageFont.load_default(size=16)
ld.rectangle((4,4,365,255),outline=(25,25,25),width=3)
ld.text((17,13),"NUTRITION FACTS",font=font,fill=(20,20,20))
ld.line((15,49,353,49),fill=(35,35,35),width=3)
for i,(k,v) in enumerate([("Serving size","250 g"),("Energy","410 kcal"),("Protein","12 g"),("Fat","14 g"),("Carbohydrate","58 g")]):
    y0=60+i*31;ld.text((18,y0),k,font=small,fill=(20,20,20));ld.text((245,y0),v,font=small,fill=(20,20,20));ld.line((15,y0+25,355,y0+25),fill=(60,60,60))
upright.paste(label.transpose(Image.Transpose.FLIP_LEFT_RIGHT),(480,335))
a=cv2.cvtColor(np.array(upright),cv2.COLOR_RGB2BGR)
save("food_packaging.jpg",cv2.rotate(a,cv2.ROTATE_90_COUNTERCLOCKWISE))
print("Created two synthetic food and packaging images.")
