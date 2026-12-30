"""Automated tests: image operations and simulated webcam control flow."""
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock
import tempfile
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from common import load_image, rotate_bound, channel_analysis, edge_scan
import delivery_agent_verifier as agent

food = load_image(ROOT / "inputs/food_biryani.jpg")
assert food.shape == (650, 900, 3)
try:
    load_image(ROOT / "inputs/nonexistent.jpg")
except FileNotFoundError:
    print("PASS: missing image validation")
else:
    raise AssertionError("Missing file was not detected")

gray = cv2.imread(str(ROOT / "outputs/grayscale_food.jpg"), cv2.IMREAD_GRAYSCALE)
assert gray.shape == food.shape[:2]
resized, b, g, r, means = channel_analysis(food)
assert resized.shape == (256, 256, 3)
assert all(channel.shape == (256, 256) for channel in (b, g, r))
assert all(0 <= v <= 255 for v in means.values())
print("PASS: grayscale dimensions, resize, channel shapes and means")

package = load_image(ROOT / "inputs/food_packaging.jpg")
rotated = rotate_bound(package, -90)
assert rotated.shape == (650, 900, 3)
crop = rotated[325:, 450:]
assert crop.shape == (325, 450, 3)
edges, label_count = edge_scan(cv2.flip(crop, 1))
assert edges.shape == crop.shape[:2] and label_count > 0
print("PASS: bound rotation, quadrant crop, flip and label edges")

# Actual cascade load and invocation (no physical webcam present).
cascade = agent.load_cascade()
blank = np.zeros((300, 400, 3), dtype=np.uint8)
assert agent.annotate(blank.copy(), cascade).shape == blank.shape
print("PASS: Haar cascade loads and runs on a blank test image")
face = load_image(ROOT / "inputs/sample_face.jpg")
result, count = agent.annotate(face.copy(), cascade, label="Face Detected (Demo)", return_count=True)
assert count >= 1 and result.shape == face.shape
print(f"PASS: actual Haar cascade detects {count} face(s) on the bundled offline sample")

# Simulate camera frames and keyboard inputs s then q; no fake snapshot
# is persisted to the delivery folder. This does not test a physical camera.
fake_cap = MagicMock()
fake_cap.isOpened.return_value = True
fake_cap.read.side_effect = [(True, blank.copy()), (True, blank.copy())]
fake_cascade = MagicMock()
fake_cascade.detectMultiScale.return_value = np.array([[110, 90, 90, 100]])
with tempfile.TemporaryDirectory() as temp:
    with patch.object(agent, "load_cascade", return_value=fake_cascade), \
         patch.object(agent.cv2, "VideoCapture", return_value=fake_cap) as constructor, \
         patch.object(agent.cv2, "namedWindow"), \
         patch.object(agent.cv2, "imshow") as display, \
         patch.object(agent.cv2, "waitKey", side_effect=[ord("s"), ord("q")]), \
         patch.object(agent.cv2, "destroyAllWindows") as close, \
         patch.object(agent, "OUTPUTS", Path(temp)):
        assert agent.main([]) == 0
        constructor.assert_called_once_with(0)
        assert display.call_count == 2
        fake_cap.release.assert_called_once()
        close.assert_called_once()
        assert (Path(temp) / "agent_snapshot.jpg").is_file()
print("PASS: simulated camera loop, annotations, s snapshot and q cleanup")
print("NOT TESTED: physical webcam and desktop image windows.")
