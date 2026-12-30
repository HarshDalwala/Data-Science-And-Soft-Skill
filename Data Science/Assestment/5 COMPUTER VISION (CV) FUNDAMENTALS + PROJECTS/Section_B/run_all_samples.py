"""Run all four Section B exercises in headless sample mode."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
out = root / "outputs"
out.mkdir(exist_ok=True)
tasks = [
    ("B1_console.txt", ["food_image_loader.py", "--no-gui"]),
    ("B2_console.txt", ["menu_photo_analyser.py", "--no-gui"]),
    ("B3_console.txt", ["packaging_label_transformer.py", "--no-gui"]),
    ("B4_demo_console.txt", ["delivery_agent_verifier.py", "--demo-image", "--no-gui"]),
]
for log, command in tasks:
    run = subprocess.run([sys.executable, *command], cwd=root, capture_output=True, text=True, check=True)
    (out/log).write_text(run.stdout, encoding="utf-8")
    print(run.stdout)
print("All four sample runs completed. Task 4 used offline demo mode, not a live camera.")
