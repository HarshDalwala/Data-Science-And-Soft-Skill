"""Section B — Task 2: Menu Photo Resizer and Colour Channel Analyser."""
import argparse
from common import INPUTS, OUTPUTS, load_image, save_image, display_images, channel_analysis

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", nargs="?", default=str(INPUTS / "food_biryani.jpg"))
    parser.add_argument("--no-gui", action="store_true")
    args = parser.parse_args()
    print("Section B — Task 2")
    try:
        resized, b, g, r, means = channel_analysis(load_image(args.image))
        assert resized.shape == (256, 256, 3)
        print("Resized dimensions: 256 × 256 pixels")
        for name, value in means.items():
            print(f"{name} channel average: {value:.2f}")
        dominant = max(means, key=means.get)
        print(f"{dominant} has the highest average intensity, suggesting a {dominant.lower()}-weighted overall image colour (including background and lighting).")
        images = {"Resized Menu Photo": resized, "Blue Channel": b, "Green Channel": g, "Red Channel": r}
        for filename, frame in zip(["menu_resized.jpg", "blue_channel.png", "green_channel.png", "red_channel.png"], images.values()):
            save_image(OUTPUTS / filename, frame)
        display_images(images, args.no_gui)
    except (FileNotFoundError, OSError) as exc:
        print(f"Error: {exc}")
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
