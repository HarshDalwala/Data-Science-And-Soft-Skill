"""Execute every capstone menu option on each bundled synthetic food image."""
from pathlib import Path
import csv
import subprocess
import sys

root = Path(__file__).resolve().parent
outputs = root / "outputs"
outputs.mkdir(exist_ok=True)
summary = []
for sample in ("food_biryani.jpg", "food_soup.jpg"):
    path = root / "inputs" / sample
    commands = f"1\n{path}\n2\n3\n30\n4\n5\n"
    result = subprocess.run([sys.executable, str(root/"food_quality_inspector.py"), "--no-gui"],
                            input=commands, text=True, capture_output=True, cwd=root, check=True, encoding="utf-8")
    folder=outputs/path.stem
    (folder/"console_output.txt").write_text(result.stdout, encoding="utf-8")
    with (folder/"quality_report.csv").open(newline="", encoding="utf-8") as f:
        summary.extend(csv.DictReader(f))
    print(sample)
    print(result.stdout)
with (outputs/"sample_results.csv").open("w", newline="", encoding="utf-8") as f:
    writer=csv.DictWriter(f, fieldnames=["filename","edge_pixels","threshold","quality_verdict"])
    writer.writeheader()
    writer.writerows(summary)
print("Completed all menu options on both synthetic samples.")
