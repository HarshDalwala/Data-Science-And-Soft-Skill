"""Create an evidence sheet from actual saved image files, not GUI screenshots."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

root = Path(__file__).resolve().parents[1]
font = ImageFont.load_default(size=22)
small = ImageFont.load_default(size=17)
heading = ImageFont.load_default(size=34)
entries = [
    ("B1: Synthetic food input", root / "inputs/food_biryani.jpg"),
    ("B1: Grayscale conversion", root / "outputs/grayscale_food.jpg"),
    ("B2: Resized 256 x 256", root / "outputs/menu_resized.jpg"),
    ("B2: Blue channel", root / "outputs/blue_channel.png"),
    ("B2: Green channel", root / "outputs/green_channel.png"),
    ("B2: Red channel", root / "outputs/red_channel.png"),
    ("B3: Rotation", root / "outputs/label_rotated.jpg"),
    ("B3: Lower-right crop", root / "outputs/label_cropped.jpg"),
    ("B3: Flip", root / "outputs/label_flipped.jpg"),
    ("B3: Canny edges", root / "outputs/label_edges.jpg"),
    ("B4: Offline portrait input", root / "inputs/sample_face.jpg"),
    ("B4: Offline face detection", root / "outputs/face_demo_detected.jpg"),
]
cols, cellw, cellh = 2, 550, 335
page=Image.new("RGB",(cols*cellw+40, 125+((len(entries)+cols-1)//cols)*cellh),(239,243,247))
d=ImageDraw.Draw(page)
d.text((20,16),"Section B | Processed output preview",font=heading,fill=(18,37,54))
d.text((20,60),"Saved image results from supplied samples; not desktop screenshots.",font=small,fill=(65,80,94))
for i,(label,path) in enumerate(entries):
    x=20+(i%cols)*cellw;y=105+(i//cols)*cellh
    d.rounded_rectangle((x,y,x+cellw-12,y+cellh-12),radius=12,fill="white")
    d.text((x+15,y+10),label,font=font,fill=(18,37,54))
    im=Image.open(path).convert("RGB")
    im.thumbnail((cellw-35,cellh-69),Image.Resampling.LANCZOS)
    page.paste(im,(x+(cellw-12-im.width)//2,y+45+(cellh-65-im.height)//2))
page.save(root/"outputs/output_preview.png")
