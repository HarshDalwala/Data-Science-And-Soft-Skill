"""Section B — Task 1: Food Image Loader and Inspector."""
import argparse
import cv2
from common import INPUTS, OUTPUTS, load_image, save_image, display_images

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", nargs="?", default=str(INPUTS / "food_biryani.jpg"))
    parser.add_argument("--no-gui", action="store_true")
    args = parser.parse_args()
    print("Section B — Task 1")
    try:
        original = load_image(args.image)
        h, w, channels = original.shape
        print(f"Height: {h} pixels\nWidth: {w} pixels\nColour channels: {channels}")
        gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)
        path = save_image(OUTPUTS / "grayscale_food.jpg", gray)
        print(f"Saved: {path.name}")
        display_images({"Original Food Image": original, "Grayscale Food Image": gray}, args.no_gui)
    except (FileNotFoundError, OSError) as exc:
        print(f"Error: {exc}")
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
