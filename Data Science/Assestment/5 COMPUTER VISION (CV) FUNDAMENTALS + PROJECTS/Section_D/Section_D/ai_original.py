"""Section D, Step 1 — original AI-generated processing example."""
import argparse
from pathlib import Path
import cv2

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("image", nargs="?", default=str(root / "inputs" / "food_biryani.jpg"))
parser.add_argument("--no-gui", action="store_true")
args = parser.parse_args()

# Read, standardise, smooth and find edges.
original = cv2.imread(args.image)
resized = cv2.resize(original, (300, 300), interpolation=cv2.INTER_AREA)
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blurred, 50, 150)
count = cv2.countNonZero(edges)

# Convert edges to 3 channels so that concatenation has matching dimensions.
combined = cv2.hconcat([resized, cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)])
output = Path(__file__).resolve().parent / "ai_edge_output.jpg"
cv2.imwrite(str(output), edges)
print(f"Total edge pixels: {count}; saved filename: {output.name}")
if not args.no_gui:
    cv2.namedWindow("Original Colour and Edge Map", cv2.WINDOW_NORMAL)
    cv2.imshow("Original Colour and Edge Map", combined)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
