"""AI-produced reference runs only; not the student's independent Section D test."""
import contextlib
import csv
import io
from pathlib import Path
import runpy
import shutil
import sys
import cv2

root = Path(__file__).resolve().parent
original = root / "Section_D" / "ai_original.py"
summary = []
old_argv = sys.argv[:]
try:
    for name in ("food_biryani.jpg", "food_soup.jpg"):
        inp = root / "inputs" / name
        dest = root / "outputs" / inp.stem
        dest.mkdir(parents=True, exist_ok=True)
        # Execute the AI original unchanged. Headless mode skips desktop windows
        # while leaving its existing processing and image-saving logic intact.
        sys.argv = [str(original), str(inp), "--no-gui"]
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            result = runpy.run_path(str(original), run_name="__main__")
        shutil.copy2(original.parent / "ai_edge_output.jpg", dest / "ai_edge_output.jpg")
        assert result["edges"].shape == (300, 300)
        assert result["combined"].shape == (300, 600, 3)
        assert cv2.imwrite(str(dest / "side_by_side_preview.png"), result["combined"])
        (dest / "ai_reference_console.txt").write_text(
            "AI REFERENCE RUN — not an independent student test.\n"
            + f"Input: {name}\n"
            + buffer.getvalue(), encoding="utf-8")
        summary.append({"input_filename": name, "edge_pixels": int(result["count"]),
                        "output_width": 300, "output_height": 300,
                        "provenance": "AI reference run on synthetic image"})
        print(name, buffer.getvalue().strip())
finally:
    sys.argv = old_argv
with (root / "outputs" / "ai_reference_results.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(summary[0]))
    writer.writeheader()
    writer.writerows(summary)
# Keep the original script's default example output next to the script.
shutil.copy2(root/"outputs"/"food_biryani"/"ai_edge_output.jpg",original.parent/"ai_edge_output.jpg")
print("Both AI reference runs completed. Independent student testing is still required.")
