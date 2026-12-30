"""Section C — Mini Capstone: Food Delivery Image Quality Inspector."""
import argparse
from pathlib import Path
import csv
import cv2

from common import INPUTS, OUTPUTS, load_image, save_image, display_images, channel_analysis, rotate_bound, edge_scan

MENU = """
FOOD DELIVERY IMAGE QUALITY INSPECTOR
1. Load & inspect image
2. Resize and analyse colour channels
3. Apply transformation pipeline
4. Run edge-based quality scan
5. Exit
"""

def output_folder(path):
    folder = OUTPUTS / Path(path).stem
    folder.mkdir(parents=True, exist_ok=True)
    return folder

def inspect(image, path, no_gui):
    folder = output_folder(path)
    h, w, channels = image.shape
    print(f"Height: {h} | Width: {w} | Channels: {channels}")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    filename = Path(path).stem + "_gray.jpg"
    print(f"Saved: {save_image(folder / filename, gray).name}")
    display_images({"Original": image, "Grayscale": gray}, no_gui)

def analyse(image, path, no_gui):
    folder = output_folder(path)
    resized, b, g, r, means = channel_analysis(image)
    for channel, value in means.items():
        print(f"{channel} average intensity: {value:.2f}")
    print("Dominant mean channel:", max(means, key=means.get))
    images = {"Resized": resized, "Blue": b, "Green": g, "Red": r}
    for name, im in images.items():
        save_image(folder / f"capstone_{name.lower()}.png", im)
    with (folder / "channel_analysis.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["colour_channel", "average_intensity"])
        writer.writerows((name, f"{value:.2f}") for name, value in means.items())
    display_images(images, no_gui)

def transform(image, path, angle, no_gui):
    folder = output_folder(path)
    rotated = rotate_bound(image, angle)
    h, w = rotated.shape[:2]
    # Retain the central 60% of width and height.
    cw, ch = max(1, round(w * .6)), max(1, round(h * .6))
    x, y = (w-cw)//2, (h-ch)//2
    cropped = rotated[y:y+ch, x:x+cw]
    flipped = cv2.flip(cropped, 1)
    images = {"Rotated": rotated, "Central 60% Crop": cropped, "Flipped": flipped}
    for filename, frame in zip(["capstone_rotated.jpg", "capstone_cropped.jpg", "capstone_flipped.jpg"], images.values()):
        save_image(folder / filename, frame)
    print(f"Rotation: {angle:g} degrees | Crop: {cw} × {ch} pixels")
    display_images(images, no_gui)

def quality(image, path, no_gui):
    folder = output_folder(path)
    edges, count = edge_scan(image)
    verdict = "High texture (good detail)" if count > 5000 else "Low texture (may need re-shoot)"
    print(f"Total edge pixels: {count}")
    print(f"Quality verdict: {verdict}")
    save_image(folder / "capstone_edges.png", edges)
    with (folder / "quality_report.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["filename", "edge_pixels", "threshold", "quality_verdict"])
        writer.writerow([Path(path).name, count, 5000, verdict])
    display_images({"Quality Scan - Edges": edges}, no_gui)
    return count, verdict

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-gui", action="store_true")
    args = parser.parse_args()
    default = INPUTS / "food_biryani.jpg"
    current_path, image = None, None
    while True:
        print(MENU)
        try:
            choice = input("Select 1–5: ").strip()
            if choice == "5":
                print("Exiting inspector.")
                break
            if choice not in {"1", "2", "3", "4"}:
                print("Invalid choice. Enter a number from 1 to 5.")
                continue
            if choice == "1" or image is None:
                proposed = input(f"Image path [Enter for {default.name}]: ").strip() or str(default)
                candidate = load_image(proposed)
                image, current_path = candidate, proposed
            if choice == "1":
                inspect(image, current_path, args.no_gui)
            elif choice == "2":
                analyse(image, current_path, args.no_gui)
            elif choice == "3":
                angle = float(input("Rotation angle in degrees: "))
                if not (-360 <= angle <= 360):
                    raise ValueError("Enter an angle between -360 and 360 degrees.")
                transform(image, current_path, angle, args.no_gui)
            elif choice == "4":
                quality(image, current_path, args.no_gui)
        except (FileNotFoundError, ValueError, OSError, cv2.error) as exc:
            print(f"Error: {exc}")
        except (EOFError, KeyboardInterrupt):
            print("\nExiting inspector.")
            break

if __name__ == "__main__":
    main()
