"""Preview actual processed image files. Does not simulate a desktop screenshot."""
from pathlib import Path
import csv
from PIL import Image, ImageDraw, ImageFont

root=Path(__file__).resolve().parents[1]
font=ImageFont.load_default(size=22)
small=ImageFont.load_default(size=17)
heading=ImageFont.load_default(size=32)
sub=ImageFont.load_default(size=18)
stems=["food_biryani","food_soup"]
steps=[
    ("Original synthetic input", lambda s: root/"inputs"/f"{s}.jpg"),
    ("Grayscale", lambda s: root/"outputs"/s/f"{s}_gray.jpg"),
    ("Resized (256 x 256)", lambda s: root/"outputs"/s/"capstone_resized.png"),
    ("Blue channel", lambda s: root/"outputs"/s/"capstone_blue.png"),
    ("Green channel", lambda s: root/"outputs"/s/"capstone_green.png"),
    ("Red channel", lambda s: root/"outputs"/s/"capstone_red.png"),
    ("30-degree rotation", lambda s: root/"outputs"/s/"capstone_rotated.jpg"),
    ("Central 60% crop", lambda s: root/"outputs"/s/"capstone_cropped.jpg"),
    ("Horizontal flip", lambda s: root/"outputs"/s/"capstone_flipped.jpg"),
    ("Canny edge map", lambda s: root/"outputs"/s/"capstone_edges.png"),
]
W=1160; cellw=550; cellh=265; top=155
page=Image.new("RGB",(W,top+len(steps)*cellh+20),(239,243,247))
d=ImageDraw.Draw(page)
d.text((25,17),"Section C | Capstone image processing results",font=heading,fill=(15,38,54))
d.text((25,59),"Actual saved outputs from synthetic food samples; not desktop screenshots.",font=small,fill=(47,65,83))
for j,stem in enumerate(stems):
    with (root/"outputs"/stem/"quality_report.csv").open() as f: row=next(csv.DictReader(f))
    x=25+j*(cellw+10)
    d.text((x,92),stem.replace("_"," ").title(),font=font,fill=(15,38,54))
    d.text((x,119),f"{row['edge_pixels']} edge pixels | {row['quality_verdict']}",font=sub,fill=(47,65,83))
for i,(label,pathfn) in enumerate(steps):
    for j,stem in enumerate(stems):
        x=25+j*(cellw+10);y=top+i*cellh
        d.rounded_rectangle((x,y,x+cellw-8,y+cellh-11),radius=9,fill="white")
        d.text((x+13,y+10),label,font=font,fill=(15,38,54))
        im=Image.open(pathfn(stem)).convert("RGB")
        im.thumbnail((cellw-28,cellh-63),Image.Resampling.LANCZOS)
        page.paste(im,(x+(cellw-8-im.width)//2,y+42+(cellh-57-im.height)//2))
page.save(root/"outputs"/"output_preview.png")
