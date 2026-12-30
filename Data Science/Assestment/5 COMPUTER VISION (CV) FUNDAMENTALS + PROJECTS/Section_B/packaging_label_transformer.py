"""Section B — Task 3: Packaging Label Transformer and Edge Scanner."""
import argparse
import cv2
from common import INPUTS, OUTPUTS, load_image, save_image, display_images, rotate_bound, edge_scan

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", nargs="?", default=str(INPUTS / "food_packaging.jpg"))
    parser.add_argument("--no-gui", action="store_true")
    args = parser.parse_args()
    print("Section B — Task 3")
    try:
        original = load_image(args.image)
        rotated = rotate_bound(original, -90)  # negative angle: clockwise
        h, w = rotated.shape[:2]
        cropped = rotated[h//2:, w//2:]
        flipped = cv2.flip(cropped, 1)
        edges, count = edge_scan(flipped, low=50, high=150)
        images = {"Rotated 90 Degrees Clockwise": rotated, "Lower-Right Crop": cropped, "Horizontally Flipped Label": flipped, "Label Edges": edges}
        for filename, frame in zip(["label_rotated.jpg", "label_cropped.jpg", "label_flipped.jpg", "label_edges.jpg"], images.values()):
            save_image(OUTPUTS / filename, frame)
        print(f"Rotated shape: {rotated.shape}; crop shape: {cropped.shape}")
        print(f"Edge pixels: {count}; saved label_edges.jpg")
        display_images(images, args.no_gui)
    except (FileNotFoundError, OSError) as exc:
        print(f"Error: {exc}")
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
