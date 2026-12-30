"""Check the saved outputs, quality rule, and invalid-input handling."""
import ast
import csv
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
import cv2
import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
import food_quality_inspector as inspector
from common import load_image

for p in root.rglob("*.py"):
    ast.parse(p.read_text(encoding="utf-8"))
print("PASS: all Python scripts parse")

for stem in ("food_biryani", "food_soup"):
    image=load_image(root/"inputs"/f"{stem}.jpg")
    out=root/"outputs"/stem
    gray=cv2.imread(str(out/f"{stem}_gray.jpg"),cv2.IMREAD_GRAYSCALE)
    assert gray.shape==image.shape[:2]
    resized=load_image(out/"capstone_resized.png")
    assert resized.shape==(256,256,3)
    for c in ("blue","green","red"):
        channel=cv2.imread(str(out/f"capstone_{c}.png"),cv2.IMREAD_GRAYSCALE)
        assert channel.shape==(256,256)
    rot=load_image(out/"capstone_rotated.jpg")
    crop=load_image(out/"capstone_cropped.jpg")
    flip=load_image(out/"capstone_flipped.jpg")
    assert crop.shape[:2]==tuple(max(1,round(d*.6)) for d in rot.shape[:2])
    assert crop.shape==flip.shape
    assert np.mean(np.abs(cv2.flip(crop,1).astype(float)-flip.astype(float)))<8
    edges=cv2.imread(str(out/"capstone_edges.png"),cv2.IMREAD_GRAYSCALE)
    assert edges.shape==image.shape[:2]
    count=cv2.countNonZero(edges)
    with (out/"quality_report.csv").open() as file:
        row=next(csv.DictReader(file))
    assert int(row["edge_pixels"])==count
    assert row["quality_verdict"]==("High texture (good detail)" if count>5000 else "Low texture (may need re-shoot)")
    print(f"PASS: {stem} — all outputs, {count} edge pixels, {row['quality_verdict']}")
# Explicitly check both sides of the threshold, including equality.
with TemporaryDirectory() as folder, patch.object(inspector,"OUTPUTS",Path(folder)):
    for count in (5000,5001):
        with patch.object(inspector,"edge_scan",return_value=(np.ones((2,2),dtype=np.uint8),count)):
            _,v=inspector.quality(np.zeros((2,2,3),dtype=np.uint8),"test.jpg",True)
            assert (v.startswith("High"))==(count>5000)
print("PASS: quality threshold is strictly greater than 5000")
commands="9\n1\nmissing_input.jpg\n1\n\n3\nnot-an-angle\n5\n"
run=subprocess.run([sys.executable,str(root/"food_quality_inspector.py"),"--no-gui"],cwd=root,input=commands,text=True,capture_output=True,check=True)
assert "Invalid choice" in run.stdout and "Unable to read image" in run.stdout and "Error:" in run.stdout and "Exiting inspector" in run.stdout
print("PASS: invalid choice, missing file, invalid angle and menu exit")
print("NOT TESTED: desktop display windows; physical screenshots must be taken locally.")
