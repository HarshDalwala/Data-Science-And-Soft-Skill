"""Shared helpers for Section B. Paths resolve from project root."""
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent
INPUTS = ROOT / "inputs"
OUTPUTS = ROOT / "outputs"

def load_image(path):
    image = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if image is None:
        raise FileNotFoundError(f"Unable to read image: {path}")
    return image

def save_image(path, image):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(path), image):
        raise OSError(f"Unable to save image: {path}")
    return path

def display_images(images, no_gui=False):
    if no_gui:
        return
    try:
        for name, image in images.items():
            cv2.namedWindow(name, cv2.WINDOW_NORMAL)
            cv2.imshow(name, image)
        print("Press any key in an image window to close the windows.")
        cv2.waitKey(0)
    finally:
        cv2.destroyAllWindows()

def rotate_bound(image, angle):
    """Rotate about the centre; expand the canvas to preserve the subject."""
    h, w = image.shape[:2]
    matrix = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1.0)
    cos, sin = abs(matrix[0, 0]), abs(matrix[0, 1])
    new_w = max(1, int(np.ceil(round(w * cos + h * sin, 8))))
    new_h = max(1, int(np.ceil(round(h * cos + w * sin, 8))))
    matrix[0, 2] += (new_w - w) / 2
    matrix[1, 2] += (new_h - h) / 2
    return cv2.warpAffine(image, matrix, (new_w, new_h))

def channel_analysis(image):
    resized = cv2.resize(image, (256, 256), interpolation=cv2.INTER_AREA)
    b, g, r = cv2.split(resized)
    means = {"Blue": float(b.mean()), "Green": float(g.mean()), "Red": float(r.mean())}
    return resized, b, g, r, means

def edge_scan(image, low=50, high=150):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), sigmaX=0)
    edges = cv2.Canny(blurred, low, high)
    return edges, cv2.countNonZero(edges)
